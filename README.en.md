# Personal AI toolkit

[简体中文](README.md)

Use the [entry template](config/entry.example.md) in the client's user instructions. Replace `<AI_PROMPT_ROOT>` with this repository's absolute path, set the preferred language in the first line and preserve client-specific settings.

The model chooses its workflow. No startup reads or scripts are required. The [Skill index](capabilities/skills.md) and [runtime notes](capabilities/runtime.md) are references. [Dispatch limits](roles/dispatch.md) apply before launching agents.

## Runtime registry

The registry keeps runtime support data-driven. The tools iterate over locally registered runtimes instead of branching on product names. Runtime names may appear in replaceable starter data, but machine-specific availability and verified behavior belong in `.local/`.

Initialize and inspect the local registry:

```sh
python tools/runtime_state.py init
python tools/runtime_state.py runtime list
```

Register another runtime without changing central code:

```sh
python tools/runtime_state.py runtime add <runtime-id> \
  --commands-json '["<command>"]' \
  --capabilities-json '["agent","review","skills"]'
```

See [`config/README.md`](config/README.md) for registry configuration and options. On systems where the command is `python3`, use that instead of `python`.

## Upstream Skills

GitHub-sourced Skills can include an `UPSTREAM.json` manifest. Use `tools/skill_upstream.py` to inspect and update them:

```sh
python3 tools/skill_upstream.py list
python3 tools/skill_upstream.py check --force
python3 tools/skill_upstream.py update tdd             # preview
python3 tools/skill_upstream.py update tdd --apply     # apply
python3 tools/skill_upstream.py adopt <name> --repo owner/repo --path <subdirectory>
```

Updates use a three-way merge to preserve local changes. Review conflicts and newly added scripts or network calls before accepting upstream changes. An upstream update is not applied without user confirmation.

## Maintenance

Before changing prompts or documentation, read [`CONTRIBUTING.md`](CONTRIBUTING.md). It defines the boundary between human-facing documentation and machine-facing prompts.

Useful tools include:

- `tools/runtime_state.py` — Initialize, migrate, inspect, and update local runtime/state data.
- `tools/doctor.py` — Read-only checks of the local registry across platforms.
- `tools/sync_skills.py` — Sync Skills declared by registered runtimes.
- `tools/skill_upstream.py` — Track and merge updates from upstream Skill sources.
- `tools/gen-index.py` — Generate or validate the Skill discovery index.

Run the repository's tests with:

```sh
python -m unittest discover -s tests
```
