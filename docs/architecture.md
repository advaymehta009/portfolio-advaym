# portfolio-advaym — Architecture

## High-level

A two-faced web application:

- **Public side**: portfolio, projects, blog. Read-only for visitors.
- **Private side ("the vault")**: notes, WIP docs, files. Authenticated. End-to-end encrypted (zero-knowledge).

## Stack

| Layer | Tech |
|---|---|
| Backend | Django 6 + Django REST Framework |
| Frontend | Vue 3 + Vite + TypeScript + Tailwind |
| DB (dev) | SQLite |
| DB (prod) | Postgres (planned) |
| Python deps | uv |
| Runtime mgmt | mise |
| Auth | Django sessions + django-otp (TOTP 2FA) |
| Vault crypto | libsodium (Argon2id KDF + XChaCha20-Poly1305) |

## Repo layout

- backend/ — Django project (config/, portfolio/, accounts/ later, vault/ later)
- frontend/ — Vue 3 SPA (Phase B)
- docs/ — architecture, decisions, vault crypto design
- mise.toml, README.md, .gitignore at root

## Public API surface

All endpoints under /api/. JSON only. Unauthenticated reads, no writes from the frontend.

- GET /api/projects/ — list projects
- GET /api/projects/<slug>/ — project detail
- GET /api/skills/ — list skills (grouped by category)
- GET /api/posts/ — list blog posts
- GET /api/posts/<slug>/ — blog post detail

## Private API surface (Phase E onward)

All endpoints under /api/vault/. Require session + 2FA. Content is opaque ciphertext to the server.

- POST /api/auth/login/ — login (returns session cookie + encrypted master-key blob)
- POST /api/auth/logout/
- POST /api/auth/2fa/verify/
- GET /api/vault/documents/ — list ciphertext blobs
- POST /api/vault/documents/
- GET /api/vault/documents/<id>/
- PATCH /api/vault/documents/<id>/
- DELETE /api/vault/documents/<id>/

## Phases

- **A** — Public Django backend (models, admin, REST API). DONE.
- **B** — Vue 3 frontend, public pages.
- **C** — Custom user model, login flow, TOTP 2FA.
- **D** — Crypto plumbing (key derivation, master-key wrapping, login crypto).
- **E** — VaultDocument model + encrypted DRF endpoints.
- **F** — Tiptap rich editor with encryption hooks.
- **G** — Encrypted file uploads.
- **H** — Production hardening + deployment.

See docs/vault-crypto.md for the full vault crypto design (added before Phase D).
