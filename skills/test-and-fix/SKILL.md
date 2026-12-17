---
name: test-and-fix
description: Diagnose a failing behavior, drive a feature with tests, or verify a fix. Use for regressions, intermittent failures, and changes with observable acceptance criteria.
---

# Test and fix

Choose the entry point that fits the request. For verification alone, run checks and report results without editing.

## Establish evidence

- **Bug** — Record the smallest input, expected outcome and actual failure. Reproduce on the current revision. Compare with a nearby working case and trace the first point where their behavior differs.
- **Intermittent failure** — Capture the seed, timing, ordering or environment that distinguishes failures. Control one variable per trial. Treat a single passing rerun as inconclusive.
- **Feature** — Turn the requirement into an observable example and a boundary case. Use the nearest existing test suite that exercises the behavior.

## Make the change

1. State a cause and a prediction that could disprove it. For new behavior, state the missing capability instead.
2. Add or isolate a focused test when feasible. Run it before implementation. Confirm it fails for the intended reason. A broken fixture or missing dependency proves nothing about the behavior.
3. Make the smallest change that resolves the observed failure. If the prediction fails, revisit the evidence before adding another fix.
4. Rerun the test and a neighboring case that should stay unchanged. Refactor only while the checks pass. If automation is impractical, use a repeatable manual check and record its limits.

## Verify the result

Exercise the original path again. Expand checks to affected callers, integration boundaries and relevant build or type checks. Review the diff for unrelated edits or assertions weakened to get a pass. Report what changed, which checks actually ran, and what remains unverified.
