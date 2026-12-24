# Dependency Exit Capsule: `htmldocx`

- **Capsule ID**: `capsule-aigit-htmldocx-20261214_164034`
- **Generated At**: `2026-12-14T16:40:34.465977+00:00`
- **Status**: **NO_VALID_PROPOSAL**
- **Target Repository**: `AIgit` (162844e)
- **Maintenance Problem**: Dependency 'htmldocx' analyzed during static risk triage. Action: replace. no release in 1937 days (threshold 730)

## 1. Observed Evidence

### Risk Indicators
| Indicator | Value | Source | Fetched At |
|---|---|---|---|
| days_since_release | `1937` | [https://pypi.org/pypi/htmldocx/json](https://pypi.org/pypi/htmldocx/json) | 2026-12-14T16:39:25.349688+00:00 |
| yanked | `False` | [https://pypi.org/pypi/htmldocx/json](https://pypi.org/pypi/htmldocx/json) | 2026-12-14T16:39:25.349688+00:00 |

### Code Usage (4 locations across 403 files)
| File:Line | Kind | Symbol | Covered By Tests |
|---|---|---|---|
| `backend/utils.py:130` | import | `htmldocx.HtmlToDocx` | NO |
| `backend/utils.py:136` | call | `HtmlToDocx` | NO |
| `multi_agents/agents/utils/file_formats.py:85` | import | `htmldocx.HtmlToDocx` | NO |
| `multi_agents/agents/utils/file_formats.py:92` | call | `HtmlToDocx` | NO |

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
- [AI] Candidate rejected by validation gate: package does not exist on PyPI
- [OBSERVED] Static analysis mode only: test execution not run.
- [OBSERVED] Public repositories and Python projects only.
- [OBSERVED] Small models can propose weak replacements; validation gate determines acceptance.

## 3. Evidence Hashes
| Evidence File | SHA-256 | Command | Captured At |
|---|---|---|---|
| `assets/runs/Pradnyadange__AIgit__162844e8/evidence/htmldocx_raw_model_response.json` | `bf0218ff858bc1d868342cd51ed5d02f0674b4a2036067d1182120b78418937e` | `ollama run gemma2:2b` | 2026-12-14T16:40:34.465977+00:00 |
