# website

My personal site, for GitHub Pages: professional first (research, projects), with an origami
page for the rest. Plain HTML and one stylesheet, no build step; `.nojekyll` tells GitHub Pages
to serve the files as they are.

To be published as the repo `a-alperen-sen/a-alperen-sen.github.io`, which GitHub serves at
https://a-alperen-sen.github.io.

## Preview

```sh
python3 -m http.server -d . 8000   # http://localhost:8000
```

## Layout

- `index.html`: about, research, projects.
- `origami.html`: photo gallery.
- `style.css`: shared by every page; colors are CSS variables, redefined for dark mode.
- `assets/`: `cv.pdf` (copied by `make site` in `now/cv`; don't edit here), the paper PDF, photos (resized to 1000px from `past/origami/photos`).

## Open questions

- LinkedIn?
- A photo of me?
- Publish the code of mlp-universality, bifibration and origami, then link it.
- Origami: more models (models.md lists dragonfly, flying snail, scorpion, seal, GitHub cat).
- Once live: uncomment the website line in `now/cv/cv.typ`.
- Keep in step with the CV: research, projects and honors come from `now/cv/cv.typ`.
