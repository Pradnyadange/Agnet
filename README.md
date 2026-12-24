# Dependency Exit Capsule: H26_Softerror_TrustLedger

Hackathon Track 2 (Maintenance Agent Skill) | Target repository: LinkWatch | Living spec version 2

A tool that helps a maintainer safely stop using a risky dependency, and a web service that lets anyone inspect the evidence.

## The One-Sentence Pitch
Point the skill at a Python repository. It finds dependencies that look risky, shows exactly where they are used via AST analysis, asks an open-weight model (or offline rule base) for a replacement, runs the repo's own tests and behavior equivalence probes in isolated environments, and records everything in a SHA-256 sealed Dependency Exit Capsule that keeps what was **OBSERVED** strictly apart from what was **AI-GENERATED**.

## Architecture

- **Engine (`dependency-exit-capsule/scripts/`)**:
  - `run_pipeline.py`: End-to-end static analysis pipeline (fetch, manifest parse, parallel PyPI metadata scan, policy-driven action decision, AST usage mapping, model/offline proposal + validation gate, capsule build, SHA-256 manifest, optional Supabase sync).
  - `scan_risk.py`, `map_usage.py`, `propose_replacement.py`, `run_diff_tests.py`, `equivalence_check.py`, `build_capsule.py`, `export_capsule.py`, `verify_capsule.py`, `supabase_store.py`.
- **Policy & Schemas (`dependency-exit-capsule/references/`)**:
  - `risk_policy.json`, `capsule-schema.json`, `stdlib_introduced.json`, `supabase_schema.sql`, `patches/`.
- **Run Data (`dependency-exit-capsule/assets/runs/<run_id>/`)**:
  - Schema-validated JSON capsules, `run.json` metadata, `manifest.json` SHA-256 hashes, `evidence/` logs, and maintainer `exports/` (`change.patch`, `pr_description.md`, `commit_message.txt`).
- **Viewer (`dependency-exit-capsule/app.py`, `dependency-exit-capsule/viewer/`)**:
  - Streamlit web service displaying Analyze runner, Overview status counts & failure visibility, Capsule (`OBSERVED` vs `AI-GENERATED`, equivalence probes, maintainer export downloads), Blast Radius AST graph, Differential Test Proof, Integrity Verification, and Risk Policy.

## Quick Start

### 1. Requirements & Install
- Python 3.12+
- Install dependencies:
  ```bash
  pip install -r dependency-exit-capsule/requirements.txt
  ```

### 2. Run End-to-End Static Pipeline
All commands are run from `dependency-exit-capsule/`:
```bash
cd dependency-exit-capsule

# Offline rule-based run across all dependencies
python scripts/run_pipeline.py --repo-url https://github.com/rishrek/LinkWatch --offline --all-deps

# Or using local Ollama
python scripts/run_pipeline.py --repo-url https://github.com/rishrek/LinkWatch --provider ollama --model-id llama3.1:8b --all-deps
```

### 3. Run Per-Dependency & Export / Verify
```bash
python scripts/scan_risk.py --repo <path> --out assets/scan.json
python scripts/map_usage.py --repo <path> --dep <name> --out assets/usage_<name>.json
python scripts/propose_replacement.py --dep <name> --usage-file assets/usage_<name>.json --offline --out assets/proposal_<name>.json
python scripts/run_diff_tests.py --repo <path> --proposal assets/proposal_<name>.json --out assets/diff_<name>.json
python scripts/build_capsule.py --dep <name> --out assets/capsules/
python scripts/export_capsule.py --run-dir assets/runs/<run_id>
python scripts/verify_capsule.py assets/runs/<run_id>/manifest.json
```

### 4. Launch Web Viewer & Run Tests
```bash
cd dependency-exit-capsule
streamlit run app.py
```
View locally at `http://localhost:8501`.

Run the test suite (`38 passed`):
```bash
cd dependency-exit-capsule
python -m pytest -q
```

## Deployment, Rate Limits & Cost Safety

- **Deployable Web Service (Render / Cloud)**:
  - **Branch**: `master`
  - **Build Command**: `pip install -r dependency-exit-capsule/requirements.txt`
  - **Start Command**:
    ```bash
    cd dependency-exit-capsule && streamlit run app.py --server.headless true --server.address 0.0.0.0 --server.port $PORT
    ```
- **Optional Supabase Persistence**:
  - Run `dependency-exit-capsule/references/supabase_schema.sql` in your Supabase SQL Editor to create `public.runs` and `public.capsules`.
  - Set `SUPABASE_URL` and `SUPABASE_KEY` in environment variables (`.env` locally, or Render **Environment** tab). When unset, the app runs cleanly using local `assets/runs/` JSON storage.
- **API Keys & Secrets**:
  - Never commit API keys or `.env` files (`.env` is gitignored). Optional tokens (`GITHUB_TOKEN`, `SUPABASE_URL`, `SUPABASE_KEY`) are read from environment variables only, and secrets are redacted from prompts and logs.
- **Rate Limits & No Surprise Charges**:
  - PyPI lookups are bounded (`pypi_max_workers: 8`, `pypi_retry_attempts: 3`, `pypi_backoff_seconds: 1.5`) and dependency analysis is capped at `max_dependencies_hard: 100` in `dependency-exit-capsule/references/risk_policy.json`.
  - Default inference uses local Ollama or `--offline` rule-based fallback, so no paid cloud API calls are made unless explicitly configured.

## Model Information
- **Default Local Models**: Llama 3.1 8B (`llama3.1:8b`) / Qwen 2.5 Coder 7B (`qwen2.5-coder:7b`) via Ollama
- **Privacy Note**: Local mode (`--provider ollama`) and `--offline` send zero model inference traffic externally.

## Honest Limitations
1. **Test Suite Coverage**: Results only cover what the repo's existing test suite exercises. Uncovered call sites are reported as `unverified` or `not_testable`.
2. **Python Only**: The AST mapper and test harness are specialized for Python projects.
3. **Model Quality & Validation Gate**: Small local models can propose weak or incomplete replacements; the validation gate (`sys.stdlib_module_names`, Python version compatibility, API symbol coverage check, and pytest/equivalence checks) determines acceptance, not model confidence.
4. **Static Mode**: External repository URLs run in static mode (`tests_executed=false`) and never execute target repository code.
