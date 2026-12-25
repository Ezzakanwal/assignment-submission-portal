import os
import json
from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

DEFAULT_DATA_DIR = os.environ.get("DATA_DIR", "data")
PORT = int(os.environ.get("PORT", 5000))

app.config["DATA_DIR"] = DEFAULT_DATA_DIR


def data_file_path():
    data_dir = app.config.get("DATA_DIR", DEFAULT_DATA_DIR)
    os.makedirs(data_dir, exist_ok=True)
    return os.path.join(data_dir, "submissions.json")


def get_submissions():
    file_path = data_file_path()

    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_submissions(submissions):
    file_path = data_file_path()

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(submissions, file, indent=4, ensure_ascii=False)


def valid_url(url):
    return url.startswith("http://") or url.startswith("https://")


HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Assignment Submission Portal</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f2f5f9;
            margin: 0;
            padding: 30px;
        }

        .container {
            max-width: 750px;
            margin: auto;
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 3px 12px rgba(0,0,0,0.1);
        }

        h1 {
            text-align: center;
            color: #243b55;
        }

        label {
            display: block;
            margin-top: 15px;
            font-weight: bold;
        }

        input {
            width: 100%;
            padding: 11px;
            margin-top: 7px;
            box-sizing: border-box;
            border: 1px solid #ccc;
            border-radius: 6px;
        }

        button {
            margin-top: 20px;
            padding: 12px 20px;
            background: #2457a6;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }

        button:hover {
            background: #173d78;
        }

        .submission {
            background: #f7f9fc;
            padding: 15px;
            margin-top: 12px;
            border-left: 4px solid #2457a6;
            border-radius: 5px;
            overflow-wrap: anywhere;
        }

        .error {
            color: #b00020;
            margin-top: 12px;
        }

        a {
            color: #2457a6;
        }
    </style>
</head>

<body>
<div class="container">

    <h1>Assignment Submission Portal</h1>

    <h2>Submit Your Assignment</h2>

    {% if error %}
        <p class="error">{{ error }}</p>
    {% endif %}

    <form method="POST" action="/submit">

        <label>Student Name</label>
        <input type="text" name="student_name"
               placeholder="Enter your full name" required>

        <label>Registration Number</label>
        <input type="text" name="registration_number"
               placeholder="Enter your registration number" required>

        <label>Assignment Title</label>
        <input type="text" name="assignment_title"
               placeholder="Enter assignment title" required>

        <label>Assignment URL</label>
        <input type="url" name="assignment_url"
               placeholder="https://example.com/assignment" required>

        <button type="submit">Submit Assignment</button>

    </form>

    <hr>

    <h2>Submitted Assignments</h2>

    {% if submissions %}
        {% for item in submissions %}
            <div class="submission">

                <strong>Student Name:</strong>
                {{ item.student_name }}

                <br><br>

                <strong>Registration Number:</strong>
                {{ item.registration_number }}

                <br><br>

                <strong>Assignment Title:</strong>
                {{ item.assignment_title }}

                <br><br>

                <strong>Assignment URL:</strong>
                <a href="{{ item.assignment_url }}" target="_blank">
                    {{ item.assignment_url }}
                </a>

            </div>
        {% endfor %}
    {% else %}
        <p>No assignments submitted yet.</p>
    {% endif %}

</div>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def index():
    submissions = get_submissions()

    return render_template_string(
        HTML_PAGE,
        submissions=submissions,
        error=None
    )


@app.route("/submit", methods=["POST"])
def submit():
    student_name = request.form.get("student_name", "").strip()
    registration_number = request.form.get(
        "registration_number", ""
    ).strip()
    assignment_title = request.form.get(
        "assignment_title", ""
    ).strip()
    assignment_url = request.form.get("assignment_url", "").strip()

    if not student_name or not registration_number or not assignment_title or not assignment_url:
        return render_template_string(
            HTML_PAGE,
            submissions=get_submissions(),
            error="All four fields are required."
        ), 400

    if not valid_url(assignment_url):
        return render_template_string(
            HTML_PAGE,
            submissions=get_submissions(),
            error="Please enter a valid HTTP or HTTPS URL."
        ), 400

    submissions = get_submissions()

    submissions.append({
        "student_name": student_name,
        "registration_number": registration_number,
        "assignment_title": assignment_title,
        "assignment_url": assignment_url
    })

    save_submissions(submissions)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=PORT,
        debug=False
    )