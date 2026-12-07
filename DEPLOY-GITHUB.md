# Hosting the Air Control Engineers website on GitHub Pages

GitHub Pages hosts this site for free, with HTTPS, and can serve it on the business's own domain, `www.aircontrolengineerskum.com`.

This folder (`website/`) is the whole repository. Everything GitHub needs is already in it:

| File | What it does |
|---|---|
| `index.html`, `*.html`, `assets/` | The finished website |
| `.github/workflows/deploy-pages.yml` | Rebuilds and publishes the site on every push to `main` |
| `.nojekyll` | Tells GitHub to serve the files as they are (no Jekyll processing) |
| `.gitignore` | Keeps junk files (`__pycache__`, `Thumbs.db`) out of the repo |
| `404.html` | Shown by GitHub Pages for any missing page |
| `sitemap.xml`, `robots.txt` | For Google |
| `_build/` | The page generator (used by the workflow, never published) |

---

## Step 1: Create the repository

1. Sign in at https://github.com (create a free account if needed, ideally a company account rather than a personal one).
2. Click **New repository**.
3. Name it, e.g. `aircontrolengineers-website`.
4. Visibility: **Public**. (Pages on a free account requires a public repo; private repos need GitHub Pro or higher.)
5. Do **not** add a README, .gitignore or licence; this folder already has them.
6. Click **Create repository** and copy its URL, e.g. `https://github.com/YOUR-ACCOUNT/aircontrolengineers-website.git`.

## Step 2: Upload the files

### Option A: GitHub Desktop (easiest, no commands)
1. Install https://desktop.github.com and sign in.
2. **File → Add local repository →** choose this `website` folder. When it says "not a Git repository", click **create a repository** (keep the folder name; leave other options as they are).
3. Type a summary such as `Initial website` and click **Commit to main**.
4. Click **Publish repository**, untick **Keep this code private**, and publish to the account from Step 1.
   (If you already created the repo in Step 1, use **Repository → Repository settings → Remote** and paste its URL first, then **Push origin**.)

### Option B: Command line
Run these inside the `website` folder:
```bash
git init -b main
```
```bash
git add .
```
```bash
git commit -m "Initial website"
```
```bash
git remote add origin https://github.com/YOUR-ACCOUNT/aircontrolengineers-website.git
```
```bash
git push -u origin main
```

> Don't upload through the browser's "Add file → Upload files" page: browsers often skip the hidden `.github` and `.nojekyll` items, so the automatic publishing would not be set up.

## Step 3: Turn on GitHub Pages
1. In the repository, open **Settings → Pages**.
2. Under **Build and deployment → Source**, choose **GitHub Actions**.
3. Open the **Actions** tab. The run **Deploy website to GitHub Pages** starts on its own (or click **Run workflow**). It takes about a minute.
4. When it shows a green tick, the site is live at
   `https://YOUR-ACCOUNT.github.io/aircontrolengineers-website/`

## Step 4: Connect the domain (www.aircontrolengineerskum.com)
1. **Settings → Pages → Custom domain**: enter `www.aircontrolengineerskum.com` and click **Save**.
2. At the domain registrar (GoDaddy, Hostinger, BigRock, etc.), open the DNS settings and add:

| Type | Host / Name | Value |
|---|---|---|
| CNAME | `www` | `YOUR-ACCOUNT.github.io` |
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |

   Remove any older A or CNAME records for `@` and `www` that point to another host.
3. DNS can take from a few minutes up to 24–48 hours. When GitHub shows **DNS check successful**, tick **Enforce HTTPS**.
4. Recommended: **Settings (account or organisation) → Pages → Add a domain** to verify `aircontrolengineerskum.com`, so nobody else can claim it on GitHub.

Both `aircontrolengineerskum.com` and `www.aircontrolengineerskum.com` will then open the site.

## Step 5: After going live
- **Google Search Console** (https://search.google.com/search-console): add the domain, then submit `https://www.aircontrolengineerskum.com/sitemap.xml`.
- **Google Business Profile**: make sure the name, address, phone and website match the site exactly.
- Test the WhatsApp buttons, phone links and the booking form on a phone.

## Updating the site later
1. Edit text in `_build/content_data.py`, `_build/content_pages.py` or `_build/content_journal.py` (phone numbers and address are in `BIZ` inside `_build/build.py`). To swap an image, replace the file in `assets/img/` and keep the same name.
2. Optional: preview locally with `python _build/build.py` and then `python -m http.server 8642`, and open http://localhost:8642.
3. Commit and push (GitHub Desktop: **Commit to main → Push origin**). The workflow rebuilds and republishes automatically in about a minute.

## Troubleshooting
| Problem | Fix |
|---|---|
| Actions run fails at "Configure GitHub Pages" | Settings → Pages → Source must be **GitHub Actions** (Step 3). Then re-run the workflow. |
| Site shows 404 straight after setup | Wait 1–2 minutes and refresh; check the Actions run finished green. |
| Custom domain says "improperly configured" | DNS has not finished updating, or old records are still present. Re-check Step 4. |
| "Enforce HTTPS" greyed out | GitHub is still issuing the certificate. It can take up to 24 hours after DNS is correct. |
| Changes not showing | Hard refresh (Ctrl + F5). Check that the latest Actions run succeeded. |
