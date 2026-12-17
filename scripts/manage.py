"""Manage local WIZZHQ memory and Codex skill links for this checkout."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".wizzhq"
LINKS = Path.home() / ".agents/skills"
REMEMBER = ROOT / "skills/remember"


def git(folder, *args):
    return subprocess.check_output(["git", "-C", str(folder), *args], text=True).strip()


def memory():
    target = ROOT / "MEMORY.md"
    if not os.path.lexists(target):
        git(ROOT, "check-ignore", "-q", "MEMORY.md")
        template = (ROOT / "MEMORY.example.md").read_bytes()
        with target.open("xb") as file:
            file.write(template)
    subprocess.run(["bash", str(REMEMBER / "scripts/memory-path.sh")], check=True)


def selection():
    result = {"remember": REMEMBER}
    for source in json.loads((ROOT / "skills/skills.json").read_text())["sources"]:
        repo, ref = source["source"], source["ref"]
        if not (re.fullmatch(r"[\w-]+/[\w.-]+", repo) and re.fullmatch("[0-9a-f]{40}", ref)):
            raise ValueError(f"Invalid GitHub source or pin: {repo} {ref}")
        for skill in source["skills"]:
            if skill["enabled"] is not True:
                continue
            name, path = skill["name"], skill["path"]
            if (not re.fullmatch("[a-z0-9-]+", name) or name in result
                    or not re.fullmatch(r"skills/[\w/-]+", path)):
                raise ValueError(f"Invalid or duplicate skill: {name} ({path})")
            result[name] = CACHE / repo / ref / path
    return result


def prepare(target):
    if target == REMEMBER:
        return
    owner, repo, ref = target.relative_to(CACHE).parts[:3]
    checkout = CACHE / owner / repo / ref
    if not checkout.exists():
        checkout.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=checkout.parent) as tmp:
            git(tmp, "init", "-q")
            git(tmp, "fetch", "--depth=1", f"https://github.com/{owner}/{repo}.git", ref)
            git(tmp, "checkout", "-q", "--detach", ref)
            Path(tmp).rename(checkout)
    if (git(checkout, "rev-parse", "HEAD") != ref or target.resolve() != target
            or not (target / "SKILL.md").is_file() or (target / "SKILL.md").is_symlink()):
        raise ValueError(f"Check the pinned skill folder: {target}")


def managed(link):
    if not link.is_symlink():
        return False
    target = Path(os.readlink(link))
    if target == REMEMBER:
        return link.name == "remember"
    return CACHE in target.parents and ".." not in target.parts and bool(
        re.fullmatch(r"[\w-]+/[\w.-]+/[0-9a-f]{40}/skills/[\w/-]+", str(target.relative_to(CACHE)))
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["setup", "update", "uninstall"])
    parser.add_argument("--dry-run", action="store_true", help="Preview link changes without writing or fetching")
    args = parser.parse_args()
    desired = {} if args.action == "uninstall" else selection()
    for name in desired:
        link = LINKS / name
        if os.path.lexists(link) and not managed(link):
            raise ValueError(f"Existing skill preserved: {link}. Resolve the conflict before retrying.")
    if desired:
        print("Check or create local memory:", ROOT / "MEMORY.md", flush=True)
        if not args.dry_run:
            memory()
            for target in desired.values():
                prepare(target)
            LINKS.mkdir(parents=True, exist_ok=True)
    if args.action != "setup" and LINKS.is_dir():
        for link in LINKS.iterdir():
            if link.name not in desired and managed(link):
                print("Unlink", link)
                if not args.dry_run:
                    link.unlink()
    for name, target in desired.items():
        link = LINKS / name
        if link.is_symlink() and os.readlink(link) == str(target):
            print("Keep", link)
            continue
        print("Link", link, "to", target)
        if not args.dry_run:
            if managed(link):
                link.unlink()
            link.symlink_to(target, target_is_directory=True)


if __name__ == "__main__":
    os.umask(0o077)
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"WIZZHQ: {error}")
