# bpm-detector-api

[![Build](https://github.com/mikko-nieminen/bpm-detector-api/actions/workflows/build.yaml/badge.svg)](https://github.com/mikko-nieminen/bpm-detector-api/actions/workflows/build.yaml)
[![Test](https://github.com/mikko-nieminen/bpm-detector-api/actions/workflows/test.yaml/badge.svg)](https://github.com/mikko-nieminen/bpm-detector-api/actions/workflows/test.yaml)
[![codecov](https://codecov.io/github/mikko-nieminen/bpm-detector-api/graph/badge.svg?token=BTKXUUD6R6)](https://codecov.io/gh/mikko-nieminen/bpm-detector-api)

REST API that estimates the tempo of an uploaded audio file in beats per minute (BPM). Detection uses [librosa](https://librosa.org/) Python library. The service is a [FastAPI](https://fastapi.tiangolo.com/) app, packaged with [uv](https://docs.astral.sh/uv/) and shipped as a Docker image.

## Requirements

- Python 3.15.2
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Run locally

```bash
uv sync
uv run uvicorn app.main:app --reload
```

The API listens on `http://127.0.0.1:8000`. Interactive docs are at `/docs`.

Optional settings come from the environment or a `.env` file:

| Variable | Default |
| --- | --- |
| `APP_NAME` | `bpm-detector-api` |
| `APP_DESCRIPTION` | `BPM Detector API - detects the tempo of an audio file` |
| `APP_VERSION` | `0.2.1` |

## API

### `GET /health`

```bash
curl http://127.0.0.1:8000/health
```

```json
{
  "status": "ok",
  "app_name": "bpm-detector-api",
  "version": "0.2.1"
}
```

### `POST /v1/detect`

Upload one audio file as multipart form field `file`. Allowed extensions: `.aac`, `.aif`, `.aiff`, `.flac`, `.m4a`, `.mp3`, `.ogg`, `.wav`.

```bash
curl -F "file=@track.wav" http://127.0.0.1:8000/v1/detect
```

```json
{
  "filename": "track.wav",
  "sample_rate": 44100,
  "duration_seconds": 184,
  "tempo_bpm": 128.0
}
```

`duration_seconds` is the file length rounded to the nearest second. `tempo_bpm` is rounded to two decimal places.

| Status | When |
| --- | --- |
| `400` | Missing filename, unsupported extension, or the file could not be decoded |
| `500` | Tempo estimation failed for another reason |

CORS allows every origin.

## Docker

```bash
docker build -t bpm-detector-api .
docker run --rm -p 8000:8000 bpm-detector-api
```

The image runs `uvicorn` as a non-root user and listens on port `8000`.

## Tests

```bash
uv run pytest --cov=app --cov-report=term-missing
```

The Build workflow builds the package and the Docker image. The Test workflow runs the tests and uploads coverage to Codecov.

## License

[MIT](LICENSE)
