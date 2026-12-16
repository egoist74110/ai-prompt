# Cross-runtime review

Use only for authorized independent reviews. A delegated reviewer is read-only and cannot delegate. Keep the scope, target revision and available checks explicit. See `skills/code-review/SKILL.md` for the review method.

## Reviewer Selection

Apply `roles/dispatch.md` before creating or resuming a reviewer. Select only from the `review` role allowlist, intersected with `.local/runtime.json.runtimes`. The runtime registry cannot add model candidates. Pass the selected model explicitly and use its configured effort. Filter runtimes in this order:

1. `enabled != false` and `capabilities` contains `review`.
2. Resolved executable exists (or minimal discovery resolves it) and `review.args` is configured; an empty args array is valid.
3. Candidate `runtime_identity` is present and differs from the orchestrator/implementer's verified `runtime_identity`.
   - Aliases/wrappers of the same underlying reviewer MUST share one `runtime_identity`.
   - Different registry ids with the same identity are the same runtime for isolation purposes.
   - If either identity cannot be verified, do not claim cross-runtime isolation; choose another verified candidate or report that review isolation is unavailable.
4. Prefer locally verified headless candidates, then `review.priority` descending.

`runtime_identity` is local registry data. Starter identities may be seeded from templates, while custom aliases/wrappers must declare the stable identity they represent.

## Invocation

First round:

```text
<runtime.executable> <runtime.review.args...> <explicit model args...> "<review request>"
```

Later rounds use the verified runtime-native continuation strategy from local registry/state facts. Do not invent resume flags. Resolve executable paths, arguments, model selection, permissions, workspace facts, session refs, and cache locators from current-session/local registry state.

No output, an invocation failure, or a failed resume is not a passing review. On failure, minimally verify executable, workspace access, file-read/command permission, session/cache validity, and stale cache; then either resume successfully, try another eligible identity for a **new** review session, or report failure accurately.

Changing runtime permissions expands AI access and requires user confirmation. Never disable permission checks merely to make review work.

## Follow-up

Verify findings against the actual code before acting. Fix only within the authorized scope. Obtain approval for additional rounds unless already authorized. Model and budget restrictions apply to every launch.

For multiple rounds, keep stable finding IDs and resume the same verified reviewer session. If continuity breaks, report it and ask before replacing the reviewer. Assign a new review ID to a replacement. A failed or empty response cannot establish a pass.

Keep non-secret session references in `.local/state.json` and any necessary review artifacts in `.local/reviews/<review_id>/`. Never persist credentials or secret contents.
