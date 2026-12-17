<img src="assets/icon.svg" width="64" height="64" alt="">

# WIZZHQ

A personal setup repo for [T3 Code](https://t3.codes) agents. Fork it once, customize your setup, and keep one local memory file across projects.

[Get started](#get-started) · [Write your first memory](#write-your-first-memory) · [Roadmap](#roadmap)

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

## Write your first memory

Open `MEMORY.md` and add a short entry under **Projects**. Capture the project's purpose and decisions worth carrying into the next chat.

```markdown
### Orbit

- A minimalist browser for developers.
- The first release targets Linux.
- Keep workspaces local so users can switch projects offline.
```

Update the same entry when a decision changes. Skip chat transcripts, temporary bugs, and unconfirmed ideas. Keep passwords and tokens out of memory.

For now, ask your agent to read the relevant entry. In another project, give it the absolute path printed by `pwd -P` followed by `/MEMORY.md`.

**Back up memory separately.** Git ignores this file, so pushing your fork won't sync it. A fresh clone starts with only the [blank template](MEMORY.example.md).

## Roadmap

| Part | What it does | Status |
| --- | --- | --- |
| Fork and memory | Start a personal setup with a local Markdown file | Ready |
| `$remember` | Extract confirmed facts from a chat and merge them into existing entries | Next |
| Skills | Catalog existing community skills and their sources | Planned |
| MCP servers | Share setup instructions for existing servers and keep credentials local | Planned |
| Agent settings | Reuse rules and preferences across T3 Code agents | Planned |
