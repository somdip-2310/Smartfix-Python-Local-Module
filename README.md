# Test Repo #3 — Local Module Failure Pattern

## Purpose
Tests the `dockerfile-generator.sh` bug where local Python module directories
(`api/`, `core/`, `services/`) are incorrectly detected as missing pip packages
and auto-added to `requirements.txt`.

## Reproduces
Real failure from user **pkgaming733@gmail.com** (Awais-Yaqoob) on 2026-03-26.

## Expected Behavior (BEFORE fix)
Build script scans imports, finds `api`, `core`, `services`, `pydantic_settings`,
adds them to requirements.txt → pip fails on `api` (not a real PyPI package).

## Expected Behavior (AFTER fix)
Build script detects that `api/`, `core/`, `services/` are local directories
and `pydantic_settings` normalizes to `pydantic-settings` (already in requirements.txt).
No packages are auto-added. Build succeeds.

## Failure Categories Tested
1. Local directory imported as module (`api/`, `core/`, `services/`)
2. PEP 503 name normalization (`pydantic_settings` → `pydantic-settings`)
