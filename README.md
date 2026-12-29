# Species bookmark website

**Live site:** https://sthanikchihna.github.io/  
**Short QR links:** https://sthanikchihna.github.io/q/B001/ and so on.

> Never rename the `sthanikchihna` account or the `sthanikchihna.github.io` repository once QR codes are printed: printed codes would stop working.

**Adding a species? Follow [GUIDE.md](GUIDE.md).**

Every bookmark has a QR code that opens a page for its species: sound with a live spectrogram, photos, where and when to see it, size, look-alikes, fun facts, a quiz and a collection stamp. Pages are edited in a web form, so no coding is needed after setup.

**How it fits together:** you edit in **Pages CMS** → it saves to this GitHub repository → **GitHub Actions** builds the site with **Hugo** → it goes live on **GitHub Pages** about a minute later.

---

## One-time setup (about 30 minutes)

### 1. Site files

The site files are already in this repository.

### 2. Turn on GitHub Pages
1. In the repository, open **Settings → Pages**.
2. Under **Build and deployment → Source**, choose **GitHub Actions**.
3. Open the **Actions** tab, choose **Build and publish site**, then **Run workflow**. When "Build and publish site" shows a green tick, the site is live.

### 3. Put in your brand details
Open `hugo.toml` on GitHub and change the lines marked ★:
- `baseURL`: your address, e.g. `https://sthanikchihna.github.io/`
- `title`: the brand name

The tagline, shop link and email are in the editor under **Shop link, email and tagline**.

### 4. Connect the web editor
1. Go to **app.pagescms.org** and sign in with GitHub.
2. Install the Pages CMS GitHub app on the `sthanikchihna` account when asked, and allow access to the site repository.
3. Open the repository. You will see **Species**, **Brand pages**, **Home page text** and **Shop link, email and tagline**.
4. To let others edit (a translator, a colleague), invite them by email from the editor's **Collaborators** page.

The free plan of Pages CMS covers everything this site needs.

---

## Everyday use

**Adding species, publishing and QR codes: follow [GUIDE.md](GUIDE.md).**

---

## Before launch: checklist
- [ ] Replace the Indian Pitta placeholders: synthesised calls → real recordings, illustrations → real photos.
- [ ] Have the facts checked by an expert, and add their name as reviewer.
- [ ] Have a native speaker check the Hindi text.
- [ ] Untick **Show "sample page" note** on each species.
- [ ] Put in the real shop link and email in the editor.
- [ ] Optional: create a free GoatCounter account and put its code in the editor under **Shop link, email and tagline** to see which bookmarks get scanned.

---

## Adding a language later
1. In `hugo.toml`, add a block under `[languages]`, e.g. `[languages.ta]` with `languageName = "தமிழ்"` and `weight = 3`.
2. Copy `i18n/en.yaml` to `i18n/ta.yaml` and translate the right-hand side of each line.
3. In `.pages.yml`, add the language under `i18n → locales`.

## Moving to your own domain later
Buy the domain, then in **Settings → Pages → Custom domain** enter it and follow GitHub's DNS steps. Update `baseURL` in `hugo.toml`. GitHub forwards the old github.io address, so printed QR codes keep working.

## For developers
- Hugo 0.152.2 extended. Run `hugo server` to preview at http://localhost:1313/.
- Template: `layouts/species/page.html`; styles: `assets/css/main.css` (the pastel colours are at the top); interactions: `assets/js/species.js`.
- Short-link redirects are generated in `layouts/_partials/qr-redirects.html`.
- Translations fall back field by field to English (`layouts/_partials/sp.html`).
- `tools/check_species.py` runs before every build and stops it on mistakes; `tools/make_qr.py` makes the QR files.
