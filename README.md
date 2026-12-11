# Kindline Studio: multi-page design preview (site-v2)

A **design preview** of the Kindline Studio site. It's a concept mockup, not a live business site. Every page has `noindex`. Placeholders are marked in [brackets].

Pages: `index.html` (Home), `process.html` (How it works), `pricing.html`, `about.html`, `faq.html`, `book.html` (Book a call).
Shared files: `styles.css`, `site.js` (scroll header, mobile menu, copper sticky bar, FAQ plus-to-star morph), `favicon.svg`, `logo-mark.svg`.
It's plain static HTML with relative links only and no build step, so it works on GitHub Pages under `/kindline-preview/`.

**Preview-only comment layer:** `comment.css` and `comment.js`.
- Tap **Comment**, then tap anywhere to drop a numbered note.
- Notes are saved in this browser, separately for each page.
- **Notes (n)** opens the list. From there, **Copy all notes** copies this page's notes, **Copy every page** copies notes from all pages, and **Clear all** (tap twice to confirm) clears this page's notes.
- Copied lines look like `1. [Pricing > Care plans] (mobile) note`.
- Delete both files and their tags before a real launch.

Source/QA tooling lives next to this folder in `../site-v2-tools/` (`gen.py` regenerates the pages, and `qa.js` takes the screenshots in `shots/`).
