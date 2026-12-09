# emilyhk.com

Personal site of Emily Hough-Kovacs, built with [Jekyll](https://jekyllrb.com/) on GitHub Pages. The theme started from [Jekyll Now](https://github.com/barryclark/jekyll-now).

- `about.md`: the About page
- `_posts/`: blog posts (`mathjax: true` in a post's front matter turns on math rendering)
- `resume/`: resume sources, built to the PDFs at the site root by `resume/build.sh`. Role bullets live once in `resume/experience.md`; `build.sh` copies them into each resume and into `resume/linkedin-experience.md`.
- `/resume/ds/` and `/resume/ais/` count a visit in GoatCounter (add `?ref=company` to see who opened it), then open the PDF.

Run locally with `bundle exec jekyll serve`.
