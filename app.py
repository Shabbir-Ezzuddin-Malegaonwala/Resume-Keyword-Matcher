"""Web page for the keyword matcher. Run: python app.py"""

from flask import Flask, render_template, request

from matcher import UnreadableFile, find_keywords, parse_keywords, read_resume

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024


def check_resumes(files, keywords):
    """Reads each resume in memory. Nothing is saved on the server."""
    results = []
    for file in files:
        try:
            found = find_keywords(read_resume(file.filename, file.read()), keywords)
            missing = [word for word in keywords if word not in found]
            results.append({"name": file.filename, "found": found, "missing": missing, "score": round(100 * len(found) / len(keywords))})
        except UnreadableFile as problem:
            results.append({"name": file.filename, "error": str(problem), "score": -1})
    return sorted(results, key=lambda result: -result["score"])


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return render_template("index.html")
    raw = request.form.get("keywords", "")
    keywords = parse_keywords(raw)
    files = [file for file in request.files.getlist("resumes") if file.filename]
    if not keywords or not files:
        error = "Enter at least one keyword." if not keywords else "Choose at least one resume."
        return render_template("index.html", keywords=raw, error=error), 400
    return render_template("index.html", keywords=raw, results=check_resumes(files, keywords))


@app.errorhandler(413)
def too_large(_error):
    return render_template("index.html", error="These files are too large. The limit is 25 MB in total."), 413


if __name__ == "__main__":
    app.run(port=5006)
