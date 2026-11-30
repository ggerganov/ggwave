# Betterment x20 — ggwave fork

**Date:** 2026-11-30
**Branch:** `betterment/x20`

## Pass list

| # | Pass | Kind | Result |
|---|------|------|--------|
| 1 | `FORK.md` disclosure | Community | Added |
| 2 | `SECURITY.md` | Community | Added |
| 3 | `CONTRIBUTING.md` | Community | Added |
| 4 | Fix `sampleRatInp` typo in public header comment | Bugfix | Fixed -> `sampleRateInp` |
| 5 | `docs/PROTOCOL.md` with verified FSK arithmetic | Docs | Added |
| 6 | `docs/RELATED.md` prior-art map | Docs | Added |
| 7 | `.editorconfig` | Hygiene | Added |
| 8 | CI: checkout v1->v4, setup-python v2->v5; also run on `pull_request` | Security/CI | Updated |
| 9 | Explicit ultrasound protocol smoke in C++ tests | Tests | Added |
| 10 | Empty / oversized payload edge checks in C++ tests | Tests | Added (documents: empty encodes 0 bytes; oversized truncates to 140) |
| 11 | Dependabot for GitHub Actions | Security | Added |
| 12 | `docs/WINDOWS-BUILD.md` | Docs | Added |
| 13 | Stronger Python binding tests (ultrasound + assertions) | Tests | Extended |
| 14 | `CHANGELOG-FORK.md` | Docs | Added |
| 15 | CMake `GGWAVE_BUILD_TESTS` help string was copy-pasted "examples" | Bugfix | Fixed |
| 16 | SPDX license identifier on public header | Hygiene | Added |
| 17 | `docs/SAMPLE-RATE.md` Nyquist / 48 kHz guidance | Docs | Added |
| 18 | `scripts/verify-protocol-math.py` | Tooling | Added |
| 19 | `betterment-smoke.yml` — lib+tests, no SDL | CI | Added |
| 20 | README fork banner + links to betterment docs | Docs | Added |

## Non-goals

- No intentional wire-protocol break.
- No force-push to upstream.
