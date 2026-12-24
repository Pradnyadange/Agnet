# Dependency Exit Capsule: `docopt`

- **Capsule ID**: `capsule-aigit-docopt-20261214_145836`
- **Generated At**: `2026-12-14T14:58:36.122605+00:00`
- **Status**: **NOT_RUN**
- **Target Repository**: `AIgit` (162844e)
- **Maintenance Problem**: Dependency 'docopt' analyzed during static risk triage. Action: replace. no release in 4564 days (threshold 730)

## 1. Observed Evidence

### Risk Indicators
| Indicator | Value | Source | Fetched At |
|---|---|---|---|
| days_since_release | `4564` | [https://pypi.org/pypi/docopt/json](https://pypi.org/pypi/docopt/json) | 2026-12-14T14:57:20.086502+00:00 |
| yanked | `False` | [https://pypi.org/pypi/docopt/json](https://pypi.org/pypi/docopt/json) | 2026-12-14T14:57:20.086502+00:00 |

### Code Usage (0 locations across 403 files)
| File:Line | Kind | Symbol | Covered By Tests |
|---|---|---|---|

### Test Results Diff
- **Baseline**: 0 passed, 0 failed
- **Candidate**: 0 passed, 0 failed
- **New Failures**: 0
- **pip check**: Tests not run in static analyze mode.

## 2. AI-Generated Proposal
- **Proposed Replacement**: `click` (pypi)
- **Provenance**: Provider `ollama` | Model `gemma2:2b` | License `Gemma Terms of Use `
- **API Coverage Gate**: 100%

### Migration Steps
1. Replace `docopt` calls with `click`'s command-line parser.
1. Update documentation to reflect the use of `click`.

### Suggested Tests
- Run unit tests after the migration to ensure `click` behavior matches `docopt`.

### Compatibility Gaps & Open Concerns
- [AI] No major incompatibility concerns expected, but testing `click`'s usage in the application context is crucial.
- [OBSERVED] Static analysis mode only: test execution not run.
- [OBSERVED] Public repositories and Python projects only.
- [OBSERVED] Small models can propose weak replacements; validation gate determines acceptance.

## 3. Evidence Hashes
| Evidence File | SHA-256 | Command | Captured At |
|---|---|---|---|
| `assets/runs/Pradnyadange__AIgit__162844e8/evidence/docopt_raw_model_response.json` | `9635b547667c667d589439700859889432ca6c59aa26f6a787ec661aaaa432ed` | `ollama run gemma2:2b` | 2026-12-14T14:58:36.122605+00:00 |
