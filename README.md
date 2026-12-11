# website

My personal site, for GitHub Pages. Plain HTML and one stylesheet, no build step; `.nojekyll`
tells GitHub Pages to serve the files as they are. To be published as the repo
`a-alperen-sen/a-alperen-sen.github.io`, which GitHub serves at https://a-alperen-sen.github.io.

## Pages

- `index.html`: welcome, with the mosquito's crease pattern drawing itself in, from the centre
  (written into the page by `tools/ori2svg.py`).
- `work.html`: the professional page. A timeline on top, each entry linking to its write-up below
  (`#thesis`, `#mlp`, …), its code on GitHub, or outside; then research and projects in depth.
- `origami.html`: one row per design, the model folded next to its crease pattern.
- `shelf.html`: what I enjoyed, a section per kind (films, series, books, …), titles only,
  strictly alphabetical (a leading "The" counts); from the journal's consume tags (`#books`, `#movies`, `#series`, …). Not from
  `leisure/`: those lists are what I want to get to.
- `style.css`: shared; colors are CSS variables, redefined for dark mode. `.sc` is small caps, for
  my surname wherever it appears.

## Tools

- `python3 tools/ori2svg.py ../origami`: from the `.ori` files, writes `assets/cp/*.svg` (origami
  page) and the inline mosquito in `index.html` (between `<!-- cp:hero -->` and `<!-- /cp -->`).
- `python3 tools/head.py`: rewrites the shared part of every page's `<head>` (fonts, icons, link
  preview tags, from the page's title and description), and links local files as `file?v=hash`,
  so browsers fetch a stylesheet again as soon as it changes. Run it after adding a page,
  changing a title, or editing `style.css` or an icon.
- `sh tools/render.sh`: renders `tools/og.html` to `assets/og.png` (the picture shown when the
  link is shared) and `tools/icon.html` to the favicons. Needs firefox and ImageMagick.

## Keeping it current

- CV: `make site` in `cv/` publishes it: copies `cv.pdf` to `assets/cv.pdf`, commits, pushes.
  Don't edit it here.
- Work: research, projects and honors follow `cv/cv.typ`; update both.
- The "Now" line on the home page carries its month: update both together.
- Shelf: copied by hand from the journal.
- Photos: resized to 1000px from `origami/photos`
  (`magick in.jpg -resize '1000x1000>' -strip -quality 82 out.jpg`).
- Fonts are self-hosted (`assets/fonts/`, OFL), so visitors' browsers never contact Google.

## Preview

```sh
python3 -m http.server -d . 8000   # http://localhost:8000
```

## Ideas

- Origami of the day: the home page draws a different design each day, number
  `dayOfYear % count` among the designs that have a photo. Commit 0797aa9 had it working
  (`ori2svg.py` wrote the patterns to `assets/cp/patterns.js`, a script picked one). Worth it
  once there are more of them.
- A Notes page (removed for now, in commit c994662): pick what goes on it.

## Open questions

- Origami: photos without the burned-in captions; a photo of the wolf medallion; patterns for the
  bear and the school girl; the other models in `origami/models.md`.
- LinkedIn? A photo of me?
- Once live: uncomment the website line in `cv/cv.typ`.
