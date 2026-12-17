[WIZZHQ](../README.md) / Agent settings

# Shared agent settings

Edit [AGENTS.md](../AGENTS.md) in your fork to change how agents communicate, handle project work, and use memory. These preferences apply to the checkout where the files live. They do not change T3 Code's global settings.

| Agent | Project file | How it loads the rules |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/guides/agents-md/) | [AGENTS.md](../AGENTS.md) | Reads the shared file directly. A local AGENTS.override.md can take precedence. |
| [Claude Code](https://code.claude.com/docs/en/memory) | [CLAUDE.md](../CLAUDE.md) | Imports the adjacent AGENTS.md. |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | [GEMINI.md](../GEMINI.md) | Imports the same file with a relative path. |

## Use the rules in another project

Open that project in T3 Code. To try the rules once, give the agent the absolute path to your fork's AGENTS.md and ask it to follow that file for this chat.

For ongoing use, copy the three files together. Run this Bash block from the WIZZHQ root after replacing the example path. It stops before copying if any target file already exists.

```bash
(
  set -eu
  project="/absolute/path/to/your/project"
  test -d "$project" || { echo "Set project to an existing directory."; exit 1; }
  for file in AGENTS.md CLAUDE.md GEMINI.md; do
    if [[ -e "$project/$file" || -L "$project/$file" ]]; then
      echo "Found $file. Merge the rules manually."
      exit 1
    fi
  done
  cp -n AGENTS.md CLAUDE.md GEMINI.md "$project/"
)
```

If the project has its own rules, merge only the preferences you want into its AGENTS.md. Preserve project-specific instructions. Add the import line from each wrapper only if that agent doesn't already load the shared rules.

Copies are snapshots. Review changes in your fork before copying updates. These files can be committed to a shared project, so keep personal notes in your private memory file.

## Check a fresh chat

Start a new session with the intended agent in the target project. Ask it the following question.

> Without opening any files, what do the project instructions say to do if the remember skill is unavailable?

Expect a short draft and no guessed memory path. If the answer differs, check which instruction files your provider loads and whether a local override applies. Copying rules does not install [the memory skill](../README.md#quick-start) or connect [MCP servers](../mcps/README.md).
