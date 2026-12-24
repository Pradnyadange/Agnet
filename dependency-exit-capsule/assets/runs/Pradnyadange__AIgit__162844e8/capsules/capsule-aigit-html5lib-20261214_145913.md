# Dependency Exit Capsule: `html5lib`

- **Capsule ID**: `capsule-aigit-html5lib-20261214_145913`
- **Generated At**: `2026-12-14T14:59:13.611044+00:00`
- **Status**: **NOT_RUN**
- **Target Repository**: `AIgit` (162844e)
- **Maintenance Problem**: Dependency 'html5lib' analyzed during static risk triage. Action: replace. deprecation signal in PyPI description or classifiers

## 1. Observed Evidence

### Risk Indicators
| Indicator | Value | Source | Fetched At |
|---|---|---|---|
| days_since_release | `2365` | [https://pypi.org/pypi/html5lib/json](https://pypi.org/pypi/html5lib/json) | 2026-12-14T14:57:20.095503+00:00 |
| yanked | `False` | [https://pypi.org/pypi/html5lib/json](https://pypi.org/pypi/html5lib/json) | 2026-12-14T14:57:20.095503+00:00 |

### Code Usage (0 locations across 403 files)
| File:Line | Kind | Symbol | Covered By Tests |
|---|---|---|---|

### Test Results Diff
- **Baseline**: 0 passed, 0 failed
- **Candidate**: 0 passed, 0 failed
- **New Failures**: 0
- **pip check**: Tests not run in static analyze mode.

## 2. AI-Generated Proposal
- **Proposed Replacement**: `httpx` (pypi)
- **Provenance**: Provider `ollama` | Model `gemma2:2b` | License `Gemma Terms of Use `
- **API Coverage Gate**: 100%

### Migration Steps
1. Upgrade to version 0.2.0 of `httpx` or newer.
1. For compatibility with legacy code, the migration process should include a test suite and refactor the code to use the new features.
1. Review the new API documentation of `httpx` to ensure it aligns with the desired functionality.

### Suggested Tests
- Test the functionality of the `httpx` library with a diverse set of examples to ensure it handles all the existing functionality of `html5lib`.

### Compatibility Gaps & Open Concerns
- [AI] Ensure that the new `httpx` library handles all the existing functionality of `html5lib` in terms of input/output, error handling, and data manipulation.
- [OBSERVED] Static analysis mode only: test execution not run.
- [OBSERVED] Public repositories and Python projects only.
- [OBSERVED] Small models can propose weak replacements; validation gate determines acceptance.

## 3. Evidence Hashes
| Evidence File | SHA-256 | Command | Captured At |
|---|---|---|---|
| `assets/runs/Pradnyadange__AIgit__162844e8/evidence/html5lib_raw_model_response.json` | `9ad9c9e10bc6c220da65494ef86d8421756f10e8591fb5c7d056650b81e3c0a2` | `ollama run gemma2:2b` | 2026-12-14T14:59:13.611044+00:00 |
