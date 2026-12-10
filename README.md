# website

My personal site, for GitHub Pages. Plain HTML and one stylesheet, no build step; `.nojekyll`
tells GitHub Pages to serve the files as they are. To be published as the repo
`a-alperen-sen/a-alperen-sen.github.io`, which GitHub serves at https://a-alperen-sen.github.io.

## Pages

- `index.html`: welcome, with the origami of the day: crease pattern number (day of the year mod
  the number of patterns), drawn in from the centre.
- `work.html`: the professional page. A timeline on top, each entry linking to its write-up below
  (`#thesis`, `#mlp`, …) or outside; then research and projects in more depth than the CV.
- `origami.html`: my designs; the ones with an `.ori` file flip between photo and crease pattern.
  Only patterns with a photo are in the home page's rotation.
- `shelf.html`: what I read, watched and played, by year, from the journal's consume tags
  (`#books`, `#movies`, `#series`, …). Not from `leisure/`: those lists are what I want to get to.
- `style.css`: shared; colors are CSS variables, redefined for dark mode.

## Keeping it current

- CV: `make site` in `cv/` copies `cv.pdf` to `assets/cv.pdf`. Don't edit it here.
- Work: research, projects and honors follow `cv/cv.typ`; update both.
- Crease patterns: `python3 tools/ori2svg.py ../origami` writes `assets/cp/*.svg` (origami page)
  and `assets/cp/patterns.js` (home page) from the `.ori` files. A new `.ori` joins the rotation
  once you rerun it; give it a card in `origami.html` with `id` = its file name.
- Photos: resized to 1000px from `origami/photos` (`magick in.jpg -resize '1000x1000>' -strip -quality 82 out.jpg`).
- Shelf is copied by hand from the journal; the "Now" line on the home page too.
- Bump "Updated …" in the footers.

## Preview

```sh
python3 -m http.server -d . 8000   # http://localhost:8000
```

## Open questions

- Notes page: removed for now (in git history, commit c994662); pick what goes on it later.
- ESPR: the journal's programs table says 2022, the CV says 2023 and 2024.
- Publish the code of mlp-universality, bifibration and digital-origami, then link it.
- MLP figures: regenerate and add the cross-width trajectories to `work.html`.
- Origami: photos of the wolf medallion and the other models in `origami/models.md`.
- LinkedIn? A photo of me?
- Once live: uncomment the website line in `cv/cv.typ`.
