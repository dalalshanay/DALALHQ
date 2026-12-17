#!/usr/bin/env bash
# Resolve the linked skill back to its WIZZHQ checkout, independent of the caller.
set -eu
unset CDPATH GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
cd -P -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."

if [[ ! -f MEMORY.example.md || "$(git rev-parse --show-toplevel)" != "$PWD" ]]; then
    echo "Link the remember skill directory from a WIZZHQ clone." >&2
    exit 1
fi
if [[ -L MEMORY.md || ! -f MEMORY.md ]]; then
    echo "Expected a regular MEMORY.md in $PWD. Follow the README setup first." >&2
    exit 1
fi
if ! git check-ignore -q -- MEMORY.md; then
    echo "MEMORY.md must be untracked and ignored by Git. Check git status and .gitignore." >&2
    exit 1
fi
printf '%s/MEMORY.md\n' "$PWD"
