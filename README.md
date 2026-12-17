<p align="center">
  <img src="assets/icon.svg" width="72" height="72" alt="">
</p>

<h1 align="center">WIZZHQ</h1>

<p align="center">
  A forkable setup for <a href="https://t3.codes">T3 Code</a> agents.<br>
  One GitHub fork for your coding setup and encrypted memory.
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a> ·
  <a href="#save-a-memory">Memory</a> ·
  <a href="#swarm">Swarm</a> ·
  <a href="skills/README.md">Skills</a> ·
  <a href="mcps/README.md">MCP servers</a> ·
  <a href="settings/README.md">Agent settings</a>
</p>

## Quick start

Use Git, Bash and Python 3.9+ on Linux, macOS or WSL. Run these commands on the machine hosting Codex.

1. Fork WIZZHQ on GitHub. Copy only `main`. Already have a fork? Reuse it on every device.
2. Replace `YOUR-FORK-URL` with your fork's clone URL.

   ```bash
   git clone YOUR-FORK-URL wizzhq
   cd wizzhq
   ./scripts/setup.sh --dry-run
   ./scripts/setup.sh
   ```

3. Open a fresh Codex chat in T3 Code. Try `$remember My project is called Orbit. It’s a browser for developers.`

Setup creates a local `memory/` folder and links four skills into `~/.agents/skills/`. Keep the clone in place. GitHub memory sync is optional.

## Save a memory

Each project gets its own Markdown file. [See example notes](memory.example/).

```text
memory/
├── user.md                 Personal details, preferences and goals
├── projects/orbit.md       Project purpose and decisions
└── misc/desk-setup.md      Other topics
```

### Connect GitHub

Use a Git login with write access to your fork and [install the encryption dependency](scripts/README.md#connect-your-fork).

**First device** — Run `python3 scripts/memory.py connect`. Back up the generated key privately. Review your notes, then use `$github-memory push --all` in chat.

**Another device** — Repeat quick start steps 1 and 2 using the same fork. [Restore your key](scripts/README.md#another-device) before connecting. Run `python3 scripts/memory.py connect` to download your notes.

> [!IMPORTANT]
> Your setup lives on `main`. GitHub stores all notes as one encrypted file on `wizzhq-memory`. The branch exposes commit times and snapshot sizes. Keep the key out of Git and chat.

| In chat | Result |
| --- | --- |
| `$remember only the decisions about Orbit` | Update the relevant notes and push them when connected. |
| `$github-memory status` | Preview incoming changes, uploads, deletions and conflicts. |
| `$github-memory read projects/orbit.md` | Use GitHub's copy without replacing local edits. |
| `$github-memory push projects/orbit.md` | Upload one local file and refresh nonconflicting remote changes. |
| `$sync-memory` | Pull changes from another device without uploading. |

For edits outside chat, [run the watcher](scripts/README.md#manual-edits) or upload specific files yourself.

## Swarm

Try `$swarm Review the checkout flow and test its failure cases.`

The agent checks which agents are available and asks you to pick a team. Work starts after your reply. The lead returns one result. Requires a host with delegation support.

## Settings

Run `./scripts/settings.sh` to see your selections. Optional skills and MCP connections start disabled.

| Change | How |
| --- | --- |
| Keep replies short across Codex projects | `./scripts/settings.sh --rules on` links [AGENTS.md](AGENTS.md) without overwriting existing rules. |
| Choose [skills](skills/README.md) | `./scripts/settings.sh --enable design-ui test-and-fix`, then `./scripts/update.sh`. |
| Connect [MCP servers](mcps/README.md) | Enable selected servers in T3 Code on each device. |

[Settings and overrides](settings/README.md) · [Update, uninstall and troubleshoot](scripts/README.md)
