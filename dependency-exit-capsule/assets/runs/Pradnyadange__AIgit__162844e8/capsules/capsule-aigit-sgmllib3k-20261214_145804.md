# Dependency Exit Capsule: `sgmllib3k`

- **Capsule ID**: `capsule-aigit-sgmllib3k-20261214_145804`
- **Generated At**: `2026-12-14T14:58:04.185996+00:00`
- **Status**: **NO_VALID_PROPOSAL**
- **Target Repository**: `AIgit` (162844e)
- **Maintenance Problem**: Dependency 'sgmllib3k' analyzed during static risk triage. Action: replace. no release in 5956 days (threshold 730)

## 1. Observed Evidence

### Risk Indicators
| Indicator | Value | Source | Fetched At |
|---|---|---|---|
| days_since_release | `5956` | [https://pypi.org/pypi/sgmllib3k/json](https://pypi.org/pypi/sgmllib3k/json) | 2026-12-14T14:57:20.176154+00:00 |
| yanked | `False` | [https://pypi.org/pypi/sgmllib3k/json](https://pypi.org/pypi/sgmllib3k/json) | 2026-12-14T14:57:20.176154+00:00 |

### Code Usage (0 locations across 403 files)
| File:Line | Kind | Symbol | Covered By Tests |
|---|---|---|---|

### Test Results Diff
- **Baseline**: 0 passed, 0 failed
- **Candidate**: 0 passed, 0 failed
- **New Failures**: 0
- **pip check**: Tests not run in static analyze mode.

## 2. AI-Generated Proposal
- **Proposed Replacement**: `no_valid_proposal` (stdlib)
- **Provenance**: Provider `ollama` | Model `gemma2:2b` | License `Gemma Terms of Use `
- **API Coverage Gate**: 0%

### Migration Steps

### Suggested Tests

### Compatibility Gaps & Open Concerns
- [AI] Candidate rejected by validation gate: unknown replacement type
- [OBSERVED] Static analysis mode only: test execution not run.
- [OBSERVED] Public repositories and Python projects only.
- [OBSERVED] Small models can propose weak replacements; validation gate determines acceptance.

## 3. Evidence Hashes
| Evidence File | SHA-256 | Command | Captured At |
|---|---|---|---|
| `assets/runs/Pradnyadange__AIgit__162844e8/evidence/sgmllib3k_raw_model_response.json` | `41016245b756c50a492f761820e6450bb086bf778acd74f944804cfac6f84d03` | `ollama run gemma2:2b` | 2026-12-14T14:58:04.185996+00:00 |
