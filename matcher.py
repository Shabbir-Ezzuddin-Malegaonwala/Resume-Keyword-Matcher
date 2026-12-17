"""Finds keywords in resumes."""

import io
import re
from pathlib import Path

from docx import Document
from pypdf import PdfReader


class UnreadableFile(Exception):
    """The file has no text we can read."""


def read_resume(filename, content):
    """Returns the text of a PDF or Word file given as bytes."""
    kind = Path(filename).suffix.lower()
    try:
        if kind == ".pdf":
            text = "\n".join(page.extract_text() for page in PdfReader(io.BytesIO(content)).pages)
        elif kind == ".docx":
            document = Document(io.BytesIO(content))
            cells = [cell.text for table in document.tables for row in table.rows for cell in row.cells]
            text = "\n".join([paragraph.text for paragraph in document.paragraphs] + cells)
        else:
            raise UnreadableFile("Only PDF and DOCX files are supported.")
    except UnreadableFile:
        raise
    except Exception as error:  # Damaged files raise many different errors in both libraries.
        raise UnreadableFile("This file is damaged or locked.") from error
    if not text.strip():
        raise UnreadableFile("No text found. It may be a scanned picture.")
    return text


def parse_keywords(raw):
    """Splits a comma-separated list, dropping blanks and repeats."""
    words = {}
    for word in raw.split(","):
        word = " ".join(word.split())
        if word:
            words.setdefault(word.casefold(), word)
    return list(words.values())


def find_keywords(text, keywords):
    """Returns the keywords found as whole words, so "Java" does not match "JavaScript"."""
    text = " ".join(text.split())
    return [word for word in keywords if re.search(rf"(?<!\w){re.escape(word)}(?![\w+#])", text, re.IGNORECASE)]
