# Dependency Exit Capsule: `langdetect`

- **Capsule ID**: `capsule-aigit-langdetect-20261214_163956`
- **Generated At**: `2026-12-14T16:39:56.686258+00:00`
- **Status**: **NOT_RUN**
- **Target Repository**: `AIgit` (162844e)
- **Maintenance Problem**: Dependency 'langdetect' analyzed during static risk triage. Action: replace. no release in 2047 days (threshold 730)

## 1. Observed Evidence

### Risk Indicators
| Indicator | Value | Source | Fetched At |
|---|---|---|---|
| days_since_release | `2047` | [https://pypi.org/pypi/langdetect/json](https://pypi.org/pypi/langdetect/json) | 2026-12-14T16:39:25.384059+00:00 |
| yanked | `False` | [https://pypi.org/pypi/langdetect/json](https://pypi.org/pypi/langdetect/json) | 2026-12-14T16:39:25.384059+00:00 |

### Code Usage (0 locations across 403 files)
| File:Line | Kind | Symbol | Covered By Tests |
|---|---|---|---|

### Test Results Diff
- **Baseline**: 0 passed, 0 failed
- **Candidate**: 0 passed, 0 failed
- **New Failures**: 0
- **pip check**: Tests not run in static analyze mode.

## 2. AI-Generated Proposal
- **Proposed Replacement**: `langdetect` (pypi)
- **Provenance**: Provider `ollama` | Model `gemma2:2b` | License `Gemma Terms of Use `
- **API Coverage Gate**: 100%

### Migration Steps
1. Upgrade `langdetect` to the latest version (e.g., 3.0.1) available on PyPI.
1. Identify specific use cases of `langdetect` in the application and refactor them where possible to leverage the benefits of the stdlib alternative.

### Suggested Tests
- Write unit tests for the `langdetect` module to ensure its correct usage after the migration.

### Compatibility Gaps & Open Concerns
- [AI] Potential incompatibility 1: Verify that the standard library replacement for `langdetect` handles all use cases.
- [OBSERVED] Static analysis mode only: test execution not run.
- [OBSERVED] Public repositories and Python projects only.
- [OBSERVED] Small models can propose weak replacements; validation gate determines acceptance.

## 3. Evidence Hashes
| Evidence File | SHA-256 | Command | Captured At |
|---|---|---|---|
| `assets/runs/Pradnyadange__AIgit__162844e8/evidence/langdetect_raw_model_response.json` | `15159d0ea3a893f85b3df9197421246eaee9e4642aeca1a430df9c6736e923f2` | `ollama run gemma2:2b` | 2026-12-14T16:39:56.686258+00:00 |
