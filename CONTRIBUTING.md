# Contributing

Thanks for contributing to ggwave.

## Guidelines

1. Prefer focused pull requests (one concern per PR when practical).
2. Run the C/C++ tests after building. For a faster loop:

```bash
cmake . -DGGWAVE_BUILD_EXAMPLES=OFF -DGGWAVE_SUPPORT_SDL2=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build . -j
ctest --output-on-failure
python3 scripts/verify-protocol-math.py
```

3. Do not reformat unrelated code; this repo uses `.clang-format` (Google-based, 4-space indent).
4. Prefer in-memory encode→decode tests over hardware-dependent audio I/O.

## Coding notes

- Public C API lives in `include/ggwave/ggwave.h`.
- Protocol tables are in the C++ `GGWave::Protocols` defaults in that header.
- Extra documentation lives under `docs/` (protocol math, sample-rate guidance, related work, Windows build).
