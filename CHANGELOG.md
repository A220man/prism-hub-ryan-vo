# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## [Unreleased] - 2026-11-25

### Added
- Mod profile creation API (`MOD PROFILES`)
  - Create, list, get, update, and delete mod profiles
  - Support for game version, loader type, and optional metadata
  - SQLite persistence with SQLAlchemy async
- Mod profile test suite

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## [Unreleased] - 2026-11-09

### Fixed
- User-specified `java_version` path now takes priority over auto-detected Java in launch info
- When an instance has a custom `java_version` path configured, it is used as the Java executable instead of auto-detection
- Added tests verifying user-specified Java path priority for both `/launch` and `/launch-info` endpoints
## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-10-22

### Added
- Initial project skeleton with FastAPI backend and React frontend
- Instance management API (create, list, get, update, delete, launch)
- SQLite persistence with SQLAlchemy async
- React + TypeScript + Vite frontend with instance dashboard
- Docker Compose with backend, frontend, and Keycloak
- Basic CI workflow (backend tests, frontend build/test, Docker builds)
- Health check endpoints
- Portfolio.json with project metadata

## [Unreleased] - 2026-11-03

### Added
- Java detection service for automatic Java installation discovery
- Launch info endpoint (`GET /api/v1/instances/{id}/launch-info`) returning detected Java and launch command
- React + TypeScript + Vite frontend with instance dashboard
- Minecraft version to Java version mapping (1.12 to Java 8, 1.16 to Java 11, 1.17 to Java 16, 1.18+ to Java 17)
- Copy-to-clipboard for launch command in UI

## [Unreleased] - 2026-11-06

### Changed
- Launch endpoint (`POST /api/v1/instances/{id}/launch`) now returns `LaunchResponse` with full launch info including Java detection and command
- Frontend "Launch" button now automatically shows launch info modal with detected Java and copyable command
- Added `LaunchResponse` model to backend and frontend types

## [Unreleased] - 2026-11-25

### Added
- Mod profile creation API (`MOD PROFILES`)
  - Create, list, get, update, and delete mod profiles
  - Support for game version, loader type, and optional metadata
  - SQLite persistence with SQLAlchemy async
- Mod profile test suite
