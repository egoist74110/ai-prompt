# Dispatch Protocol

Applies to every agent launch, including CLI and session tools.

## Launch gate

- High-tier families: Claude Fable, Claude Opus, GPT Astra (e.g. `gpt-6-astra`, `gpt-6.3-astra`), Gemini Argon, Gemini Neon (e.g. `gemini-4-neon`), and the Gemini orchestrators (`gemini-pro-orchestrator-neon`, `gemini-pro-orchestrator-g1-pro`), including versioned IDs, effort-suffixed IDs, and aliases.
- Verify top-level status and worker identity before every launch. Delegated workers (even `lead`) never launch agents. No dispatcher workaround.
- High-tier: only allowlisted `review` or `escalate`, subject to the specific eligibility exceptions below. Require explicit user approval per launch this session. A user request naming high-tier review or intervention counts. Otherwise give role, model, scope and why regular models fall short, then wait. No implied approvals.
- Delegate on request, authorized workflow requirement or clear benefit. Otherwise handle small tasks directly. Minimize and reuse workers.

## Prompt

First line: `role: <name>` (lead/build/test/hotfix/review/scout). Use the actual work role even for escalation. Include goal, scope, checks, Skills the worker must load and known build/hotfix domain.

CLI: follow `capabilities/runtime.md`. Attach a monitor at launch across runtime families, use native notices within one. Await completion, abnormal exit or timeout before using results or ending the turn.

## Model choice

Match work to role. Only use the `escalate` list for problems regular models failed to solve. Never relabel for access.

`python tools/runtime_state.py pick prefs roles` reads the strict allowlist in `.local/prefs.json` `roles.<name>` `models`. Resolve explicit `use` aliases only. Exclude unknown models, incapable runtimes and ineligible tiers. Rank eligible entries:

1. The user's choice if it matches an eligible entry.
2. Follow `domains` runtime order for the domain. This overrides step 3. Split mixed work if possible, else skip domain ranking.
3. Apply role `notes`, then prefer the candidate whose `runtime` is your own runtime, then `models` order.

No eligible entry or invalid list: work directly if optional, otherwise report blocked. Only the user can waive limits, regardless of quota claims.

User-approved build exception (2026-12-12): `gpt-6.3-astra` at low effort is on the `build` allowlist although Astra is high-tier. It is eligible for `build` only when it is listed in `roles.build.models`; this does not open other high-tier models or other efforts for `build`.

User-approved Blender verification exception (2026-12-11): for actual Blender playback and visual verification of character models, skinning, animation, or physics, the Codex parent dispatches a `test` worker pinned to `gpt-6.1-terra` at medium effort. This extends the test allowlist only for that Blender work.

Pin the model explicitly and use its configured effort (omit if absent). Skip tools unable to pin. Never inherit or default.

If out of quota, rate-limited or unavailable, fall back to the remaining `models` on that list. Never switch roles or upgrade effort.

## Report

Report actual role, runtime, model, effort and any fallback with reason.
