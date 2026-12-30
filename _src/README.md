The HTML pages are generated. To change text on the home page or a tool page, edit `_src/build.py` and run:

    python3 _src/build.py .

`styles.css` and `site.js` in the repo root are edited directly. After editing either file, rerun `python3 _src/build.py .` so every page links the new content hash (`/styles.css?v=…` and `/site.js?v=…`). Without that rebuild, returning visitors can keep a cached stylesheet or script that no longer matches the HTML.
