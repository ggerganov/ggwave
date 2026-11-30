# Building on Windows

Upstream CI covers Windows via **MSYS2 MinGW** (see `.github/workflows/build.yml` job `windows-msys2`).

## Recommended (MSYS2)

```bash
# in MINGW64 shell
pacman -S mingw-w64-x86_64-cmake mingw-w64-x86_64-gcc mingw-w64-x86_64-SDL2 make
cmake . -DCMAKE_BUILD_TYPE=Release -G "Unix Makefiles" -DGGWAVE_BUILD_EXAMPLES=OFF
make
ctest --output-on-failure
```

## Library + tests only (no SDL)

```bat
cmake -S . -B build -DGGWAVE_BUILD_EXAMPLES=OFF -DGGWAVE_SUPPORT_SDL2=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
cd build
ctest -C Release --output-on-failure
```

## Ultrasound testing tip

Use **48 kHz** device rates when exercising `ULTRASOUND_*` protocols. See [SAMPLE-RATE.md](SAMPLE-RATE.md).
