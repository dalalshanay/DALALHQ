[WIZZHQ](../README.md) / Setup

# Manage your setup

Run these commands from the WIZZHQ root. Each script accepts `--dry-run` to preview link changes without writing files or fetching skills.

## Commands

| Command | What changes |
| --- | --- |
| `./scripts/setup.sh` | Create missing memory, link `$remember`, and add or refresh enabled community skills. |
| `./scripts/update.sh` | Run the same setup and remove this checkout's links for skills you disabled. |
| `./scripts/uninstall.sh` | Remove this checkout's skill links. Keep your notes, downloaded files, and settings. |

Setup and update read [skills.json](../skills/skills.json). They fetch the pinned Git revisions into `.wizzhq/` and link the selected folders into `~/.agents/skills/`. Update uses the pins in your local checkout. To change versions, [review the source and edit the pin](../skills/README.md#maintain-your-fork).

**Moving your clone?** Run uninstall before moving it, then run setup from the new location. Keep your local `MEMORY.md` with the clone.

## Manual setup

To use only [`$remember`](../skills/remember/SKILL.md) without Python, run these Bash commands from the WIZZHQ root. This works with [Codex user skills](https://developers.openai.com/codex/skills/).

### Create local memory

```bash
cp -n MEMORY.example.md MEMORY.md
git check-ignore -v MEMORY.md
```

The copy preserves existing notes. Check that Git prints the `/MEMORY.md` rule from [.gitignore](../.gitignore) before adding personal information.

### Link the skill

```bash
mkdir -p "$HOME/.agents/skills"
link="$HOME/.agents/skills/remember"
if [[ ! -e "$link" && ! -L "$link" ]]; then
  ln -s "$PWD/skills/remember" "$link"
fi
if [[ "$link" -ef "$PWD/skills/remember" ]]; then
  bash "$link/scripts/memory-path.sh"
else
  echo "Check the existing skill at $link"
fi
```

Check that the printed path points to this clone's `MEMORY.md`. Start a fresh Codex chat and [save your first memory](../README.md#save-a-memory).

To undo the manual setup, run this from the same clone. It removes only a matching symbolic link.

```bash
link="$HOME/.agents/skills/remember"
if [[ -L "$link" && "$link" -ef "$PWD/skills/remember" ]]; then
  unlink "$link"
fi
```

## Troubleshooting

- **Existing skill preserved** — Inspect the reported path. If you already have that community skill, set its `enabled` flag to `false` and retry. For a previous WIZZHQ link, uninstall from the original clone first.
- **Memory check failed** — Run `git status --short -- MEMORY.md` and `git check-ignore -v MEMORY.md`. The file must be a regular, untracked, ignored file. If you previously committed notes, ignoring the file leaves those commits intact.
- **Skill missing in another project** — Run `bash ~/.agents/skills/remember/scripts/memory-path.sh` on the machine where Codex runs. Check the path, confirm the agent can access the clone, and start a new session.
