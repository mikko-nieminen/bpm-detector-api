import wave
from pathlib import Path

import numpy as np
import pytest

from app.detector import AudioDetectionError, detect_tempo


def _write_wav(path: Path, samples: np.ndarray, sample_rate: int) -> None:
    pcm = np.clip(samples * 32767, -32768, 32767).astype("<i2")
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(sample_rate)
        handle.writeframes(pcm.tobytes())


def _click_track(bpm: float, sample_rate: int = 22050, seconds: float = 12.0) -> np.ndarray:
    total = int(seconds * sample_rate)
    samples = np.zeros(total, dtype=np.float32)
    click_len = int(0.02 * sample_rate)
    times = np.arange(click_len)
    click = (
        0.9
        * np.sin(2 * np.pi * 1000 * times / sample_rate)
        * np.hanning(click_len)
    ).astype(np.float32)
    position = 0.1 * sample_rate
    step = sample_rate * 60.0 / bpm
    while position + click_len < total:
        start = int(position)
        samples[start : start + click_len] += click
        position += step
    return samples


@pytest.mark.parametrize("bpm", [90.0, 128.0, 174.0])
def test_detect_tempo_matches_a_steady_click_track(tmp_path: Path, bpm: float):
    sample_rate = 44100
    path = tmp_path / "clicks.wav"
    _write_wav(path, _click_track(bpm, sample_rate=sample_rate), sample_rate)

    detection = detect_tempo(path)

    assert detection.sample_rate == sample_rate
    assert detection.duration_seconds == pytest.approx(12.0, abs=0.05)
    assert detection.tempo_bpm == pytest.approx(bpm, abs=2.0)


# def test_detect_tempo_rejects_silence(tmp_path: Path):
#     path = tmp_path / "silence.wav"
#     _write_wav(path, np.zeros(22050, dtype=np.float32), 22050)
#
#     with pytest.raises(AudioDetectionError):
#         detect_tempo(path)
