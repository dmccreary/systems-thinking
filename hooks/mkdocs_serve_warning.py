"""MkDocs-only hook: warn when this book is previewed with `mkdocs serve`.

This book is built and deployed with Zensical (see AGENTS.md). MkDocs renders
it differently -- most visibly it does not rewrite relative <iframe src>
paths the way Zensical does. Every MicroSim in this book is currently
embedded from a chapter's own `index.md` (e.g.
chapters/03-cld-notation-and-loop-identification/index.md), where the
embedding page's source depth already matches its served URL depth, so
today that difference happens not to break anything visibly. A future page
that embeds a MicroSim from a flat, non-`index.md` page (one level shallower
once built) would be affected, so this guard stays in place for that case.

Zensical does not run `hooks:` from mkdocs.yml, so this only ever runs under
MkDocs. The warning is emitted for `serve` only, never for `build`, so that
`mkdocs build --strict` (the authoritative check) still passes cleanly.
"""

import logging
import sys

log = logging.getLogger("mkdocs.hooks.serve-warning")

# One logical line per sentence group, no manual padding: in a terminal MkDocs'
# log formatter wraps each line to the window width and indents continuation
# lines itself, so hand-aligned text would end up double-indented.
MESSAGE = (
    "You are running `mkdocs serve`, but this book is built and deployed with "
    "Zensical.\n"
    "MkDocs renders it differently: it does not rewrite relative <iframe src> "
    "paths the way Zensical does, which can break MicroSims embedded from a "
    "flat (non-index.md) page in this preview.\n"
    "Use `zensical serve` from the `zensical` conda env instead (see AGENTS.md)."
)


def _subcommand():
    """The mkdocs subcommand actually typed: the first non-option argument."""
    return next((arg for arg in sys.argv[1:] if not arg.startswith("-")), None)


def on_startup(command, dirty):
    # `mkdocs serve --clean` reports command == "build", so also check argv.
    if command == "serve" or _subcommand() == "serve":
        log.warning(MESSAGE)
