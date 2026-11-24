# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-11-24

### Added

- Add CORS headers; allow all origins (*).
- Expose API version number to health check endpoint `/health`.

## [0.1.0] - 2026-11-24

### Added

- Tempo/BPM detection logic and configure related audio dependencies.
- Expose POST `/v1/detect` with extension checks and temp-file cleanup, and add a `TempoResponse` schema.
