[WIZZHQ](../README.md) / Skills

# Community skills

Pick a skill by task. Each link opens its instructions at the exact revision listed in [skills.json](skills.json). WIZZHQ's own [`$remember`](remember/SKILL.md) works independently.

[Planning](#planning) · [Engineering](#engineering) · [Design](#design) · [Agent tools](#agent-tools) · [Setup](#setup)

## Planning

| Skill | When to use it |
| --- | --- |
| [grill-me](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/grill-me/SKILL.md) | Pressure-test a proposal through focused questions. |
| [brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) | Compare designs before choosing one. |
| [writing-plans](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md) | Break an agreed design into implementation steps. |
| [handoff](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/handoff/SKILL.md) | Summarize unfinished work for another session. |

## Engineering

| Skill | When to use it |
| --- | --- |
| [codebase-design](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/codebase-design/SKILL.md) | Decide where module boundaries belong. |
| [systematic-debugging](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md) | Trace a failure to its cause before changing code. |
| [test-driven-development](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md) | Start a feature or fix with a failing test. |
| [webapp-testing](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/SKILL.md) | Exercise a local web app with Playwright. |
| [vercel-react-best-practices](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices/SKILL.md) | Investigate slow rendering and data fetching in React or Next.js. |
| [requesting-code-review](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/requesting-code-review/SKILL.md) | Prepare a change for review. |
| [verification-before-completion](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md) | Check the result before reporting a task complete. |

## Design

| Skill | When to use it |
| --- | --- |
| [frontend-design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md) | Choose a visual direction and build an interface. |
| [design-taste-frontend](https://github.com/leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md) | Refine layout, typography, spacing, and motion. |
| [web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md) | Review an interface for usability and accessibility issues. |
| [remotion-best-practices](https://github.com/remotion-dev/skills/blob/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-best-practices/SKILL.md) | Find the relevant Remotion guide for a video task. |

## Agent tools

| Skill | When to use it |
| --- | --- |
| [caveman](https://github.com/JuliusBrussee/caveman/blob/c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97/skills/caveman/SKILL.md) | Keep agent responses brief. |
| [find-skills](https://github.com/vercel-labs/skills/blob/97dc068369c333513f644050f39315cb745d73d4/skills/find-skills/SKILL.md) | Search beyond this collection. |
| [skill-creator](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md) | Write and evaluate a reusable skill. |
| [mcp-builder](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/mcp-builder/SKILL.md) | Build an MCP server for an external service. |
| [using-superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-superpowers/SKILL.md) | Coordinate skills from the Superpowers collection. |

## Setup

Review the linked instructions and any scripts first. Some skills need companion tools or guides. Check your agent's existing skills to avoid name conflicts.

In your fork, change `enabled` to `true` for the skills you want in [skills.json](skills.json). Run these commands from the WIZZHQ root.

```bash
./scripts/update.sh --dry-run
./scripts/update.sh
```

For example, enable `grill-me`, then open a fresh Codex chat and try `$grill-me Ask me about my project plan.` To remove it, set its flag to `false` and run update again. See [setup management](../scripts/README.md#commands) for details.

### Maintain your fork

Each source groups skills by GitHub repository and commit (`ref`). Use `path` to locate the folder and `name` to invoke the skill. When updating a source, check every listed folder at the new commit and update its links here. Run update to use the new revision.
