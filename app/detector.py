from dataclasses import dataclass
from pathlib import Path

import librosa
import numpy as np

HOP_LENGTH = 512
FRAME_LENGTH = 2048
BLOCK_LENGTH = 256 # Frames per block — increase for speed, decrease for lower peak memory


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

    stream = librosa.stream(
        path,
        block_length=BLOCK_LENGTH,
        frame_length=FRAME_LENGTH,
        hop_length=HOP_LENGTH,
        mono=True,
        fill_value=0,
    )

    onset_envelopes = []
    for block in stream:
        if len(block) == 0:
            continue

        onset_env = librosa.onset.onset_strength(
            y=block,
            sr=sample_rate,
            hop_length=HOP_LENGTH,
            n_fft=FRAME_LENGTH,
            center=False,
        )
        if onset_env.size > 0:
            onset_envelopes.append(onset_env)

    if not onset_envelopes:
        raise AudioDetectionError("Could not extract onset information from audio")

    onset_env_full = np.concatenate(onset_envelopes)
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