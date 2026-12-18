# Evoke Strategic Solutions — website

A static website (plain HTML, CSS and a small script) for hosting free on GitHub Pages. There is nothing to build or install.

## Files
- `index.html` — home page
- `about.html` — mission, who we serve, editorial standards
- `publications.html` — publications library with topic filters and search
- `articles/` — the twelve articles
- `404.html` — "page not found" page (GitHub Pages uses it automatically)
- `assets/` — styles, script, favicon and the social-sharing image
- `robots.txt` — lets search engines index the site

## Publish free on GitHub Pages (about 10 minutes)
1. Create a free account at github.com. Pick a username that suits the brand, for example `evokestrategic`.
2. Create a new **public** repository named exactly `<your-username>.github.io` (for example `evokestrategic.github.io`). This puts the site at the root address, which the 404 page needs.
3. Choose **uploading an existing file**, drag in everything from this folder (keep the `articles` and `assets` folders), then **Commit changes**.
4. Open **Settings → Pages**. Under "Build and deployment", pick **Deploy from a branch**, then branch `main` and folder `/ (root)`. Save.
5. After a minute or two your site is live at `https://<your-username>.github.io`.

## Use your own domain
In **Settings → Pages → Custom domain**, enter your domain (for example `www.evokestrategic.com`), then add the DNS records GitHub shows you at your domain registrar. Turn on **Enforce HTTPS** once it's available.
Once the domain is live, tell Claude the address so it can add a sitemap and full-address link previews.

## Alternatives
Cloudflare Pages and Netlify also host static sites for free. Upload this same folder to either one.

## Contact form
Static hosting can't send email by itself. To receive briefing requests, connect a form service such as Formspree or Netlify Forms, or replace the form with your email address. The form is in `index.html` (search for `id="cform"`). The "Email address to be added" line is in the same section.

## Adding a publication
Copy an existing file in `articles/`, change its content, then add a matching `<li class="pub">` entry to `publications.html`.
