# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.4.4] - 2026-12-31

### Changed

- Librosa update to 1.1.0.
- Improve tempo detection.

## [0.4.3] - 2026-12-14

### Added

- Increase test coverage by adding unit tests for tempo detection algorithm.

## [0.4.2] - 2026-12-09

### Changed

- Update dependency `fastapi` to v0.166.0.

## [0.4.1] - 2026-12-08

### Fixed

- Sync the version returned by `/health` and OpenAPI with the package version.

### Changed

- Reword the OpenAPI description to say the API estimates tempo in beats per minute.

## [0.4.0] - 2026-12-03

### Added

- Automerge minor and patch Renovate updates once CI and Test workflows pass.

### Changed

- Scope the CI and test badges to the main branch.
- Update `FastAPI` to `0.165.1`, `pydantic-settings` to `2.16.4`, and the `setup-uv` action to `10.4.2`.

## [0.3.0] - 2026-11-29

### Added

- Push container image to GHCR.
- CI/GH workflow improvements.

## [0.2.1] - 2026-11-25

### Added

- Create unit tests for `/health` endpoint.
- Necessary library dependencies for unit testing using `pytest`, `pytest-cov` and `httpx`.
- Update workflow with `test` job which executes testing and generates coverage report to `Codecov` tool.

## [0.2.0] - 2026-11-24

### Added

- Add CORS headers; allow all origins (*).
- Expose API version number to health check endpoint `/health`.

## [0.1.0] - 2026-11-24

### Added

- Tempo/BPM detection logic and configure related audio dependencies.
- Expose POST `/v1/detect` with extension checks and temp-file cleanup, and add a `TempoResponse` schema.
