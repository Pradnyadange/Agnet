# Clean-Clone Test Report

**Date (UTC):** 2026-12-14  
**Temp Directory:** `C:\Users\pradn\AppData\Local\Temp\dec_clean_clone_test`  
**Python Version:** Python 3.12.10  

## 1. Setup & Issue Found
1. Copied `d:\Agent\dependency-exit-capsule` (excluding `.venv`, `__pycache__`, `.pytest_cache`, `work`, `scratch`) into `C:\Users\pradn\AppData\Local\Temp\dec_clean_clone_test`.
2. Created a fresh Python 3.12 virtual environment (`py -3.12 -m venv .venv`) and installed `requirements.txt`.
3. **Issue Found & Fixed**: The initial `pytest -q` run failed 1/38 tests (`test_breaking_fixture_pipeline_produces_failed_capsule`) with `ModuleNotFoundError: No module named 'toml'` because `toml==0.10.2` was missing from `requirements.txt`. Added `toml==0.10.2` to `requirements.txt`.

## 2. Test Suite (`python -m pytest -q`)
```text
......................................                                   [100%]
38 passed in 18.37s
```

## 3. Streamlit Viewer Smoke Check
Started `streamlit run app.py --server.headless true --server.port 8599` and probed `http://localhost:8599`:
```text
VIEWER_STATUS: 200
```

## 4. Static Pipeline Run (`https://github.com/rishrek/LinkWatch`)
```powershell
.\.venv\Scripts\python.exe scripts/run_pipeline.py --repo-url https://github.com/rishrek/LinkWatch --offline --all-deps --out-base "$tmp\clean_runs"
```
Output:
```text
Repository fetched: rishrek/LinkWatch (f52f3930), 55 files
Discovered 14 dependencies across manifests: requirements-dev.txt, requirements.txt, pyproject.toml
PyPI metadata fetched for 14 dependencies.
Analysis complete. 14 capsules built and sealed in assets/runs/rishrek__LinkWatch__f52f3930/
```
All 14 capsules were built and sealed with 0 failed dependencies.
