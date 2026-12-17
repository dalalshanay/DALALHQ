<img src="assets/icon.svg" width="64" height="64" alt="">

# WIZZHQ

A personal setup repo for [T3 Code](https://t3.codes) agents. Fork it once, customize your setup, and keep one local memory file across projects.

[Get started](#get-started) · [Write your first memory](#write-your-first-memory) · [Community skills](skills/README.md) · [MCP servers](mcps/README.md) · [Agent settings](settings/README.md) · [Roadmap](#roadmap)

## Get started

You'll need a GitHub account and Git. The commands below use Bash on Linux, macOS, or WSL.

### 1. Fork WIZZHQ

On GitHub, select **Fork**, choose your account, and select **Create fork**. On your fork, select **Code** and copy the HTTPS URL.

> [!IMPORTANT]
> [Forks of public repositories are public](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-permissions-and-visibility-of-forks). Share your setup through the fork. Keep personal notes in the local clone.

### 2. Clone your fork

Replace `YOUR-FORK-URL` with the URL you copied. Choose a permanent location so agents can find the same file across projects.

```bash
git clone YOUR-FORK-URL wizzhq
cd wizzhq
git remote get-url origin
```

Check that the URL shows your GitHub account. Open this folder as a project in T3 Code.

### 3. Create your local memory

Run these commands from the repository root.

```bash
cp -n MEMORY.example.md MEMORY.md
git check-ignore -v MEMORY.md
```

The first command preserves an existing file. The second should print the `/MEMORY.md` rule from [.gitignore](.gitignore). If it prints nothing, check your Git settings before adding personal notes.

### 4. Link the skill for Codex

From the same folder, link the [remember skill](skills/remember/SKILL.md) into your [Codex user skills](https://developers.openai.com/codex/skills/). This makes it available across projects in T3 Code when using Codex.

```bash
mkdir -p "$HOME/.agents/skills"
link="$HOME/.agents/skills/remember"
if [ ! -e "$link" ] && [ ! -L "$link" ]; then
  ln -s "$PWD/skills/remember" "$link"
fi
if [[ "$link" -ef "$PWD/skills/remember" ]]; then
  bash "$link/scripts/memory-path.sh"
else
  echo "Check the existing skill at $link"
fi
```

The last command should print the absolute path to this clone's `MEMORY.md`. Keep the clone in place. If the link already exists, check where it points before changing it.

## Write your first memory

Open a fresh Codex chat. Describe your project, then send `$remember` to save durable facts from the chat. To limit the update, include a topic or fact.

```text
$remember only the decisions we made about Orbit
```

For example, a discussion about a new browser might produce this entry under **Projects** in `MEMORY.md`.

```markdown
### Orbit

- A minimalist browser for developers.
- The first release targets Linux.
- Keep workspaces local so users can switch projects offline.
```

When a decision changes, try `$remember Orbit now targets macOS for its first release.` The skill should update the launch bullet in place. Run it again to check that the fact appears only once.

To recall a fact in another chat, ask the agent to read the relevant entry using the absolute path from step 4. The agent needs access to that folder.

**Back up memory separately.** Git ignores this file, so pushing your fork won't sync it. A fresh clone starts with only the [blank template](MEMORY.example.md).

## Roadmap

| Part | What it does | Status |
| --- | --- | --- |
| Fork and memory | Start a personal setup with a local Markdown file | Ready |
| `$remember` | Extract confirmed facts from a chat and merge them into existing entries | Ready |
| [Community skills](skills/README.md) | Browse 20 optional skills from eight repositories | Ready |
| [MCP servers](mcps/README.md) | Choose from 11 optional server configurations | Ready |
| [Agent settings](settings/README.md) | Share preferences across Codex, Claude Code and Gemini CLI | Ready |
| Setup scripts | Automate selected setup steps | Next |
