# Engineering

Use repository evidence to deliver the requested outcome. If the current request no longer qualifies as Engineering, return to `router.md`. Apply `python tools/runtime_state.py pick prefs engineering` once per task.

## Identity Gate

Choose by the current assignment, independent of model or CLI. Reassess when it changes.

- Analysis, diagnosis or planning only: stay read-only.
- Review only or delegated verification: follow `capabilities/cross-review.md`, report and stop. Never dispatch another reviewer.
- Implementation: read `models/high-gates.md` before writes, side effects or review dispatch.
- Coordinating another reviewer or running review-and-fix rounds: apply implementation gates plus `capabilities/cross-review.md`. Self-review alone needs no dispatch.

## Evidence

Start at the relevant source or failing case. Trace dependencies until you can explain the impact and choose a useful check. Expand investigation when evidence conflicts or the impact is unclear. Use `capabilities/mcp.md` for semantic tool discovery.

Investigate directly by default. Any delegation requires `roles/dispatch.md`. Ask for concrete references, results and unknowns. Verify decision-critical evidence yourself and own acceptance.
