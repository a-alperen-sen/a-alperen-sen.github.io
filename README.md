# website

My personal site, for GitHub Pages. Plain HTML and one stylesheet, no build step; `.nojekyll`
tells GitHub Pages to serve the files as they are. To be published as the repo
`a-alperen-sen/a-alperen-sen.github.io`, which GitHub serves at https://a-alperen-sen.github.io.

## Pages

- `index.html`: welcome, with the origami of the day: crease pattern number (day of the year mod
  the number of patterns), drawn in from the centre.
- `work.html`: the professional page. Research and projects in more depth than the CV, a timeline.
- `origami.html`: my designs; the ones with an `.ori` file flip between photo and crease pattern.
- `shelf.html`: what I enjoyed (from `leisure/*/README.md`), learning resources, programs.
- `notes.html`: the archiving system, the recipe, the system prompt (from `compilations/`).
- `style.css`: shared; colors are CSS variables, redefined for dark mode.

## Keeping it current

- CV: `make site` in `cv/` copies `cv.pdf` to `assets/cv.pdf`. Don't edit it here.
- Work: research, projects and honors follow `cv/cv.typ`; update both.
- Crease patterns: `python3 tools/ori2svg.py ../origami` writes `assets/cp/*.svg` (origami page)
  and `assets/cp/patterns.js` (home page) from the `.ori` files. A new `.ori` joins the rotation
  once you rerun it; give it a card in `origami.html` with `id` = its file name.
- Photos: resized to 1000px from `origami/photos` (`magick in.jpg -resize '1000x1000>' -strip -quality 82 out.jpg`).
- Shelf and notes are copied by hand from their lists; the "Now" line on the home page too.
- Bump "Updated …" in the footers.

## Preview

```sh
python3 -m http.server -d . 8000   # http://localhost:8000
```

## Open questions

- Shelf: the second blocks of the movie and series lists (Blade Runner…, Rick and Morty…): enjoyed,
  or to watch? Left out for now.
- Publish the code of mlp-universality, bifibration and digital-origami, then link it.
- MLP figures: regenerate and add the cross-width trajectories to `work.html`.
- Origami: photos of the wolf medallion and the other models in `origami/models.md`.
- LinkedIn? A photo of me?
- Once live: uncomment the website line in `cv/cv.typ`.
