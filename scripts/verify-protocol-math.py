#!/usr/bin/env python3
"""Verify documented ggwave FSK grid arithmetic (betterment pass 18)."""

DF = 46.875
N_FREQ = 96
BAND = N_FREQ * DF
assert BAND == 4500.0, BAND

F0_AUDIBLE = 1875.0
F0_ULTRA = 15000.0
assert abs((F0_AUDIBLE + BAND) - 6375.0) < 1e-9
assert abs((F0_ULTRA + BAND) - 19500.0) < 1e-9

assert 48000 / 2 > 19500
assert 44100 / 2 > 19500

print("ok: FSK grid arithmetic matches docs/PROTOCOL.md")
print("  dF=%s Hz, N=%s, band=%s Hz" % (DF, N_FREQ, BAND))
print("  audible ~%s-%s Hz" % (F0_AUDIBLE, F0_AUDIBLE + BAND))
print("  ultra   ~%s-%s Hz" % (F0_ULTRA, F0_ULTRA + BAND))
