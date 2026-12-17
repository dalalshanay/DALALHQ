#!/usr/bin/env bash
# Simulate two devices and a GitHub fork without network access or real credentials.
set -eu
umask 077
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
tmp=$(cd "$tmp" && pwd -P)
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 GIT_ALLOW_PROTOCOL=file
git init -q --bare "$tmp/remote"
for device in first second; do
  mkdir "$tmp/$device" "$tmp/$device-home"
  cp -R .gitignore memory.example scripts skills "$tmp/$device/"
  git init -q "$tmp/$device"
  git -C "$tmp/$device" remote add origin "$tmp/remote"
done
run() {
  HOME="$PWD-home" PYTHONPATH=scripts python3 -c '
import memory
memory.origin = lambda: "example/wizzhq"
memory.main()' "$@"
}
cd "$tmp/first"
if run push --all 2>/dev/null; then exit 1; fi
run connect
run remote | grep -qx 'No notes on GitHub yet.'
if run push 2>/dev/null; then exit 1; fi
if run push --all user.md 2>/dev/null; then exit 1; fi
echo 'a private idea' > memory/projects/orbit.md
echo unrelated > unrelated.txt
git add unrelated.txt
echo 'pending' > memory/misc/later.md
run status | grep -qx 'Upload: projects/orbit.md'
run push projects/orbit.md
run remote | grep -qx projects/orbit.md
if run remote misc/later.md 2>/dev/null; then exit 1; fi
if run remote ../AGENTS.md 2>/dev/null; then exit 1; fi
test "$(git diff --cached --name-only)" = unrelated.txt
test "$(git --git-dir="$tmp/remote" ls-tree --name-only wizzhq-memory)" = memory.enc
if git --git-dir="$tmp/remote" show wizzhq-memory:memory.enc | grep -E 'orbit|private idea'; then exit 1; fi
first=$(git --git-dir="$tmp/remote" rev-parse wizzhq-memory)
run save projects/orbit.md
test "$first" = "$(git --git-dir="$tmp/remote" rev-parse wizzhq-memory)"
cd "$tmp/second"
if run connect 2>/dev/null; then exit 1; fi
cp -R "$tmp/first-home/.config" "$tmp/second-home/"
run connect
grep -qx 'a private idea' memory/projects/orbit.md
test ! -f memory/misc/later.md
echo 'more' >> memory/user.md
run save
cd "$tmp/first"
cp .wizzhq/memory.json "$tmp/old-state"
run remote user.md | grep -qx more
run status | grep -qx 'Incoming: user.md'
cmp .wizzhq/memory.json "$tmp/old-state"
if grep -qx more memory/user.md; then exit 1; fi
run pull
grep -qx more memory/user.md
grep -qx pending memory/misc/later.md
run push --all
run status | grep -qx 'Up to date.'
cd "$tmp/second"
run pull
grep -qx pending memory/misc/later.md
echo device2 >> memory/projects/orbit.md
cd "$tmp/first"
echo device1 >> memory/projects/orbit.md
run save
cd "$tmp/second"
run status | grep -qx 'Conflict: projects/orbit.md'
run remote projects/orbit.md | grep -qx device1
if run push --all 2>/dev/null; then exit 1; fi
if run pull 2>/dev/null; then exit 1; fi
if run save 2>/dev/null; then exit 1; fi
grep -qx device2 memory/projects/orbit.md
run compare projects/orbit.md | grep -qx device1
cp ../first/memory/projects/orbit.md memory/projects/orbit.md
run pull
rm memory/misc/later.md
run status | grep -qx 'Delete on GitHub: misc/later.md'
run push misc/later.md
cd "$tmp/first"
run pull
test ! -e memory/misc/later.md
# Exercise the watch loop with deterministic edits instead of wall-clock sleeps.
HOME="$PWD-home" PYTHONPATH=scripts python3 - <<'END'
import sys
import memory
memory.origin = lambda: "example/wizzhq"
note = memory.MEMORY / "misc/watched.md"
def edit_or_stop(_):
    if note.exists():
        raise SystemExit(0)
    note.write_text("watched")
memory.time.sleep = edit_or_stop
sys.argv = ["memory.py", "watch"]
memory.main()
END
cd "$tmp/second"
run pull
grep -qx watched memory/misc/watched.md
mv "$tmp/remote" "$tmp/unavailable"
echo 'offline' >> memory/user.md
if run save 2>/dev/null; then exit 1; fi
grep -qx offline memory/user.md
mv "$tmp/unavailable" "$tmp/remote"
run save
cd "$tmp/first"
run pull
grep -qx offline memory/user.md
ln -s /etc/hosts memory/misc/link.md
if run save 2>/dev/null; then exit 1; fi
echo 'Two-device memory checks passed.'
