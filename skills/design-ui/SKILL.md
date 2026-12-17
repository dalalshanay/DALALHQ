---
name: design-ui
description: Design, implement, or review a web interface. Use for visual direction, responsive layouts, interaction states, and accessibility checks.
---

# Design and check an interface

Start with the action a person needs to complete. Identify what they must see to make that decision. For a review, inspect the current interface and report findings without editing unless asked.

## Build around the task

- Inspect nearby screens, components, tokens and real content first. Preserve established conventions unless the brief calls for a redesign.
- Pick a representative example and an awkward one, such as a long filename or a missing avatar. Use both while choosing the layout.
- Give the primary decision visual priority. Group related controls by proximity. Use shared type, spacing and color tokens for repeated roles.
- Choose a visual detail tied to the product. A print shop might show paper texture and actual trim sizes. A monitoring console might align timestamps and highlight the first failure.
- Decide what happens when width shrinks. Keep the main action reachable and secondary actions discoverable. Preserve meaningful reading order.

## Walk the interaction

Trace one complete path from entry to success and one recovery path. For example, submit invalid input, correct it without losing other fields, then submit once successfully. Cover loading, empty, error and disabled states where relevant.

Check keyboard navigation, visible focus, labels, contrast, reduced motion and feedback that works without color. For a dialog, test Escape and focus return. Prefer native controls.

When the environment supports it, inspect the rendered result at narrow and wide widths. Check for clipped text, unintended scrolling, layout shifts and obscured controls. Rerun the affected path after changes. Report concrete observations and distinguish visual checks from code inspection.
