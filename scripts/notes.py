"""Shared layout for WIZZHQ Markdown notes."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MEMORY = ROOT / "memory"
USER_TEMPLATE = "# User\n\n## About me\n\n## Preferences\n\n## Goals\n"
FOLDERS = ("projects", "misc")


def initialize():
    if MEMORY.is_symlink() or any((MEMORY / folder).is_symlink() for folder in FOLDERS):
        raise ValueError("Memory directories must not be symlinks.")
    subprocess.run(["git", "check-ignore", "-q", "memory/user.md"], cwd=ROOT, check=True)
    if subprocess.check_output(["git", "ls-files", "--", "memory"], cwd=ROOT):
        raise ValueError("The settings repository must not track memory files.")
    if (ROOT / ".wizzhq/memory.json").exists() and (
        not (MEMORY / "user.md").is_file()
        or any(not (MEMORY / folder).is_dir() for folder in FOLDERS)
    ):
        raise ValueError("Memory layout missing. Restore the folder or reconnect from a fresh clone.")
    for folder in FOLDERS:
        (MEMORY / folder).mkdir(parents=True, exist_ok=True)
    user = MEMORY / "user.md"
    if user.is_symlink():
        raise ValueError("memory/user.md must not be a symlink.")
    if not user.exists():
        with user.open("x", encoding="utf-8") as f:
            f.write(USER_TEMPLATE)
    legacy = ROOT / "MEMORY.md"
    if legacy.is_file() and not legacy.is_symlink() and legacy.read_bytes() != (ROOT / "MEMORY.example.md").read_bytes():
        print("Older MEMORY.md detected. Review and migrate its notes before enabling sync.")
