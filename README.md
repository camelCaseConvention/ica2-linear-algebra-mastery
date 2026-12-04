# ICA2 Linear Algebra Mastery — source archive

A browser-only quiz interface with stars, missed-question review, mastery streaks, shuffled choices, saved rounds and JSON progress backup.

Only two invented demonstration questions are included. Original course questions, source documents, extraction scripts and the written-solutions PDF are preserved privately and excluded from this public repository and its history.

## Run

Serve the static files over HTTP, for example:

```sh
python -m http.server 8000 --directory site
```

Open localhost:8000. Progress stays in the browser; there is no server database or AI credential. Run `npm test` to check the demonstration bank. The `site/` directory contains authored HTML, JavaScript and CSS, not a compiled bundle. A small reusable MathML helper is retained under `tools/`.

See [the reusable gamification build guide](docs/building-a-gamified-quiz-site.md), including the proposed compact Double Down and downloadable feedback designs.
