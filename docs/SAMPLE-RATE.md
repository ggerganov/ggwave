# Sample rate guidance

## Library defaults

From `include/ggwave/ggwave.h`:

- `kDefaultSampleRate = 48000`
- `kSampleRateMin = 1000`
- `kSampleRateMax = 96000`

Input/output device rates (`sampleRateInp` / `sampleRateOut`) may differ; ggwave resamples to the operating `sampleRate`.

## Ultrasonic protocols

With `F0 = 15000 Hz` and a 4.5 kHz-wide tone set, energy extends to about **19.5 kHz**.

| Device rate | Verdict for `ULTRASOUND_*` |
|-------------|----------------------------|
| 48 kHz | Recommended (default) |
| 44.1 kHz | Marginal — Nyquist 22.05 kHz leaves little filter margin |
| 32 kHz | Insufficient for 19.5 kHz content |
| 16 kHz | Audible protocols only |

## Audible protocols

`F0 = 1875 Hz` with the same 4.5 kHz width fits comfortably in ordinary voice-band device rates, but higher rates still improve FFT bin resolution for a fixed `samplesPerFrame`.
