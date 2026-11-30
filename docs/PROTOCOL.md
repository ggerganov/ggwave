# Protocol summary (verified arithmetic)

This note restates the modulation scheme documented in the README with explicit arithmetic checks. It does not change wire behavior.

## FSK grid

- Chunk size: **4 bits** per tone (16-ary FSK within each chunk lane).
- Concurrent tones: **6** (three bytes per symbol group).
- Frequency spacing: `dF = 46.875 Hz`.
- Grid size: **96** frequencies (`6 chunks x 16 values`).

Occupied bandwidth of the tone set:

```
96 * 46.875 Hz = 4500 Hz
```

### Bases

| Family | `F0` | Approximate occupied band |
|--------|------|---------------------------|
| Non-ultrasonic (`AUDIBLE_*`) | `1875.000 Hz` | ~1875-6375 Hz |
| Ultrasonic (`ULTRASOUND_*`) | `15000.000 Hz` | ~15000-19500 Hz |

Ultrasound upper edge: `15000 + 4500 = 19500 Hz`.

## Sample-rate implication

Nyquist requires `sampleRate > 2 * f_max`. For ultrasonic protocols with energy near **19.5 kHz**, use **>= 48 kHz** capture/playback. The library default `kDefaultSampleRate` is **48000 Hz**, which is appropriate. A 44.1 kHz device leaves little margin after anti-alias filtering near 19.5-22 kHz.

See also [SAMPLE-RATE.md](SAMPLE-RATE.md).

## ECC

Payloads are Reed-Solomon encoded before tone mapping (`src/reed-solomon`). ECC byte count depends on payload length.
