# Demo Script

## Prerequisites
- Activate the Python 3.12 virtual environment: `d:\Agent\.venv\Scripts\Activate.ps1`
- Working directory: `d:\Agent\dependency-exit-capsule`

## Demo Steps

### Step 1: Launch the Streamlit Viewer (~5s)
```powershell
streamlit run app.py
```
- **Expected on-screen result**: Viewer opens at `http://localhost:8501` with the **Run Selector** in the sidebar showing stored runs (`LinkWatch | tested | 4 capsules | ... UTC`, `LinkWatch | static | 7 capsules | ... UTC`, etc.).
- **Fallback**: If port 8501 is busy, run `streamlit run app.py --server.port 8502`.

### Step 2: Inspect the LinkWatch Tested Run (~10s)
- Select `20261023_232609` (`LinkWatch, tested run`) in the Run Selector.
- **Expected on-screen result**:
  - **Overview Tab**: Shows `Capsules Built: 4`, `Verified: 3`, `Unverified: 1`, `Capsules failed: 0`, and the dependency table (`appdirs`, `toml`, `nose`, `Jinja2`).
  - **Capsule Tab**: Shows `OBSERVED` vs `AI-GENERATED` columns, **Behavior (Equivalence) Probes** (`appdirs` `EQUAL`, `toml` `EQUAL`), and **Maintainer Exports** download buttons (`change.patch`, `pr_description.md`, `commit_message.txt`).
  - **Integrity Tab**: Click **Verify Integrity** → `Verification Succeeded: All hashes match.`
- **Fallback**: Run `python scripts/verify_capsule.py assets/runs/20261023_232609/manifest.json` in terminal to show cryptographic verification directly.

### Step 3: Inspect the LinkWatch Static Run (~10s)
- Select `rishrek__LinkWatch__f52f3930` (`LinkWatch, static run`) in the Run Selector.
- **Expected on-screen result**: Every capsule has status `not_run` (`tests_not_executed`) or `no_action` (`healthy_no_action`), and `pr_description.md` exports explicitly state `"tests were not run"`.
- **Fallback**: Re-run static analysis in ~35s via `python scripts/run_pipeline.py --repo-url https://github.com/rishrek/LinkWatch --offline --all-deps`.

### Step 4: Run Test Suite (~20s–90s)
```powershell
python -m pytest -q
```
- **Expected on-screen result**: `38 passed`.
- **Fallback**: Run `python -m pytest tests/test_phase3_stage_a.py -q` (~1s) to demonstrate export and equivalence checks quickly.

> [!NOTE]
> **Incomplete / Not Stored**: A newly named small external Python repository and a stored `"unsupported: Python only"` non-Python repository run were not added because no external repository name was specified.
