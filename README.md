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
  <a href="skills/README.md">Skills</a> ·
  <a href="mcps/README.md">MCP servers</a> ·
  <a href="settings/README.md">Agent settings</a>
</p>

## Quick start

Start with **Codex in T3 Code**. You'll need Git, Bash, and Python 3.9+ on Linux, macOS, or WSL. For sync, install [cryptography](scripts/README.md#connect-your-fork) and authenticate Git on each device.

1. On GitHub, select **Fork**, choose your account, keep **Copy the main branch only** selected, then select **Create fork**. If you own WIZZHQ, use your existing repository.
2. In your fork, select **Code** and copy the HTTPS URL. Replace `YOUR-FORK-URL` below.

   ```bash
   git clone YOUR-FORK-URL wizzhq
   cd wizzhq
   ./scripts/setup.sh --dry-run
   ```

3. Review the preview. Run setup from the same directory.

   ```bash
   ./scripts/setup.sh
   ```

   Setup creates your local `memory/` folder and links [`$remember`](skills/remember/SKILL.md) and [`$sync-memory`](skills/sync-memory/SKILL.md) for Codex across projects. Keep this clone in place.

4. [Connect memory to your fork](scripts/README.md#connect-your-fork). On a second device, restore your key before connecting.

   ```bash
   python3 scripts/memory.py connect
   ```

> [!IMPORTANT]
> Back up your encryption key privately. Without it, another device cannot read your encrypted history. Never paste it in chat or add it to Git.

## Save a memory

In a fresh Codex chat, describe your project.

> I'm building Orbit, a browser for developers. We're shipping on Linux first. We might support Windows later.

Send `$remember only the decisions about Orbit`. The skill refreshes your notes, updates `memory/projects/orbit.md` and pushes the changes to your connected fork. The Windows idea stays out until confirmed.

```markdown
# Orbit

- A browser for developers.
- The first release targets Linux.
```

| On your device | What belongs there |
| --- | --- |
| [`memory/user.md`](memory.example/user.md) | Personal information, preferences, goals |
| [`memory/projects/orbit.md`](memory.example/projects/orbit.md) | One file per project with its purpose and decisions |
| [`memory/misc/desk-setup.md`](memory.example/misc/desk-setup.md) | Other lasting notes grouped by topic |

**On another device**, run `$sync-memory` to refresh the local files. Ask the agent to read the relevant note when you need it. [Enable automatic saves](scripts/README.md#manual-edits) for edits made outside chat.

## One fork, two branches

- `main` holds your settings, skill selections, MCP catalog and agent rules. [Update the setup on another device](scripts/README.md#refresh-your-setup) after pushing changes.
- `wizzhq-memory` holds a single encrypted snapshot per commit. This keeps the note text and filenames private even on a public fork. Commit times and snapshot sizes remain visible. Keep this branch separate from `main`.

## Customize your fork

| Choose what to share | How to use it |
| --- | --- |
| [49 community skills](skills/README.md) | Select individual skills or preview a [pack](skills/README.md#packs) with `./scripts/setup.sh --pack essentials --dry-run`. |
| [12 gstack workflows](skills/README.md#garry-tan-and-gstack) | Use Garry Tan’s own installer for Codex support. |
| [11 MCP servers](mcps/README.md) | Pick a configuration and connect it in the target T3 Code project. |
| [Shared agent rules](settings/README.md) | Edit [AGENTS.md](AGENTS.md) for Codex, Claude Code, and Gemini CLI. |

Community skills and MCP servers start disabled. The setup scripts manage Codex skill links. They leave MCP connections and other projects' instructions alone.

[Manage or remove skills](scripts/README.md#commands) · [Troubleshoot setup](scripts/README.md#troubleshooting)
