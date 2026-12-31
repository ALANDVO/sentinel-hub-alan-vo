# Changelog

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.1 — work-in-progress checkpoint

### Fixed
- `apply_visibility()` in `backend/app/services/skill_service.py` now correctly handles visibility overrides for plugin skills with namespaces. Added fallback lookup by bare skill name when `_skill_key()` namespace:name key doesn't match, ensuring overrides created with bare skill names are applied correctly.

All 22 backend tests pass, all 9 frontend tests pass.

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.1 — work-in-progress checkpoint

### Fixed
- Refactored `apply_visibility()` in `backend/app/services/skill_service.py` to explicitly handle all four `SkillVisibility` states (ON, NAME_ONLY, USER_INVOCABLE_ONLY, OFF) with clear if/elif/else logic
- Added `test_skill_overrides_user_invocable_only` test in `backend/tests/test_skills.py` to verify `USER_INVOCABLE_ONLY` visibility state behavior

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

### Fixed
- Enhanced `apply_visibility()` in `backend/app/services/skill_service.py` to explicitly handle all four `SkillVisibility` states (ON, NAME_ONLY, USER_INVOCABLE_ONLY, OFF) with clear documentation and behavior
- All 19 backend tests pass, including plugin skill namespace override tests

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

### Added
- Audit logging for skill override operations (create, update, delete) with user context, IP address, and user agent

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Fixed
- Skill visibility overrides for plugin skills with namespaces: added `_skill_key()` helper to generate consistent keys (namespace:name format), updated `resolve_precedence()` and `apply_visibility()` to use consistent key format

### Tests
- Added `test_plugin_namespace_override` to verify plugin skill visibility override behavior
- All 19 backend tests pass (health, learning, mcp, skills)
- All 9 frontend tests pass (SkillsPage, MCPPage, LearningPage)
## [1.0.1] - 2026-10-30

### Fixed
- Backend test imports: changed `backend.app` to relative imports within app package
- Added database initialization fixture for test database table creation
- Frontend TypeScript build error in SkillsPage.test.tsx (missing SkillOverride type import)

### Tests
- All 18 backend tests pass (health, learning, mcp, skills)
- All 9 frontend tests pass (SkillsPage, MCPPage, LearningPage)
- Frontend production build succeeds

## 1.0.0 — work-in-progress checkpoint
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-10-22

### Added
- FastAPI backend with async SQLAlchemy and SQLite persistence
- React + TypeScript + Vite frontend with typed API client
- OIDC authentication via Keycloak (authorization-code + PKCE)
- Skill management API with CRUD, pagination, filtering
- Skill precedence resolution engine: Enterprise > Personal > Project > Plugin
- Skill override visibility control (on, name-only, user-invocable-only, off)
- Learning paths with lessons, quizzes, and progress tracking
- MCP server catalog with search, filter, and categories
- Docker Compose with backend, frontend, and Keycloak
- Comprehensive test suites (backend: pytest, frontend: vitest)
- Health checks and readiness probes
- JWKS endpoint for token verification
- Audit logging for auth events

### Security
- HttpOnly SameSite=Lax cookies for sessions
- JWT RS256 tokens with short expiry
- Role-based access control on all data endpoints
- PKCE for OIDC flow
- State and nonce validation
- No hardcoded secrets

### Documentation
- README with architecture diagram, API reference, quick start
- .env.example with all configuration options
- CHANGELOG.md
- LICENSE (MIT)

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
