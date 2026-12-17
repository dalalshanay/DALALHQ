#!/usr/bin/env python3
"""Sync private Markdown through an encrypted snapshot on the fork's memory branch."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

from notes import ROOT, MEMORY, USER_TEMPLATE, initialize

CACHE = ROOT / ".wizzhq"
STATE = CACHE / "memory.json"
BRANCH = "refs/heads/wizzhq-memory"


def git(*args, data=None):
    return subprocess.check_output(["git", *args], cwd=ROOT, input=data).strip()


def valid(name):
    return bool(re.fullmatch(r"user\.md|(?:projects|misc)/[\w][\w .-]*\.md", name))


def snapshot():
    if MEMORY.is_symlink():
        raise ValueError("Memory must not be a symlink.")
    notes = {}
    for file in MEMORY.rglob("*"):
        name = file.relative_to(MEMORY).as_posix()
        if file.is_symlink():
            raise ValueError(f"Refusing symlink: {name}")
        if valid(name):
            if not file.is_file() or file.stat().st_nlink != 1:
                raise ValueError(f"Expected a regular note: {name}")
            notes[name] = file.read_text(encoding="utf-8")
    if "user.md" not in notes:
        raise ValueError("Keep memory/user.md. Clear its contents to remove personal details.")
    return notes


def write(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    os.replace(tmp.name, path)


def origin():
    url = git("remote", "get-url", "origin")
    if git("remote", "get-url", "--push", "--all", "origin") != url:
        raise ValueError("Use a single matching fetch and push URL for origin.")
    match = re.fullmatch(rb"(?:git@github.com:|https://github.com/|ssh://git@github.com/)([\w-]+/[\w.-]+)", url)
    if not match:
        raise ValueError("Set origin to your GitHub fork via SSH or HTTPS.")
    return match[1].decode().removesuffix(".git").lower()


def fetch():
    if not git("ls-remote", "--refs", "origin", BRANCH):
        return None
    git("fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "origin",
        BRANCH + ":refs/remotes/origin/wizzhq-memory")
    return git("rev-parse", "refs/remotes/origin/wizzhq-memory").decode()


def cipher_for(repo, create):
    try:
        from cryptography.fernet import Fernet
    except ImportError:
        raise ValueError("Install cryptography for this Python interpreter. See scripts/README.md.")
    path = Path.home() / ".config/wizzhq" / (repo.replace("/", "--") + ".key")
    if create and not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as file:
            file.write(Fernet.generate_key())
        print(f"Back up this device key securely: {path}")
    if not path.is_file() or path.is_symlink() or path.stat().st_mode & 0o077:
        raise ValueError(f"Restore your private key at {path} with permissions 600.")
    return Fernet(path.read_bytes().strip())


def decrypt(cipher, commit):
    from cryptography.fernet import InvalidToken
    if not commit:
        return {}
    try:
        notes = json.loads(cipher.decrypt(git("cat-file", "blob", commit + ":memory.enc")))
    except InvalidToken:
        raise ValueError("Wrong key or invalid memory snapshot. No notes changed.")
    if (not isinstance(notes, dict) or "user.md" not in notes
            or not all(valid(k) and isinstance(v, str) for k, v in notes.items())):
        raise ValueError("Unexpected memory structure.")
    return notes


def publish(cipher, parent, notes):
    # Build an isolated tree. Never touch the settings checkout's index.
    encrypted = cipher.encrypt(json.dumps(notes, sort_keys=True).encode())
    blob = git("hash-object", "-w", "--stdin", data=encrypted)
    tree = git("mktree", data=b"100644 blob " + blob + b"\tmemory.enc\n")
    parents = ["-p", parent] if parent else []
    commit = git("-c", "user.name=WIZZHQ", "-c", "user.email=memory@localhost",
                 "commit-tree", tree, *parents, "-m", "Sync encrypted memory").decode()
    git("push", "--no-follow-tags", "origin", commit + ":" + BRANCH)
    return commit


def changes(base, local, remote):
    """Classify edits once so previews and synchronization agree."""
    for name in sorted(set(base) | set(local) | set(remote)):
        old, ours, theirs = base.get(name), local.get(name), remote.get(name)
        if ours == theirs:
            continue
        if ours == old or (name == "user.md" and old is None and theirs is not None and ours == USER_TEMPLATE):
            yield name, "Incoming"
        elif theirs != old:
            yield name, "Conflict"
        else:
            yield name, "Upload" if ours is not None else "Delete on GitHub"


def reconcile(action, paths, base, local, remote):
    result = remote.copy()
    downloads, pending, conflicts = [], [], []
    if any(not valid(path) or (path not in local and path not in base) for path in paths):
        raise ValueError("Specify paths relative to memory/, such as projects/orbit.md.")
    for name, kind in changes(base, local, remote):
        if kind == "Incoming":
            downloads.append(name)
        elif kind == "Conflict":
            conflicts.append(name)
        elif action == "save" and (not paths or name in paths):
            if name in local:
                result[name] = local[name]
            else:
                result.pop(name)
        else:
            pending.append(name)
    if conflicts:
        raise ValueError("Changes on both devices. Resolve before syncing: " + ", ".join(conflicts))
    if result and "user.md" not in result:
        result["user.md"] = USER_TEMPLATE
        if local["user.md"] == USER_TEMPLATE and "user.md" in pending:
            pending.remove("user.md")
    return result, downloads, pending


def sync(action, paths=()):
    if action not in ("remote", "compare", "status"):
        initialize()
    if CACHE.is_symlink() or STATE.is_symlink():
        raise ValueError("Unsafe sync state path.")
    CACHE.mkdir(exist_ok=True)
    with (CACHE / "memory.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = json.loads(STATE.read_text()) if STATE.exists() else None
        if not state and action != "connect":
            if action in ("before", "save"):
                print("Local only. GitHub sync is not connected.", MEMORY)
                return
            raise ValueError("Run python3 scripts/memory.py connect first.")
        repo = origin()
        if state and state["repo"] != repo:
            raise ValueError("Origin changed. Use a separate checkout for each fork.")
        head = fetch()
        previous = state["head"] if state else None
        if previous:
            if not head:
                raise ValueError("Remote memory branch missing. Check origin.")
            git("merge-base", "--is-ancestor", previous, head)
        cipher = cipher_for(repo, action == "connect" and not head and not previous)
        remote = decrypt(cipher, head)
        if action in ("remote", "compare"):
            if not paths:
                print("\n".join(sorted(remote)) or "No notes on GitHub yet.")
            for name in paths:
                if not valid(name):
                    raise ValueError("Invalid memory path.")
                if action == "remote" and name not in remote:
                    raise ValueError(f"No GitHub note named {name}.")
                print(name, remote.get(name, "(deleted)"), sep="\n")
            return
        base = remote if head == previous else decrypt(cipher, previous)
        local = snapshot()
        if action == "status":
            print(f"{repo} | wizzhq-memory")
            for name, label in changes(base, local, remote):
                print(f"{label}: {name}")
            if local == remote:
                print("Up to date.")
            return
        if action == "push":
            action = "save"
        result, downloads, pending = reconcile(action, paths, base, local, remote)
        if snapshot() != local:
            raise ValueError("Notes changed during sync. Retry.")
        for name in downloads:
            if name in remote:
                write(MEMORY / name, remote[name].encode())
            else:
                (MEMORY / name).unlink()
        if result != remote:
            head = publish(cipher, head, result)
        write(STATE, json.dumps(dict(repo=repo, head=head)).encode())
        outcome = "pushed encrypted memory" if result != remote else "no push"
        print(f"{MEMORY} | {repo} | {len(downloads)} refreshed, {outcome}")
        if pending:
            print("Unpublished local changes:", ", ".join(pending))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("connect", help="Bind this device to origin and restore existing notes")
    sub.add_parser("pull")
    sub.add_parser("status", help="Preview differences without changing any notes")
    sub.add_parser("remote", help="List GitHub notes or read specific files without pulling").add_argument("paths", nargs="*")
    push = sub.add_parser("push", help="Publish named notes or explicitly select all changes")
    push.add_argument("paths", nargs="*")
    push.add_argument("--all", action="store_true", help="Include all local edits and deletions")
    sub.add_parser("compare", help="Read remote notes for conflict resolution").add_argument("paths", nargs="+")
    sub.add_parser("before", help="Refresh before an agent edit, allowing local-only use")
    sub.add_parser("save").add_argument("paths", nargs="*", help="Note paths relative to memory/")
    sub.add_parser("watch", help="Save manual edits while this process runs")
    args = parser.parse_args()
    if args.action == "push" and bool(args.paths) == args.all:
        push.error("Choose note paths or --all.")
    if args.action == "watch":
        sync("pull")
        previous = None
        while True:
            current = snapshot()
            if current != previous:
                sync("save")
                previous = current
            time.sleep(3)
    else:
        sync(args.action, getattr(args, "paths", ()))


if __name__ == "__main__":
    os.umask(0o077)
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"WIZZHQ: {error}")
