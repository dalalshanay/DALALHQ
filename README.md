<p align="center">
  <img src="assets/icon.svg" width="72" height="72" alt="">
</p>

<h1 align="center">WIZZHQ</h1>

<p align="center">
  A forkable setup for <a href="https://t3.codes">T3 Code</a> agents.<br>
  Share your skills and settings. Keep your project memory local.
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a> ·
  <a href="#save-a-memory">Memory</a> ·
  <a href="skills/README.md">Skills</a> ·
  <a href="mcps/README.md">MCP servers</a> ·
  <a href="settings/README.md">Agent settings</a>
</p>

## Quick start

Start with **Codex in T3 Code**. You'll need Git, Bash, and Python 3.9+ on Linux, macOS, or WSL. You can also [set up memory without Python](scripts/README.md#manual-setup).

1. On GitHub, select **Fork**, choose your account, then select **Create fork**.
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

With the default settings, setup creates `MEMORY.md` from the [blank template](MEMORY.example.md) and links [`$remember`](skills/remember/SKILL.md) into your Codex skills. Keep the clone in place so the link works across projects.

> [!IMPORTANT]
> Your fork stores the setup. Git ignores `MEMORY.md`, so a fresh clone won't contain your notes. Back them up privately. Keep secrets out of both the fork and memory.

## Save a memory

Open a new Codex chat in T3 Code. Describe your project in your own words.

> I'm building Orbit, a browser for developers. We're shipping on Linux first. We might support Windows later.

Then send the skill a request.

```text
$remember only the decisions about Orbit
```

Under **Projects** in `MEMORY.md`, expect a short entry like this.

```markdown
### Orbit

- A browser for developers.
- The first release targets Linux.
```

The Windows idea stays out until you confirm it. If plans change, send `$remember Orbit will launch on macOS instead of Linux.` The skill updates the existing entry.

**In a later chat**, ask the agent to read Orbit's entry using the absolute path printed during setup. The agent needs access to that folder. Recall is manual.

## Customize your fork

| Choose what to share | How to use it |
| --- | --- |
| [20 community skills](skills/README.md) | Enable selected skills in [skills.json](skills/skills.json), then run `./scripts/update.sh`. |
| [11 MCP servers](mcps/README.md) | Pick a configuration and connect it in the target T3 Code project. |
| [Shared agent rules](settings/README.md) | Edit [AGENTS.md](AGENTS.md) for Codex, Claude Code, and Gemini CLI. |

Community skills and MCP servers start disabled. The setup scripts manage Codex skill links. They leave MCP connections and other projects' instructions alone.

[Manage or remove skills](scripts/README.md#commands) · [Troubleshoot setup](scripts/README.md#troubleshooting)
