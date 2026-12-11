# Kindline previews (GitHub Pages)

Served at <https://drewwhitt.github.io/kindline-preview/>. Everything here is a design preview and carries `noindex`. All links are relative, so it works under `/kindline-preview/`.

```
/                         Kindline Studio site (6 pages). Comment mode is always on.
  index.html process.html pricing.html about.html faq.html book.html
  styles.css site.js favicon.svg logo-mark.svg
shared/comment/           The one shared comment tool (comment.js + comment.css) used by every site
concepts/<slug>/          Made-up clinics that show what Kindline can build. Public on purpose.
  aldermere/              Concept 1: a fictional luxury med spa in Franklin, TN
mockups/                  One folder per real prospect clinic. Never linked from anywhere. See mockups/README.md
_tools/                   Python generators for the pages (no dependencies): gen_root.py, gen_aldermere.py
```

## Comment mode

`shared/comment/comment.js` is configured on the `<script>` tag of each page:

```html
<script src="shared/comment/comment.js" data-comments="always" data-site="kindline" defer></script>
```

| Attribute | Meaning |
| --- | --- |
| `data-comments="always"` | The tool is always on. Used by the Kindline site. |
| `data-comments="review"` | The tool is **completely hidden and inert** (no buttons, no markup, no CSS loaded) unless the URL has `?review=on`. |
| `data-site="<folder>"` | Site key. Saved notes are namespaced by site and page, so sites never share notes. |

**Review mode**

- Open any page of a site with `?review=on` (for example `.../concepts/aldermere/?review=on`). The setting is remembered for that browser tab session, so it stays on while you move between that site's pages.
- `?review=off` turns it off again. Closing the tab also ends it.
- Prospects get the plain link and see no comment buttons. Open the review link yourself on a call to show how it works.
- Notes are saved in the browser (localStorage) under `kindline-notes-v3:<site>:<page path>`. "Copy all notes" copies this page, "Copy every page" copies the whole site only.

## Regenerating the pages

```
python3 _tools/gen_root.py        # rewrites the Kindline root pages
python3 _tools/gen_aldermere.py   # rewrites concepts/aldermere/*.html, favicon and logo mark
```

## Adding a concept

1. Make `concepts/<slug>/` with its own pages, fonts and styles.
2. Add `<meta name="robots" content="noindex, nofollow">` to every page.
3. Load the shared tool with a path that climbs to `shared/`, for example `<script src="../../shared/comment/comment.js" data-comments="review" data-site="concepts/<slug>" defer></script>`. Do not link `comment.css`; the script loads it only when review mode is on.
4. If the site has a sticky bottom bar, add class `sticky-on` to `<body>` while it is showing so the comment buttons sit above it.
5. Add the site to the private tracker (kept outside this repo).
