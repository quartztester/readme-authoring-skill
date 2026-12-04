<!-- Upstream: https://github.com/willuhmjs/relaypoint — MIT licensed.
     Upstream assets used: static/favicon.svg (logo), static/screenshots/dashboard.png
     (hero; the only screenshot upstream has — privacy-scanned: shows a seeded demo
     user "Alex Rivera <alex@example.com>", placeholder fixture data, no real PII).
     static/og-image.png excluded: social-embed preview, would duplicate the hero.
     No other presentation assets exist upstream; no invented paths.
     Every relative path and URL verified HTTP 200 at write time (2026-12-03).
     External market claim (v1.1 pitch villain): Yodeck per-screen pricing read
     live from https://www.yodeck.com/pricing/ on 2026-12-03 (€8/screen/month,
     Basic, billed annually). v1.1 change: pitch, subtitle, and Quickstart
     opener reworked per readme-authoring v1.1.0 Law 6. -->

<div align="center">

<img src="./static/favicon.svg" alt="RelayPoint logo" width="96"/>

# RelayPoint

**Self-hosted digital signage for the screens you already own — phones, tablets, TVs — with no per-screen license and no cloud in the middle.**

[![CI](https://github.com/willuhmjs/relaypoint/actions/workflows/ci.yml/badge.svg)](https://github.com/willuhmjs/relaypoint/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/github/license/willuhmjs/relaypoint)](./LICENSE)
[![Node.js](https://img.shields.io/badge/node-%E2%89%A522-brightgreen)](https://nodejs.org)

</div>

![RelayPoint dashboard showing display groups with live slide previews](./static/screenshots/dashboard.png)
*The dashboard: display groups, live slide previews, and broadcast controls.*

[Features](#features) · [Quickstart](#quickstart) · [Configuration](#configuration) · [Deployment](#deployment) · [FAQ](#faq) · [Contributing](./CONTRIBUTING.md)

Price commercial digital signage and you meet the meter: the hosted players bill per screen, per month — Yodeck's paid tiers start at €8/screen/month on annual billing ([pricing page](https://www.yodeck.com/pricing/), checked 2026-12-03). Meanwhile the spare phone in your drawer and the Android TV box behind the TV are already displays; they just have nothing to listen to. RelayPoint hands both sides to you: point any browser at a public kiosk URL (`/view/<id>`) on your own server and the screen joins your network. Upload images, video, HTML, or a PowerPoint deck, order the slides into a playlist with per-slide durations and transitions, and hit broadcast — every screen flips on the same shared timeline, held in sync over WebSockets. Buy no hardware, rent no dashboard. You bring the screens; RelayPoint keeps them in sync.

Your server. Your screens. Your slides.

## Features

- **Real-time broadcast** — presentations and settings reach every connected display over WebSockets, with heartbeat-based eviction of stale clients and exponential-backoff reconnect.
- **Rich content pipeline** — upload images, video, and HTML directly, or drop in a PowerPoint file and get slide images (via Gotenberg + Poppler) with the original kept for download.
- **Playlists and transitions** — order slides, set per-slide durations and transition effects, and broadcast a whole group at once.
- **Display groups and teams** — organize screens into groups and run multi-user teams with role-based access.
- **Bring your own auth** — any OAuth/OIDC provider (Google, GitHub, Keycloak, custom SSO) through environment variables; with no IdP configured, a built-in email/password login enables itself so a fresh install is usable out of the box.
- **Self-hostable** — Postgres, S3-compatible storage, and Gotenberg, all wired up in one [`docker-compose.yml`](./docker-compose.yml). Your content stays on your own bucket.

## Quickstart

There is no hosted demo — which suits the pitch: the only server in this story is yours. Docker Compose is the fastest way to try RelayPoint, starting Postgres, MinIO (S3), and Gotenberg alongside the app.

### Prerequisites

- Node.js v22+ (dev scripts, including the admin promotion tool)
- Docker with the Compose plugin

### 1. Configure the environment

```sh
cp .env.example .env
```

Open `.env` and set at least:

| Variable | Purpose |
| --- | --- |
| `POSTGRES_PASSWORD` | Password for the Postgres container |
| `S3_ACCESS_KEY` / `S3_SECRET_KEY` | MinIO credentials (any non-empty values for local use) |
| `AUTH_SECRET` | Auth.js secret — generate with `openssl rand -base64 32` |

For a local login without an OAuth provider, nothing extra is needed: when no `AUTH_PROVIDERS` are configured, the email/password form enables itself. The **first** account you create becomes the admin; further signups stay closed until you set `AUTH_LOCAL_ALLOW_SIGNUP="true"`.

### 2. Start everything

```sh
docker compose up -d
```

Migrations run automatically on boot. Open [http://localhost:3000](http://localhost:3000) — the login page confirms the stack is up; create the first account there to get the admin role.

### 3. Promote an existing user later (optional)

```sh
npx tsx scripts/promote-admin.ts
```

## Configuration

All configuration is environment-driven. Key variables:

| Variable | Description |
| --- | --- |
| `ORIGIN` / `APP_URL` | Public origin of the app (used for callbacks and links) |
| `DATABASE_URL` | Postgres connection string |
| `AUTH_SECRET` | Auth.js signing secret (required) |
| `AUTH_PROVIDERS` + `AUTH_<PROVIDER>_ID` / `_SECRET` / `_ISSUER` | Comma-separated Auth.js provider ids and per-provider credentials |
| `AUTH_CUSTOM_OIDC_*` | Generic OIDC provider not in the Auth.js catalog |
| `AUTH_LOCAL_ENABLED` / `AUTH_LOCAL_ALLOW_SIGNUP` | Force local login on/off (auto by default); allow local self-registration |
| `AUTH_ADMIN_GROUP` | IdP group/role that grants the admin role on login |
| `PUBLIC_S3_ENDPOINT` / `_BUCKET_NAME` / `_REGION`, `S3_ACCESS_KEY` / `S3_SECRET_KEY` | S3-compatible storage settings |
| `GOTENBERG_URL` | Gotenberg endpoint for PowerPoint conversion |
| `MAX_UPLOAD_BYTES_MB` / `BODY_SIZE_LIMIT` | Upload cap (app-level / HTTP layer) |
| `PUBLIC_ORGANIZATION_NAME`, `PUBLIC_AUTH_PROVIDER_<ID>_LABEL` | UI labels |

> [!WARNING]
> The two upload caps must stay in sync: `MAX_UPLOAD_BYTES_MB` (app) and `BODY_SIZE_LIMIT` (HTTP layer). Raising only one has no effect.

The full annotated list lives in [`.env.example`](./.env.example).

## Deployment

The [`Dockerfile`](./Dockerfile) builds a production image running a custom Node server (SvelteKit + the WebSocket layer). Run it behind a TLS-terminating reverse proxy and point `ORIGIN`/`APP_URL` at the public URL.

> [!NOTE]
> By design, the bucket policy in [`public-policy.json`](./public-policy.json) grants public read to display content — display clients fetch slides without credentials. Keep anything you don't want world-readable out of the content bucket.

## FAQ

<details>
<summary>FAQ — displays, storage, sync, offline behavior, auth</summary>

**Do displays need accounts or logins?**
No. Each display opens a public kiosk URL (`/view/<id>`) in any browser — Chrome in kiosk mode, a tablet browser, or an Android TV WebView — receives its playlist from the display API, and keeps itself in sync.

**Where does my content live?**
Entirely on your own S3-compatible bucket (MinIO included in the compose stack). Nothing is proxied through third parties.

**How do screens stay in sync?**
Every slide change broadcasts over a WebSocket, while the carousel itself is computed from a shared timeline base timestamp — clocks, not messages, are the source of truth. Reconnecting clients resync instantly.

**Does it work on flaky networks?**
Clients reconnect with exponential backoff, cache slides in the Service Worker, and show the last published state while offline.

**Can I use it without an identity provider?**
Yes. With no OAuth/OIDC configured, a local email/password login is enabled automatically; the first account becomes the admin and self-signup stays closed unless you opt in.

</details>

## Contributing

PRs welcome — read [CONTRIBUTING.md](./CONTRIBUTING.md) before opening one. For security issues, see [SECURITY.md](./SECURITY.md); planned work (not yet shipped) lives in [ROADMAP.md](./ROADMAP.md).

<details>
<summary>Running RelayPoint from source: dev setup, checks, and project layout</summary>

**Local dev environment** (full workflow in [CONTRIBUTING.md](./CONTRIBUTING.md)):

```sh
npm install
cp .env.example .env          # then edit as in the Quickstart
docker compose up -d postgres s3 gotenberg
npx prisma migrate dev
npm run dev
```

**Checks** — what each runs:

```sh
npm run check   # type checking
npm run lint    # ESLint + Prettier
npm run test    # Playwright e2e (seeds its own user/display/session)
```

The e2e suite needs a reachable Postgres and S3 endpoint (see the `DATABASE_URL` / `S3_*` env vars in [`.github/workflows/ci.yml`](./.github/workflows/ci.yml)). Where `npx playwright install` can't download a browser, point `PLAYWRIGHT_EXECUTABLE_PATH` at an existing Chromium binary.

**Project layout**:

```
src/
  lib/
    components/   Svelte components (ui/ = shadcn-svelte primitives)
    server/       Server-side logic: auth, S3, WebSockets, Prisma
    stores/       Client-side state
  routes/         SvelteKit routes (dashboard, display client, API)
prisma/           Database schema and migrations
e2e/              Playwright end-to-end tests
scripts/          Operational CLI (promote-admin)
```

</details>

## Acknowledgements

Built on SvelteKit (Svelte 5), TypeScript, Prisma, PostgreSQL, Tailwind CSS + shadcn-svelte, Auth.js, and `ws`; PowerPoint conversion via Gotenberg + Poppler; storage on any S3-compatible bucket; tested with Playwright.

## License

Distributed under the [MIT License](./LICENSE).
