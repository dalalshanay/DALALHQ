[WIZZHQ](../README.md) / Skills

# Community skills

Pick a skill by task. [skills.json](skills.json) lists 49 individually selectable skills. The gstack section links 12 more workflows with a separate installer. WIZZHQ's own [`$remember`](remember/SKILL.md) works independently.

[Packs](#packs) · [Planning](#planning) · [Engineering](#engineering) · [Design](#design) · [Agent tools](#agent-tools) · [Setup](#setup)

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

## Packs

Preview a pack before enabling it. Run these commands from the WIZZHQ root.

```bash
./scripts/setup.sh --pack essentials --dry-run
./scripts/setup.sh --pack essentials
```

The `essentials` pack selects `karpathy-guidelines`, `skill-cleaner`, `deslop`, `prototype`, `research`, `dogfood` and `markdown-converter`. Repeat `--pack` to combine packs. Overlapping skills install once. Successful setup saves the selected flags in [skills.json](skills.json) so you can commit them to your fork. To skip specific skills, enable individual entries instead.

### Karpathy guidelines

Pack `karpathy` comes from Multica. It adapts Andrej Karpathy’s observations on agent coding mistakes.

| Skill | When to use it |
| --- | --- |
| [karpathy-guidelines](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md) | State assumptions, make focused edits and define how to verify the result. |

### Matt Pocock

Pack `pocock` adds ten workflows. The existing `grill-me`, `handoff` and `codebase-design` entries remain independent. Review tracker settings before publishing specs or tickets.

| Skill | When to use it |
| --- | --- |
| [prototype](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/prototype/SKILL.md) | Test a design question with a throwaway prototype. |
| [research](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/research/SKILL.md) | Collect primary sources and write up findings. Assumes a host with background agents. |
| [to-spec](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/to-spec/SKILL.md) | Turn a discussion into a specification for the project tracker. |
| [improve-codebase-architecture](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/improve-codebase-architecture/SKILL.md) | Find overly exposed internals and review candidate module boundaries. |
| [domain-modeling](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/domain-modeling/SKILL.md) | Define terms and record architectural decisions. |
| [diagnosing-bugs](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/diagnosing-bugs/SKILL.md) | Reproduce a hard failure and test possible causes. |
| [to-tickets](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/to-tickets/SKILL.md) | Split a specification into tickets with dependency links. |
| [triage](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/triage/SKILL.md) | Investigate and categorize issues and external pull requests. |
| [teach](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/teach/SKILL.md) | Plan a lesson and track progress across sessions. |
| [writing-for-agents](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/writing-for-agents/SKILL.md) | Write instructions for coding agents and skill files. |

### Andrew Wilkinson · astack

Pack `astack` uses Node.js 20+ for its scripts. Review deployment access before using `oneshot`.

| Skill | When to use it |
| --- | --- |
| [deslop](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/deslop/SKILL.md) | Tighten generic copy, interface text and code. |
| [dogfood](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/dogfood/SKILL.md) | Walk through a real user journey and replay it after fixes. |
| [harden](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/harden/SKILL.md) | Turn past failures into regression tests. |
| [context](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/context/SKILL.md) | Reconcile earlier decisions with current project evidence. |
| [instrument](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/instrument/SKILL.md) | Check that product analytics capture successful actions once. |
| [discoverability](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/discoverability/SKILL.md) | Investigate search indexing and missing product information. |
| [web-design](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/web-design/SKILL.md) | Define responsive layouts and document design decisions. |
| [web-graphics](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/web-graphics/SKILL.md) | Create editable illustrations, diagrams and icons. |
| [launch](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/launch/SKILL.md) | Prepare release notes, demos and launch assets. |
| [oneshot](https://github.com/ADWilkinson/astack/blob/98c2f788e617a4f47cc6fc80e825e8f9938ed598/skills/oneshot/SKILL.md) | Coordinate implementation through deployment when explicitly authorized. |

### Peter Steinberger

Pack `steipete` includes one document converter. Some tools require Node.js, uvx, GitHub access or an external model account.

| Skill | When to use it |
| --- | --- |
| [skill-cleaner](https://github.com/steipete/agent-scripts/blob/ee5f52261134b24267290a093c390674bc7c03ff/skills/skill-cleaner/SKILL.md) | Audit duplicate skills and the context they consume. |
| [create-cli](https://github.com/steipete/agent-scripts/blob/ee5f52261134b24267290a093c390674bc7c03ff/skills/create-cli/SKILL.md) | Design command arguments, help, errors and dry runs. |
| [markdown-converter](https://github.com/steipete/agent-scripts/blob/ee5f52261134b24267290a093c390674bc7c03ff/skills/markdown-converter/SKILL.md) | Extract Markdown from documents with uvx and MarkItDown. |
| [oracle](https://github.com/steipete/agent-scripts/blob/ee5f52261134b24267290a093c390674bc7c03ff/skills/oracle/SKILL.md) | Ask a second model to review selected files. Check what leaves the device first. |
| [github-deep-review](https://github.com/steipete/agent-scripts/blob/ee5f52261134b24267290a093c390674bc7c03ff/skills/github-deep-review/SKILL.md) | Check a GitHub report against current code. |
| [project-structure](https://github.com/steipete/agent-scripts/blob/ee5f52261134b24267290a093c390674bc7c03ff/skills/project-structure/SKILL.md) | Map TypeScript or Swift symbols with Node.js 23.6+ or tsx. |
| [agent-transcript](https://github.com/steipete/agent-scripts/blob/ee5f52261134b24267290a093c390674bc7c03ff/skills/agent-transcript/SKILL.md) | Prepare a redacted transcript for an issue or pull request. |
| [codex-debugging](https://github.com/steipete/agent-scripts/blob/ee5f52261134b24267290a093c390674bc7c03ff/skills/codex-debugging/SKILL.md) | Investigate issues in the Codex CLI and app server. |

### Garry Tan and gstack

These 12 workflows use gstack’s generated Codex files and compiled helpers. Install them separately through [gstack’s Codex setup](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/docs/install.md). WIZZHQ does not execute that installer or remove its files.

<details>
<summary>Optional gstack setup for Codex</summary>

Review the upstream installer first. It needs Git and Bun. This installs gstack’s core set, its updater and six extra workflows. The upstream installer controls updates and may add other core skills.

```bash
git clone https://github.com/garrytan/gstack.git "$HOME/gstack" &&
  git -C "$HOME/gstack" checkout --detach 37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b &&
  (cd "$HOME/gstack" && ./setup --host codex --add-include design-review,design-consultation,devex-review,benchmark,canary,retro)
```

</details>

| Skill | When to use it |
| --- | --- |
| [office-hours](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/office-hours/SKILL.md) | Test a product idea against customer demand. |
| [plan-ceo-review](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/plan-ceo-review/SKILL.md) | Review product strategy and scope. |
| [plan-eng-review](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/plan-eng-review/SKILL.md) | Check architecture, failure cases and test coverage. |
| [design-review](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/design-review/SKILL.md) | Find and fix visual issues in a running interface. |
| [qa](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/qa/SKILL.md) | Test a working product and verify fixes. |
| [design-consultation](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/design-consultation/SKILL.md) | Choose a visual direction and design system. |
| [devex-review](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/devex-review/SKILL.md) | Try the developer setup and flag friction. |
| [benchmark](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/benchmark/SKILL.md) | Measure web performance regressions. |
| [canary](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/canary/SKILL.md) | Check a deployment for new failures. |
| [careful](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/careful/SKILL.md) | Flag potentially destructive commands. |
| [retro](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/retro/SKILL.md) | Review a week of engineering work. |
| [gstack-ship](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/ship/SKILL.md) | Prepare a release, run checks and open a pull request when authorized. |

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
