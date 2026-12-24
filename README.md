# tanayayiliath.github.io

Personal portfolio and CV site, built with [Hugo](https://gohugo.io/) and a small custom theme (no theme dependency, no JavaScript, no web fonts). Every page is one HTML file under 10 KB gzipped with its CSS inlined. Deployed to GitHub Pages by GitHub Actions on push to `main`.

## Edit

- **CV and publications:** `data/cv.yaml`. The CV page, the Publications page and the home page all read from it. `show: false` hides an entry.
- **Home page:** tagline and links in `hugo.toml`, the "Now" box in `content/_index.md`.
- **Research and projects:** one Markdown file each in `content/research/` and `content/projects/`. Front matter `blurb`, `stat` and `weight` drive the cards and their order.
- **Resume PDF:** replace `static/Tanay_Ayiliath_Resume.pdf`.
- **Look:** `assets/css/main.css` (colours are CSS variables at the top, with a light and a dark set). Templates are in `layouts/`. The hero drawing is `layouts/_partials/hero-art.html`.

## Run locally

```
hugo server
```

Then open http://localhost:1313. Needs Hugo 0.158 or later.
