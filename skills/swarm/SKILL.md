---
name: swarm
description: Coordinate multiple agents when the user explicitly asks for a swarm or invokes $swarm. Ask which available agents to use before delegating.
---

# Choose the team first

1. Identify the task and check the host's available agents, models and concurrency. In T3 Code, use `orchestrator_capabilities` for provider choices and obey the host's routing rules. Never assume a provider is connected.
2. Ask one short question using the host's interactive picker when available. “Which agents should work on this?” Show actual available choices, a suggested division of work and a solo option. If the user has already named the team, offer that selection for confirmation. If only one provider is available, offer distinct roles on that provider when supported.
3. **Wait for an explicit answer.** No delegation, edits or automatic selections while waiting. On cancellation, stop. If the host cannot delegate, say so and offer solo work. Never silently substitute a provider.

## Coordinate

- Assign each chosen agent a concrete deliverable and acceptance check. Split independent work by file ownership. Sequence dependent work and keep reviewers read-only.
- Give each agent only the context it needs. Exclude credentials, unrelated history and private memory. Forbid nested delegation. Do not authorize publishing, deployment or destructive changes through a swarm request alone.
- Use the host's delegation tools. Respect its limits, waiting protocol and cancellations. If a chosen agent fails, report the gap before switching agents.
- Inspect the combined diff, resolve overlaps and run relevant checks. Return one short result, material risks and failed checks. Omit agent transcripts and routine status.
