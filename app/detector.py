from dataclasses import dataclass
from pathlib import Path

import librosa
import numpy as np

HOP_LENGTH = 512
FRAME_LENGTH = 2048


class AudioDetectionError(Exception):
    """The file could be opened, but tempo could not be estimated."""


@dataclass(frozen=True)
class TempoDetection:
    sample_rate: int
    duration_seconds: float
    tempo_bpm: float


def detect_tempo(path: Path) -> TempoDetection:
    """Estimate tempo in beats per minute for an audio file on disk."""
    sample_rate = int(librosa.get_samplerate(path))
    duration = float(librosa.get_duration(path=path))
    if duration == 0:
        raise AudioDetectionError("Audio file is empty or could not be decoded")

    samples, loaded_sample_rate = librosa.load(
        path,
        sr=None,
        mono=True,
    )
    if loaded_sample_rate != sample_rate:
        raise AudioDetectionError("Could not determine a consistent audio sample rate")

    onset_env_full = librosa.onset.onset_strength(
        y=samples,
        sr=sample_rate,
        hop_length=HOP_LENGTH,
        n_fft=FRAME_LENGTH,
        center=False,
    )
    if onset_env_full.size == 0:
        raise AudioDetectionError("Could not extract onset information from audio")

    tempo = librosa.feature.tempo(
        onset_envelope=onset_env_full,
        sr=sample_rate,
        hop_length=HOP_LENGTH,
    )

    return TempoDetection(
        sample_rate=sample_rate,
        duration_seconds=duration,
        tempo_bpm=float(np.round(tempo[0], 2)),
    )