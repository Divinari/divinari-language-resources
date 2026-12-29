# Phase 5 Native Speaker WAV Recording Guide (`48 kHz / 24-bit`)

This guide defines the technical recording specification and QC checklist for open `CC BY 4.0` native-speaker audio submissions supporting Divinari's preservation mission.

> **Intake Gate:** Audio binary files (`.wav`, `.mp3`, etc.) are **blocked from git commits** in `divinari-language-resources` by CI to keep the repository lightweight. Once Phase 5 object-storage intake opens, submit recordings through the approved upload workflow alongside a signed [`VOICE_RELEASE_TEMPLATE.md`](../attribution/VOICE_RELEASE_TEMPLATE.md).

## Required Audio Format

| Parameter | Specification |
| --- | --- |
| Container / Codec | Uncompressed PCM WAV (`.wav`) |
| Sample Rate | `48,000 Hz` (`48 kHz`) |
| Bit Depth | `24-bit` signed linear PCM (`sampwidth = 3`) |
| Channels | `1` (Mono) |
| Target Loudness | `-16 LUFS` integrated (`±1.5 LU`) |
| True Peak Ceiling | `-1.0 dBTP` (zero hard clipping) |
| Noise Floor | `<= -55 dBFS` (quiet room, no music or heavy fan noise) |
| Leading / Trailing Silence | `150–300 ms` clean room tone |
| Duration Bounds | `0.25 s` to `15.0 s` per word/phrase clip |

## Naming Convention

```text
<lang_code>_<concept_id>_<speaker_id>_<take>.wav
```

Examples:
- `tl_GRATITUDE_THANK_YOU_spk001_t01.wav`
- `ceb_GREETING_HELLO_spk004_t02.wav`
- `chk_OCEAN_WATER_spk002_t01.wav`

## Automated Local Pre-Flight Validation

Validate local WAV recordings before upload using `validation/validate_wav.py`:

```bash
python3 validation/validate_wav.py path/to/recording.wav
python3 validation/validate_wav.py --json path/to/recording_folder/
```

The checker verifies sample rate (`48000 Hz`), bit depth (`24-bit`), channel count (`mono`), duration bounds, and peak clipping safety.
