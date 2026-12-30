# Portfolio

Personal website of Vinicius Leccioli, in English and Portuguese. Built with Python and Flask, and published as static pages on GitHub Pages.

## Run it locally

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
flask --app app run --debug
```

Open http://127.0.0.1:5000. With `--debug`, drafts are visible and marked as such.

## Where things are

| File | What it does |
|---|---|
| `content.py` | All text, in both languages |
| `app.py` | Routes |
| `templates/german.html` | The `/de/` page, a joke kept out of search engines |
| `helpers.py` | Date formatting, translation, photo sizes and sorting |
| `templates/`, `static/` | HTML, CSS, JavaScript, fonts and images |
| `static/js/header.js` | Top bar that hides on the way down and returns on the way up |
| `static/js/trail.js` | The line that follows the scroll, from the name to the contact section |
| `static/js/reveal.js` | Blocks that appear as they enter the screen |
| `prepare_photos.py` | Converts photos to WebP (150 KB at most) and removes metadata such as GPS location |
| `freeze.py` | Generates the static site in `build/` |
| `tests/` | Checks that run before every publish |

## Publish

Every push to `main` runs the tests, generates the site and publishes it. If a test fails, the live site does not change.
