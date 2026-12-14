# Engineering delivery

## Requirement Coverage Gate

Compare the actual diff and behavior with the request and existing contracts. For simple changes check directly. Track individual requirements when several can succeed or fail independently.

Verify dependencies, permissions, data and failure paths before relying on them. Never fake success or silently substitute mocks, placeholders or weaker checks. Label explicitly requested demos. Report gaps or deviations with impact and what remains.

## Side-Effect / Cleanup Gate

Before editing, inspect existing changes (`git status --short` in Git). Preserve unrelated work, including edits within shared files. Before creating temporary resources, running builds/debug sessions or changing the environment, apply `capabilities/cleanup.md`. Reassess ownership as new effects arise. For edits alone, inspect the final diff and status and run `git diff --check` where available.

## Delivery Checks

Self-review and verify the requested behavior and affected callers with focused checks. Expand regression with impact. Distinguish static inspection from execution and disclose missing validation.

For UI or animation, inspect key states in the target runtime or browser (see `capabilities/browser.md`), capture and inspect screenshots when possible, and test interactions. Explain any inspection limits.

Report the outcome, evidence and any material decisions, retained resources, risks or gaps.

## Cross-Review Gate

Explicit cross-review or review-and-fix request: after self-review follow `capabilities/cross-review.md` without asking again for the first round. Verify findings, fix valid issues in scope, retest and continue authorized rounds in the same reviewer session with stable finding IDs.

Otherwise recommend a reviewer, reason and scope for security, critical data flows, multi-step writes or transactions, cross-module refactors, production readiness or unresolved uncertainty. Ask before dispatch, after self-review. Without prior authorization in headless mode, report pending approval. For optional review, never pause implementation for this decision.
