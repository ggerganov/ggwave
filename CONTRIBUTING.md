# Contributing

## Upstream first

Bug fixes and features that belong in the shared library should be proposed to [ggerganov/ggwave](https://github.com/ggerganov/ggwave). This fork exists for a time-boxed betterment campaign and selective backports.

## Working on this fork

1. Branch from `betterment/x20` (or `master` after merge).
2. Keep changes focused; document intent in the PR body with a betterment pass id when applicable.
3. Run the C/C++ tests (`ctest`) after building with `-DGGWAVE_BUILD_EXAMPLES=OFF` for a faster loop.
4. Do not reformat unrelated code; this repo uses `.clang-format` (Google-based, 4-space indent).

## Coding notes

- Public C API lives in `include/ggwave/ggwave.h`.
- Protocol tables are in the C++ `GGWave::Protocols` defaults in that header.
- Prefer tests that encode->decode in memory over hardware-dependent audio I/O.
