# EXAMORA — Internal Eval Vercel Deploy Clone

This folder is a standalone clone of `EXAMORA` prepared for **internal evaluation on Vercel**, preserving the existing role-separated SQLite databases (`database/students.db`, `database/admin.db`, `database/teachers.db`).

## What's Changed vs. `EXAMORA/`
- **Bundled data preserved:** Only the 3 active SQLite databases (`students.db`, `admin.db`, `teachers.db`) are included; old backups and `credential.txt` were excluded.
- **Writable `/tmp` copy on Vercel:** When `VERCEL=1` is set (and `EXAMORA_DATABASE_DIR` is not overridden), `app.py` copies the bundled databases into `/tmp/examora_database` on cold start and runs idempotent schema initialization via `api/index.py`.
- **HTTPS cookies on Vercel:** `SESSION_COOKIE_SECURE` defaults to `true` when `VERCEL=1` (override with `EXAMORA_SESSION_COOKIE_SECURE`).
- **Search indexing disabled:** `vercel.json` adds `X-Robots-Tag: noindex, nofollow`.

## Important Data Persistence Note (Internal Eval)
- Every cold start / deployment loads the **exact preserved snapshot** from `database/*.db`.
- Changes written during evaluation go to `/tmp/examora_database` — they persist inside a warm serverless instance, **but reset on cold starts/redeploys and are not shared across concurrent instances**.
- For permanent multi-user writes beyond internal evaluation, migrate to a hosted database (e.g., Turso or Postgres).

## Deploy Steps
1. **Via Vercel CLI:**
   ```bash
   cd deploy
   vercel login
   vercel
   ```
   Set environment variables in Vercel Project Settings (at minimum `EXAMORA_SECRET_KEY`), then run `vercel --prod`.
2. **Via private GitHub repo:** Push this `deploy/` folder to a **private** repo (note that `database/*.db` is intentionally kept tracked by `.gitignore`), import it in Vercel, add `EXAMORA_SECRET_KEY`, and deploy.
3. **Optional extra protection:** Enable **Vercel Deployment Protection** (Password / Vercel Authentication) in Project Settings since this is for internal evaluation.
