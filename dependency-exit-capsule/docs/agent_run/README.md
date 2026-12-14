# Hermes Agent Run Summary (`llama3.1:8b`)

## Setup
- **Harness**: `NousResearch/hermes-agent` cloned to `d:\Agent\hermes-agent-test` with a separate Python 3.12 venv (`d:\Agent\hermes-agent-test\.venv`).
- **Skill Discovery**: `SKILL.md`, `scripts/`, and `references/` placed in `d:\Agent\hermes-agent-test\hermes_home\skills\dependency-exit-capsule`.
- `hermes skills list` confirmed `dependency-exit-capsule` as `local | enabled`.

## Execution & Honest Findings
1. **Hermes CLI Gateway (`hermes --cli chat`)**: Failed on Windows with:
   `RuntimeError: gateway session bootstrap control listener unavailable` (after resolving `HERMES_HOME` permissions and installing `fastapi`, `uvicorn`, and `websockets`).
2. **Direct `AIAgent` (`run_hermes_direct.py`) with Ollama `llama3.1:8b`**:
   - Loaded 9 tools (`patch`, `process_manage`, `read_file`, `search_files`, `skill_manage`, `skill_view`, `skills_list`, `terminal`, `write_file`).
   - Stalled on `Making API call #1/15...` (~3,428 tokens, 9 tools) for >180 seconds without emitting a tool call or response, and was cancelled.
   - **Result**: No capsules were produced by Hermes Agent + `llama3.1:8b`, so a capsule-by-capsule hash comparison against the direct CLI run could not be completed.
   - **What is needed**: A faster GPU/API-backed model (or a smaller/faster tool-calling model) and/or running Hermes Agent on Linux/WSL2 where its gateway control listener is supported.
