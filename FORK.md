# This is a fork

**Upstream:** [ggerganov/ggwave](https://github.com/ggerganov/ggwave) — Tiny data-over-sound library (MIT).
**Fork:** [ceedot-rock/ggwave](https://github.com/ceedot-rock/ggwave)
**Branch:** `betterment/x20`

## Why this fork exists

A documented **20-pass betterment loop** (2026-11-30) to harden community hygiene, documentation accuracy, CI action versions, and a few code/doc defects — without changing the core FSK/Reed-Solomon algorithm.

This fork is **not** a hostile takeover and is **not** a drop-in replacement claim over upstream. Prefer upstream for day-to-day use unless you specifically want these betterments. Improvements that remain valuable upstream may be offered as PRs with attribution.

## Policy

- Keep MIT license and copyright of original authors.
- Prefer additive docs and tests over behavior changes.
- Do not silently break protocol wire compatibility.
- See [BETTERMENT.md](BETTERMENT.md) for the pass list.
