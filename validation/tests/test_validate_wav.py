# SPDX-License-Identifier: Apache-2.0
"""Unit tests for Phase 5 48 kHz / 24-bit mono WAV validator."""

from __future__ import annotations

import pathlib
import sys
import wave

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "validation"))

import validate_wav  # noqa: E402


def _write_pcm_wav(
    path: pathlib.Path,
    *,
    framerate: int = 48_000,
    sampwidth: int = 3,
    channels: int = 1,
    duration_s: float = 1.0,
    sample_value: int = 100_000,
) -> None:
    nframes = int(framerate * duration_s)
    if sampwidth == 3:
        frame = (sample_value & 0xFFFFFF).to_bytes(3, "little") * channels
    elif sampwidth == 2:
        frame = (sample_value & 0xFFFF).to_bytes(2, "little") * channels
    else:
        raise ValueError(f"Unsupported width: {sampwidth}")
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(sampwidth)
        wf.setframerate(framerate)
        wf.writeframes(frame * nframes)


def test_valid_48k_24bit_mono_wav(tmp_path: pathlib.Path) -> None:
    p = tmp_path / "tl_GRATITUDE_spk001_t01.wav"
    _write_pcm_wav(p, sample_value=200_000)
    res = validate_wav.validate_wav_file(p)
    assert res["valid"] is True, res["errors"]
    assert res["sample_rate_hz"] == 48_000
    assert res["bit_depth"] == 24
    assert res["channels"] == 1


def test_rejects_wrong_rate_depth_channels_and_clipping(tmp_path: pathlib.Path) -> None:
    bad_rate = tmp_path / "bad_rate.wav"
    _write_pcm_wav(bad_rate, framerate=44_100)
    assert not validate_wav.validate_wav_file(bad_rate)["valid"]

    bad_depth = tmp_path / "bad_depth.wav"
    _write_pcm_wav(bad_depth, sampwidth=2, sample_value=1000)
    assert not validate_wav.validate_wav_file(bad_depth)["valid"]

    stereo = tmp_path / "stereo.wav"
    _write_pcm_wav(stereo, channels=2)
    assert not validate_wav.validate_wav_file(stereo)["valid"]

    clipped = tmp_path / "clipped.wav"
    _write_pcm_wav(clipped, sample_value=0x7FFFFF)
    res = validate_wav.validate_wav_file(clipped)
    assert not res["valid"]
    assert any("clipping" in e for e in res["errors"])
