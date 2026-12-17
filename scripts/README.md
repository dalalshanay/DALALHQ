[WIZZHQ](../README.md) / Setup

# Manage your setup

Run these commands from the WIZZHQ root. Each setup command below accepts `--dry-run` to preview link changes without writing files or fetching skills.

## Commands

| Command | What changes |
| --- | --- |
| `./scripts/setup.sh` | Create missing memory, link the four built-in skills, and add or refresh selected skills. |
| `./scripts/setup.sh --pack essentials` | Add six skills and save their flags in [skills.json](../skills/skills.json). See [available packs](../skills/README.md#packs). |
| `./scripts/update.sh` | Run the same setup and remove this checkout's links for skills you disabled. |
| `./scripts/uninstall.sh` | Remove this checkout’s skill links and optional Codex rule link. Keep notes, downloads and selections. |

Setup and update read [skills.json](../skills/skills.json). They link local skills directly. For community skills they fetch the pinned Git revisions into `.wizzhq/` and link the selected folders into `~/.agents/skills/`. Update uses the pins in your local checkout. To change versions, [review the source and edit the pin](../skills/README.md#maintain-your-fork).

**Moving your clone?** Run uninstall before moving it, then run setup from the new location. Keep the ignored `memory/` and `.wizzhq/` folders with the clone.

See [settings](../settings/README.md) to inspect or change skills and agent rules.

## Connect your fork

Start with [quick start](../README.md#quick-start). Until you connect, notes stay local. Check `git remote get-url origin` shows your own GitHub repository. Use SSH or HTTPS with a credential manager that allows pushes. Do not put tokens in the URL.

Sync needs Python's [cryptography package](https://cryptography.io/en/latest/fernet/). If `python3 -c "import cryptography"` fails, install the package for the Python interpreter your agent runs. For example, on Debian or Ubuntu use `sudo apt install python3-cryptography` with the system Python.

### First device

```bash
python3 scripts/memory.py connect
python3 scripts/memory.py status
python3 scripts/memory.py push --all
```

Connect binds this checkout to `origin` and prints the path to a new encryption key outside the repo. Push copies your current notes into an encrypted snapshot on the separate `wizzhq-memory` branch. Review the folder before the first save. Git never needs to stage your Markdown or change the checked-out branch.

Store the key from `~/.config/wizzhq/<owner>--<repo>.key` in a password manager. The filename uses lowercase names. Anyone with the key and the branch can decrypt its history. Deleting a note does not erase past snapshots.

**Upgrading from MEMORY.md?** The original file remains local and unchanged. Review it, then move selected facts into `memory/user.md`, `memory/projects/<project>.md` and `memory/misc/<topic>.md`. The old file never uploads.

### Another device

Clone the **same fork**, run setup and authenticate Git. Restore your key privately at the same path relative to your home folder. Set file permissions to `600`. Run `python3 scripts/memory.py connect` to restore notes. Use `$sync-memory` or `python3 scripts/memory.py pull` for subsequent refreshes. A pull never uploads local edits.

### Read GitHub memory

Use `$github-memory` in chat or run the commands below in a private terminal. These read GitHub without changing your Markdown. The last command prints the selected note.

```bash
python3 scripts/memory.py status
python3 scripts/memory.py remote
python3 scripts/memory.py remote projects/orbit.md
```

### Manual edits

`$remember` saves the notes it changes after each edit batch. For manual edits, use a scoped save or run the watcher in a terminal.

```bash
python3 scripts/memory.py push projects/orbit.md
python3 scripts/memory.py watch
```

Watch runs until stopped with Ctrl+C. It saves pending changes at startup and checks for edits every three seconds. Use `push --all` only to publish all additions, edits and deletions. A push also refreshes nonconflicting incoming changes. Only `user.md` and direct Markdown children of `projects/` and `misc/` sync. Use simple filenames like `my-project.md`. Keep passwords and secrets elsewhere.

### Conflicts and offline work

Local edits remain on disk after a failed push. Retry the scoped push when online. The watcher stops on errors. Different files can sync independently. If both devices changed the same file, sync stops before overwriting either version.

1. Preserve your local edits outside the synced folder. Use `python3 scripts/memory.py compare projects/orbit.md` in a private terminal to view the GitHub version.
2. Match the local file to the remote version, then run `pull` to establish a common baseline. If the remote deleted the note, remove the local copy only after backing it up.
3. Merge the desired edits back and save that file. Restart the watcher if needed.

## Refresh your setup

Commit and push the setup files you want to share on your fork's `main` branch. On the other device, run the following from a clean WIZZHQ checkout on `main`.

```bash
git pull --ff-only origin main
./scripts/update.sh --dry-run
./scripts/update.sh
python3 scripts/memory.py pull
```

The scripts update selected skills. Reconnect [MCP servers](../mcps/README.md) locally and review [rules copied to other projects](../settings/README.md). Credentials stay device-specific.

## Troubleshooting

- **Existing skill preserved** — Inspect the reported path. Disable duplicate community skills or uninstall links from an old checkout before retrying.
- **Skill missing** — Run setup on the machine hosting Codex and start a new session. Check that the agent has access to this clone.
- **Wrong key** — Verify the fork and restore the original key. Never overwrite the remote branch to fix an authentication problem.
