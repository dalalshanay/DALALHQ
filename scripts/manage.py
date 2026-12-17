"""Manage local WIZZHQ memory and Codex skill links for this checkout."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from notes import ROOT, MEMORY, initialize

CACHE = ROOT / ".wizzhq"
LINKS = Path.home() / ".agents/skills"
BUILTINS = {name: ROOT / "skills" / name for name in ("remember", "sync-memory")}
CATALOG = ROOT / "skills/skills.json"


def git(folder, *args):
    return subprocess.check_output(["git", "-C", str(folder), *args], text=True).strip()


def selection(catalog, packs):
    result = BUILTINS.copy()
    requested = {name for pack in packs for name in catalog["packs"][pack]}

    def select(skill, target):
        name = skill["name"]
        if name in requested:
            skill["enabled"] = True
        if skill["enabled"] is not True:
            return
        if not re.fullmatch("[a-z0-9-]+", name) or name in result:
            raise ValueError(f"Invalid or duplicate skill: {name}")
        result[name] = target

    for skill in catalog.get("local", []):
        select(skill, ROOT / "skills" / skill["name"])
    for source in catalog["sources"]:
        repo, ref = source["source"], source["ref"]
        if not (re.fullmatch(r"[\w-]+/[\w.-]+", repo) and re.fullmatch("[0-9a-f]{40}", ref)):
            raise ValueError(f"Invalid GitHub source or pin: {repo} {ref}")
        for skill in source["skills"]:
            path = skill["path"]
            if not re.fullmatch(r"skills/[\w/-]+", path):
                raise ValueError(f"Invalid skill path: {path}")
            select(skill, CACHE / repo / ref / path)
    missing = requested.difference(result)
    if missing:
        raise ValueError(f"Unknown skills in pack: {', '.join(sorted(missing))}")
    return result


def prepare(target):
    if target.parent == ROOT / "skills":
        entry = target / "SKILL.md"
        if target.resolve() != target or not entry.is_file() or entry.is_symlink():
            raise ValueError(f"Check the local skill folder: {target}")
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
    if target == ROOT / "skills" / link.name:
        return True
    return CACHE in target.parents and ".." not in target.parts and bool(
        re.fullmatch(r"[\w-]+/[\w.-]+/[0-9a-f]{40}/skills/[\w/-]+", str(target.relative_to(CACHE)))
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["setup", "update", "uninstall"])
    parser.add_argument("--pack", action="append", default=[], help="Enable a pack and save its flags (setup only, repeatable)")
    parser.add_argument("--dry-run", action="store_true", help="Preview link changes without writing or fetching")
    args = parser.parse_args()
    if args.pack and args.action != "setup":
        parser.error("--pack is only available during setup")
    desired = {}
    if args.action != "uninstall":
        catalog = json.loads(CATALOG.read_text())
        for pack in args.pack:
            if pack not in catalog.get("packs", {}):
                parser.error(f"Unknown pack: {pack}. Choose from {', '.join(catalog.get('packs', {}))}")
        desired = selection(catalog, args.pack)
    for name in desired:
        link = LINKS / name
        if os.path.lexists(link) and not managed(link):
            raise ValueError(f"Existing skill preserved: {link}. Resolve the conflict before retrying.")
    if desired:
        print("Check or create local memory:", MEMORY, flush=True)
        if not args.dry_run:
            initialize()
            if (ROOT / "MEMORY.md").is_file():
                print("Legacy MEMORY.md stays local. Move any notes you want to sync into memory/.")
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
    if args.pack:
        print("Enable packs in skills/skills.json:", ", ".join(args.pack))
        if not args.dry_run:
            with tempfile.NamedTemporaryFile(mode="w", dir=CATALOG.parent, delete=False) as tmp:
                json.dump(catalog, tmp, indent=2)
                tmp.write("\n")
            os.chmod(tmp.name, CATALOG.stat().st_mode & 0o777)
            os.replace(tmp.name, CATALOG)


if __name__ == "__main__":
    os.umask(0o077)
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"WIZZHQ: {error}")
