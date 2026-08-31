# Deploying

The site is static. The only moving part is one Netlify function that stands in
for `serve.py`, because a CDN has no disk to write to.

```
tools/build.py          →  dist/        what goes live (67.6 MB, 128 files)
netlify/functions/      →  the backend  ping / projects / clients / media / logo
netlify.toml            →  build, redirects, headers
```

`source/` is 1.6 GB of PSDs and is in `.gitignore`. It never ships.

---

## The one thing to decide first: `ADMIN_TOKEN`

`serve.py` is safe because it binds to `127.0.0.1` — nothing off the machine can
reach it. On a public URL that protection is gone, so **every writing route
requires a token**.

In Netlify: **Site configuration → Environment variables → Add a variable**

| key | value |
|---|---|
| `ADMIN_TOKEN` | a long random string you make up |

Generate one:

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

Until it is set the API answers reads and **refuses every write**, and
`admin.html` says so in a banner. That is the safe direction to fail — a site
with no token is read-only, not wide open.

Nobody but you should have this string. It is the whole lock.

---

## Deploying

**This machine has no Node or npm**, so the Netlify CLI cannot run here as
things stand. Connecting a Git repo is the path that needs nothing installed
locally — Netlify's build image already has Python 3 and Node.

### Connect a repo (recommended — no local tooling)

```bash
cd ~/Desktop/tenthirty-deploy
git init && git add -A && git commit -m "TenThirty site"
```

That folder is made by `python3 tools/bundle.py` in the working project — it is
this project minus `source/`, `dist/`, the PSD tools and the build notes. Re-run
it after any change and push again.

Push it to GitHub, then in Netlify: **Add new site → Import an existing
project**, pick the repo, and accept the settings it reads from `netlify.toml`:

| | |
|---|---|
| Build command | `python3 tools/build.py` |
| Publish directory | `dist` |
| Functions directory | `netlify/functions` |

Set `ADMIN_TOKEN` (above), then deploy. Every push redeploys.

### Or the CLI, if you install Node

```bash
npm install
npx netlify deploy --prod
```

### Drag-and-drop will not work here

Dropping `dist/` on Netlify deploys the site but **not** the function — npm
dependencies are not installed for drag-and-drop, so `@netlify/blobs` would be
missing and every save would fail. The site would look right and the admin
would not work. Use one of the two above.

---

## Editing content once it is live

Open `https://<your-site>/admin.html`. It asks for the token the first time and
keeps it in `sessionStorage` — gone when the tab closes, never in the URL.

Saves go to **Netlify Blobs**, not to a file, so they take effect immediately
with no redeploy. The public pages try the live copy first and fall back to the
one baked into the deploy, so a site that has never been edited still renders.

### Uploads have a 6 MB ceiling

Netlify caps a function request at 6 MB, where `serve.py` allowed 512 MB. Every
file in `assets/media/` today is under 3 MB, so images are unaffected. Anything
larger — a video, typically — has to be committed to `assets/media/` and
deployed. The admin says so rather than failing silently.

### Where uploaded files live

Baked media is served straight off the CDN. Uploaded media is in Blobs, and
`netlify.toml` sends any `/assets/media/*` the deploy does not have to the
function instead. That redirect is deliberately **not** `force`d — an un-forced
redirect only fires when no static file matches — so the two eras coexist under
one URL shape and nothing had to be renamed.

---

## Locally, nothing has changed

```bash
python3 serve.py        # http://localhost:8932
```

`serve.py` now also answers `GET /api/projects` and `GET /api/clients`, purely
so it mirrors the deployed backend and the pages' live-first probe does not 404
on every load. Saves still land in `content/projects.json` and
`assets/media/`, exactly as before.

To check what would ship:

```bash
python3 tools/build.py
cd dist && python3 -m http.server 8940
```

`--no-admin` leaves the editor out of the deploy entirely, if you would rather
it not be on the public site at all.
