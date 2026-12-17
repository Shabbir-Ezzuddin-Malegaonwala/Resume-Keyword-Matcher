# Resume Keyword Matcher

Checks a batch of resumes for the skills you need and puts the best match first. It reads PDF and Word files.

![Screenshot](docs/screenshot.png)

- Matches whole words, so “Java” does not match “JavaScript”.
- Shows which keywords are missing from each resume.
- Reads files in memory and never saves them, because resumes hold personal details.

It cannot read scanned resumes, which are pictures without text.

## Run it

You need Python 3.13.

```bash
pip install -r requirements.txt
python app.py
```

Open http://localhost:5006.

## Tests

```bash
pip install pytest reportlab
python -m pytest
```

## Licence

MIT, © 2026 Shabbir Ezzuddin Malegaonwala.
