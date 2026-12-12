# tanayayiliath.github.io

Placeholder CV website built with [Hugo](https://gohugo.io/) and the [PaperMod](https://github.com/adityatelange/hugo-PaperMod) theme, deployed to GitHub Pages by GitHub Actions.

Link: https://tanayayiliath.github.io/

## Edit

- **CV:** edit `data/cv.yaml`. The CV page (`content/cv.md`) renders it through `layouts/_shortcodes/cv.html`.
- **Home page text and links:** `hugo.toml` (`params.homeInfoParams`, `params.socialIcons`).
- **Projects:** one Markdown file per project in `content/projects/`. `weight` sets the order.
- **Resume PDF:** replace `static/Tanay_Ayiliath_Resume.pdf`.
- **Styles:** `assets/css/extended/cv.css`.

## Run locally

```
git clone --recurse-submodules https://github.com/TanayAyiliath/TanayAyiliath.github.io
cd TanayAyiliath.github.io
hugo server
```

Then open http://localhost:1313. Needs Hugo 0.158 or later.
