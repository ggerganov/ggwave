import sys
import ggwave

# optionally disable logging
#ggwave.disableLog()

def expect(cond, msg):
    if not cond:
        sys.stderr.write("test-ggwave.py failed: %s\n" % msg)
        sys.exit(1)

# create ggwave instance with default parameters
instance = ggwave.init()
expect(instance >= 0, "ggwave.init() returned invalid instance")

payload = 'hello python'

# generate audio waveform for string "hello python"
waveform = ggwave.encode(payload, protocolId = 1, volume = 20, instance = instance)
expect(waveform is not None and len(waveform) > 0, "encode returned empty waveform")

# decode the audio waveform back to text
res = ggwave.decode(instance, waveform)
expect(res == payload.encode(), "audible roundtrip mismatch")

# Betterment pass 13: ultrasound protocol roundtrip (protocolId 4 == ULTRASOUND_NORMAL
# when full protocol set is compiled; skip soft-fail if binding rejects id).
try:
    ultra = 'hi-ultra'
    ultra_wave = ggwave.encode(ultra, protocolId = 4, volume = 20, instance = instance)
    if ultra_wave is not None and len(ultra_wave) > 0:
        ultra_res = ggwave.decode(instance, ultra_wave)
        expect(ultra_res == ultra.encode(), "ultrasound roundtrip mismatch")
except Exception as exc:
    sys.stderr.write("ultrasound encode skipped/failed (non-fatal for FEW_PROTOCOLS builds): %s\n" % exc)

# disable the Rx protocol - the decoding should fail
ggwave.rxToggleProtocol(protocolId = 1, state = 0)
instanceTmp = ggwave.init()

res = ggwave.decode(instanceTmp, waveform)
expect(res is None, "decode should fail when protocol disabled")

ggwave.free(instanceTmp)

# re-enable the Rx protocol - the decoding should succeed
ggwave.rxToggleProtocol(protocolId = 1, state = 1)
instanceTmp = ggwave.init()

res = ggwave.decode(instance, waveform)
expect(res == payload.encode(), "audible roundtrip mismatch after re-enable")

ggwave.free(instanceTmp)

ggwave.free(instance)
print("test-ggwave.py ok")
