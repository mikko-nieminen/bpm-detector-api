# bpm-detector-api

[![CI](https://github.com/mikko-nieminen/bpm-detector-api/actions/workflows/build.yaml/badge.svg)](https://github.com/mikko-nieminen/bpm-detector-api/actions/workflows/build.yaml?query=branch%3Amain)
[![Tests](https://github.com/mikko-nieminen/bpm-detector-api/actions/workflows/test.yaml/badge.svg)](https://github.com/mikko-nieminen/bpm-detector-api/actions/workflows/test.yaml?query=branch%3Amain)
[![codecov](https://codecov.io/github/mikko-nieminen/bpm-detector-api/graph/badge.svg?token=BTKXUUD6R6)](https://codecov.io/gh/mikko-nieminen/bpm-detector-api)

REST API for estimating the tempo of an uploaded audio file in beats per minute (BPM). Detection uses [librosa](https://librosa.org/) Python library, the service is a [FastAPI](https://fastapi.tiangolo.com/) app, packaged with [uv](https://docs.astral.sh/uv/) and shipped as a Docker image.

## Requirements

- Python 3.15
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Run locally

```bash
uv sync
uv run uvicorn app.main:app --reload
```

The API listens on `http://127.0.0.1:8000`. Interactive Swagger UI docs are at `/docs`.

## API

### `GET /health`

```bash
curl http://127.0.0.1:8000/health
```

```json
{
  "status": "ok",
  "app_name": "bpm-detector-api",
  "version": "0.4.3"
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

## GitHub CI/CD

The [Build](./.github/workflows/build.yaml) workflow builds the package and the Docker image. The [Test](./.github/workflows/test.yaml) workflow runs the tests and uploads coverage report to Codecov.

[Renovate bot](https://docs.renovatebot.com/) keeps dependencies up to date (configuration is in [renovate.json](renovate.json)). Minor and patch updates are merged automatically once the Build and Test workflows pass. Major updates stay open for review.

## License

[MIT](LICENSE)
