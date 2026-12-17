import io

import pytest
from docx import Document
from reportlab.pdfgen.canvas import Canvas

from app import app
from matcher import find_keywords, parse_keywords, read_resume


def make_docx(text, cell=""):
    document = Document()
    document.add_paragraph(text)
    document.add_table(1, 1).cell(0, 0).text = cell
    file = io.BytesIO()
    document.save(file)
    return file.getvalue()


def make_pdf(text):
    file = io.BytesIO()
    canvas = Canvas(file)
    canvas.drawString(50, 700, text)
    canvas.save()
    return file.getvalue()


@pytest.fixture
def send():
    def post(keywords, *resumes):
        files = [(io.BytesIO(content), name) for name, content in resumes]
        return app.test_client().post("/", data={"keywords": keywords, "resumes": files})

    return post


def test_keywords_are_cleaned():
    assert parse_keywords(" Python, sql ,, python,  project   management ") == ["Python", "sql", "project management"]


@pytest.mark.parametrize(("text", "keyword", "expected"), [
    ("Built tools in PYTHON.", "python", True),
    ("JavaScript developer", "Java", False),
    ("C++ and C# work", "C++", True),
    ("C++ and C# work", "C#", True),
    ("C++ and C# work", "C", False),
    ("project\nmanagement", "project management", True),
    ("plain text", ".*", False),
])
def test_whole_word_matching(text, keyword, expected):
    assert bool(find_keywords(text, [keyword])) is expected


def test_reads_word_paragraphs_and_tables():
    text = read_resume("a.docx", make_docx("Python", cell="Docker"))
    assert "Python" in text and "Docker" in text


def test_best_match_comes_first(send):
    page = send("Python, SQL", ("low.docx", make_docx("Cooking")), ("high.pdf", make_pdf("Python and SQL"))).get_data(as_text=True)
    assert page.index("high.pdf") < page.index("low.docx")
    assert "100%" in page


def test_bad_files_are_reported_beside_good_ones(send):
    response = send("Python", ("good.docx", make_docx("Python")), ("broken.pdf", b"not a pdf"), ("photo.png", b"x"), ("blank.pdf", make_pdf("")))
    page = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "100%" in page
    assert "damaged or locked" in page
    assert "Only PDF and DOCX" in page
    assert "No text found" in page


def test_missing_answers_are_explained(send):
    assert b"at least one keyword" in send(" , ", ("a.docx", make_docx("x"))).data
    assert b"at least one resume" in send("Python").data


def test_file_names_are_escaped(send):
    assert b"<script>" not in send("Python", ("<script>.docx", make_docx("Python"))).data
