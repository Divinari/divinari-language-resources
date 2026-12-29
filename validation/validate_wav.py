# SPDX-License-Identifier: Apache-2.0
"""Pre-flight WAV validator for Phase 5 native speaker recordings (48 kHz / 24-bit mono PCM)."""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys
import wave
from typing import Any

REQUIRED_SAMPLE_RATE = 48_000
REQUIRED_SAMPLE_WIDTH_BYTES = 3  # 24-bit PCM
REQUIRED_CHANNELS = 1
MIN_DURATION_SECONDS = 0.25
MAX_DURATION_SECONDS = 15.0
MAX_PEAK_LINEAR = 10 ** (-0.5 / 20.0)  # -0.5 dBFS clipping guard


def _read_24bit_peak_normalized(raw: bytes) -> float:
    """Return normalized absolute peak amplitude [0.0, 1.0] for little-endian 24-bit signed PCM."""
    peak = 0
    full_scale = float(1 << 23)
    for i in range(0, len(raw) - 2, 3):
        val = raw[i] | (raw[i + 1] << 8) | (raw[i + 2] << 16)
        if val & 0x800000:
            val -= 0x1000000
        mag = abs(val)
        if mag > peak:
            peak = mag
    return peak / full_scale


def validate_wav_file(wav_path: pathlib.Path) -> dict[str, Any]:
    """Validate a single WAV recording against Divinari Phase 5 studio requirements."""
    errors: list[str] = []
    if not wav_path.exists():
        return {"path": str(wav_path), "valid": False, "errors": ["file not found"]}

    try:
        with wave.open(str(wav_path), "rb") as wf:
            channels = wf.getnchannels()
            sampwidth = wf.getsampwidth()
            framerate = wf.getframerate()
            nframes = wf.getnframes()
            duration = nframes / framerate if framerate > 0 else 0.0
            raw = wf.readframes(nframes)
    except (wave.Error, EOFError, OSError) as exc:
        return {"path": str(wav_path), "valid": False, "errors": [f"unreadable WAV: {exc}"]}

    if channels != REQUIRED_CHANNELS:
        errors.append(f"expected {REQUIRED_CHANNELS} channel (mono), got {channels}")
    if sampwidth != REQUIRED_SAMPLE_WIDTH_BYTES:
        errors.append(f"expected 24-bit PCM (3 bytes/sample), got {sampwidth * 8}-bit ({sampwidth} bytes)")
    if framerate != REQUIRED_SAMPLE_RATE:
        errors.append(f"expected {REQUIRED_SAMPLE_RATE} Hz sample rate, got {framerate} Hz")
    if duration < MIN_DURATION_SECONDS or duration > MAX_DURATION_SECONDS:
        errors.append(
            f"duration {duration:.2f}s outside allowed [{MIN_DURATION_SECONDS:.2f}s, {MAX_DURATION_SECONDS:.2f}s]"
        )

    peak_dbfs: float | None = None
    if sampwidth == REQUIRED_SAMPLE_WIDTH_BYTES and raw:
        peak_lin = _read_24bit_peak_normalized(raw)
        if peak_lin > 0.0:
            peak_dbfs = round(20.0 * math.log10(peak_lin), 2)
        else:
            peak_dbfs = -144.0
        if peak_lin >= MAX_PEAK_LINEAR:
            errors.append(f"clipping risk: peak {peak_dbfs:.2f} dBFS exceeds -0.5 dBFS ceiling")

    return {
        "path": str(wav_path),
        "valid": len(errors) == 0,
        "sample_rate_hz": framerate,
        "bit_depth": sampwidth * 8,
        "channels": channels,
        "duration_s": round(duration, 3),
        "peak_dbfs": peak_dbfs,
        "errors": errors,
    }


def _collect_wavs(targets: list[str]) -> list[pathlib.Path]:
    paths: list[pathlib.Path] = []
    for t in targets:
        p = pathlib.Path(t)
        if p.is_dir():
            paths.extend(sorted(p.rglob("*.wav")))
        else:
            paths.append(p)
    return paths


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Phase 5 native speaker WAV recordings (48 kHz / 24-bit mono).")
    parser.add_argument("targets", nargs="+", help="WAV file(s) or directories to inspect")
    parser.add_argument("--json", action="store_true", dest="json_output", help="Emit JSON report")
    args = parser.parse_args(argv)

    wavs = _collect_wavs(args.targets)
    results = [validate_wav_file(p) for p in wavs]
    all_valid = bool(results) and all(r["valid"] for r in results)

    if args.json_output:
        print(json.dumps({"valid": all_valid, "results": results}, indent=2))
    else:
        for r in results:
            if r["valid"]:
                print(f"OK: {r['path']} ({r['sample_rate_hz']} Hz, {r['bit_depth']}-bit, {r['duration_s']}s, peak {r['peak_dbfs']} dBFS)")
            else:
                for err in r["errors"]:
                    print(f"ERROR: {r['path']}: {err}", file=sys.stderr)
    return 0 if all_valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
