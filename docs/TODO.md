# TODO: Pre-existing content gaps found during the Zensical migration

This file is auto-excluded from the built site (`**/TODO.md` in
`exclude_docs`). It documents gaps found while migrating this repo to build
with Zensical alongside MkDocs. None of these were introduced by the
migration -- they are pre-existing, undocumented until now, and intentionally
left unfixed rather than fabricated. `mkdocs build --strict` does not pass
completely clean because of them (25 warnings); `zensical build -s` agrees.

## Stale early-draft chapter references (not fixed -- ambiguous)

- `about.md` (committed version) and `table-of-contents.md` both link to a
  chapter structure under `intro/ch-0N-*.md` that was never created on disk
  (the book now uses `chapters/NN-slug/index.md` instead, with different
  chapter titles and numbering). `table-of-contents.md`'s own chapter titles
  ("Chapter 2: Graph Databases", "Chapter 4: Title") don't correspond to any
  current chapter, so there's no safe mechanical fix -- the real, current
  table of contents already exists at `chapters/index.md`. Left as-is.
- Note: `about.md` is being fully rewritten in the author's own in-progress,
  uncommitted work (stashed and restored around this migration) -- the
  current committed version's dead links will likely disappear once that
  rewrite lands, so no fix was attempted here.

## Missing images / files (real path, file never generated)

- `appendices/prompts/cld/index.md` -> `./cld.html` (file never created)
- `appendices/prompts/stories/metcalf-law.md`, `moores-law.md`,
  `tragedy-of-the-commons.md`, `fish-tank/index.md` -> each references a
  local `./image-01.png` that was never generated
- `archetypes/tragedy-of-the-commons/commons.md` -> two missing images
  (`tragedy-of-the-commons-diagram.png`, `non-linear-example.png`)
- `chapters-draft/about-the-authors.md` -> missing `img/dan-headshot.jpg`
  (this is orphaned early-draft content, not nav-linked)
- `chapters-draft/graph/ch-04-systems-graph.md` -> missing
  `img/influence-diagram.png` (also orphaned early-draft content)
- `clds/cld-layout-rules-vis.md` -> 4 missing images (reinforcing/balancing
  loop direction diagrams)
- `stories/fish-tank/index.md` -> `../../prompts/first-grade/fish-tank.md`
  (the whole `docs/prompts/` tree this would live under was never created)
- `stories/matthew-effect/index.md` -> missing `image-11.jpg`

## Content never authored (nav entries removed rather than left dangling)

Three `mkdocs.yml` nav entries pointed at pages that were never written
(directory exists with only a CLD JSON file, or doesn't exist at all).
Removed from `nav:` rather than fabricating a page or leaving a dead link:

- "AI Flywheel" under Success to the Successful
  (`archetypes/success-to-the-successful/ai-flywheel/` -- no such directory;
  the AI Flywheel archetype is already covered under Technology Archetypes)
- "Sports Development" (`archetypes/success-to-the-successful/sports-development/`
  -- only a `sports-developmnet-cld.json` exists, no `index.md`)
- "Wealth Inequality" (`archetypes/success-to-the-successful/wealth-inequality/`
  -- only a `wealth-inequality-cld.json` exists, no `index.md`)

## Orphan / non-reader content excluded from the build

- `chapters-draft/ch-13-emergence/index.md` -- a 1-line stub that collided
  with the real content at `chapters-draft/ch-13-emergence.md` (both
  resolved to the same output path; Zensical hard-errors on this, MkDocs
  silently clobbered one with no warning). Excluded the stub, not deleted.
- `learning-graph/index-template.md` -- an author-only generator scaffold,
  not nav-linked, with internal links to files that don't exist for this
  book. Excluded from the build rather than fixed or left to warn.

## Not a gap -- confirmed correct, left alone

- `archetypes/shifting-the-burden/er-overuse.md/` is a real directory whose
  name happens to include a literal `.md` (containing its own `index.md` and
  a CLD JSON file). The nav entry and internal link that point at
  `.../er-overuse.md/index.md` are correct as originally written; only the
  *other* broken link in the same file (missing the `.md` in the directory
  name) needed fixing.
