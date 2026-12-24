# tanayayiliath.github.io

Personal portfolio and CV site, built with [Hugo](https://gohugo.io/) and a small custom theme (no JavaScript, no web fonts). Every page is one HTML file with its CSS inlined. Figures are WebP and load lazily. Deployed to GitHub Pages by GitHub Actions on push to `main`.

## Edit

- **CV and publications:** `data/cv.yaml`. The CV page, the Publications page and the home page all read from it. `show: false` hides an entry.
- **Home page:** tagline and links in `hugo.toml`, the "Now" box in `content/_index.md`.
- **Research and projects:** one Markdown file each in `content/research/` and `content/projects/`. Front matter `blurb`, `stat` and `weight` drive the cards and their order.
- **Resume PDF:** replace `static/Tanay_Ayiliath_Resume.pdf`.
- **Look:** `assets/css/main.css` (colours are CSS variables at the top). Templates are in `layouts/`. Figures: `static/img/`, shown with the `fig` shortcode.

## Run locally

```
hugo server
```

Then open http://localhost:1313. Needs Hugo 0.158 or later.
