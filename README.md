# nusfsae/docs

The NUS FSAE organization's one-stop documentation site, published at
**https://nusfsae.github.io/docs/**.

Organized BookStack-style: **shelves → books → chapters → pages**.
Shelves, books, and chapters are all folders; pages are markdown files.
Shelves can nest (a project can sit inside a domain shelf). Every
department can add a shelf — the `docs/lts/` tree is the pattern to copy.

## Conventions

- Every folder has an `index.md` landing page (`has_children: true`).
- A page's `parent:` must equal its folder's landing title — CI lint
  enforces it, so the sidebar can never diverge from the file tree.
- Diagrams (`.svg` + `.mmd` source) sit next to the page embedding them.
- Internal links use `{{ "/path/" | relative_url }}` — never bare
  relative or absolute paths (CI link check enforces it).

## Local development

```bash
bundle install
bundle exec jekyll serve
# → http://127.0.0.1:4000/docs/
```

## CI

Every PR: site build + tree lint + link check. Pushes to `main` deploy
to GitHub Pages.
