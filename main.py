from flask import Flask, request, redirect, render_template_string
import datetime
import sqlite3
import threading
import os

edupy = Flask(__name__)
DB_FILE = "edupy.db"

def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT,
                board TEXT,
                class TEXT,
                subject TEXT,
                lecture TEXT,
                timestamp TEXT
            )
        ''')
video_links = {
    "MHTCET": {
        "Class 11": {
            "Physics": {
                "1": "",
                "2": "https://www.youtube.com/watch?v=oN4N_bu554I",
                "3": "https://www.youtube.com/watch?v=EWZ8vQ__sYA",
                "4": "https://www.youtube.com/watch?v=z9OAJcdB6u4",
                "5": "https://www.youtube.com/watch?v=qJhktR5Xjks",
                "6": "",
                "7": ""
            },
            "Chemistry": {
                "1": "https://youtube.com/live/I1bovupusS4",
                "2": "https://youtube.com/live/E5peZIrV10Q",
                "3": "https://youtube.com/live/vdfaBEfX_EE"
            },
            "Maths": {
                "1": "http://www.youtube.com/live/9Da3dEpi0ZE",
                "2": "http://www.youtube.com/live/aKFFv1MkKm0",
                "3": "http://www.youtube.com/live/lQ5HrVPKEbU"
            }
        },
        "Class 12": {
            "Physics": {
                "1": "https://www.youtube.com/watch?v=BWN-mKDdy_U",
                "2": "https://www.youtube.com/watch?v=hxyKtUC-zYA",
                "3": "https://www.youtube.com/watch?v=UzakA9qAZ74",
                "4": "https://www.youtube.com/watch?v=oM0kT2FK-jA",
                "5": "",
                "6": ""
            },
            "Chemistry": {
                "1": "https://example.com/mhtcet12-chem-1",
                "2": "https://example.com/mhtcet12-chem-2",
                "3": "https://example.com/mhtcet12-chem-3",
                "4": "https://example.com/mhtcet12-chem-4",
                "5": "https://example.com/mhtcet12-chem-5",
                "6": "https://example.com/mhtcet12-chem-6",
                "7": "https://example.com/mhtcet12-chem-7",
                "8": "https://example.com/mhtcet12-chem-8"
            },
            "Maths": {
                "1": "https://example.com/mhtcet12-maths-1",
                "2": "https://example.com/mhtcet12-maths-2",
                "3": "https://example.com/mhtcet12-maths-3",
                "4": "https://example.com/mhtcet12-maths-4",
                "5": "https://example.com/mhtcet12-maths-5",
                "6": "https://example.com/mhtcet12-maths-6",
                "7": "https://example.com/mhtcet12-maths-7",
                "8": "https://example.com/mhtcet12-maths-8"
            }
        }
    },
    "JEE": {
        "Class 11": {
            "Physics": {
                "1": "https://example.com/jee11-phy-1",
                "2": "https://example.com/jee11-phy-2",
                "3": "https://example.com/jee11-phy-3",
                "4": "https://example.com/jee11-phy-4",
                "5": "https://example.com/jee11-phy-5",
                "6": "https://example.com/jee11-phy-6",
                "7": "https://example.com/jee11-phy-7",
                "8": "https://example.com/jee11-phy-8"
            },
            "Chemistry": {
                "1": "https://example.com/jee11-chem-1",
                "2": "https://example.com/jee11-chem-2",
                "3": "https://example.com/jee11-chem-3",
                "4": "https://example.com/jee11-chem-4",
                "5": "https://example.com/jee11-chem-5",
                "6": "https://example.com/jee11-chem-6",
                "7": "https://example.com/jee11-chem-7",
                "8": "https://example.com/jee11-chem-8"
            },
            "Maths": {
                "1": "https://example.com/jee11-maths-1",
                "2": "https://example.com/jee11-maths-2",
                "3": "https://example.com/jee11-maths-3",
                "4": "https://example.com/jee11-maths-4",
                "5": "https://example.com/jee11-maths-5",
                "6": "https://example.com/jee11-maths-6",
                "7": "https://example.com/jee11-maths-7",
                "8": "https://example.com/jee11-maths-8"
            }
        },
        "Class 12": {
            "Physics": {
                "1": "https://example.com/jee12-phy-1",
                "2": "https://example.com/jee12-phy-2",
                "3": "https://example.com/jee12-phy-3",
                "4": "https://example.com/jee12-phy-4",
                "5": "https://example.com/jee12-phy-5",
                "6": "https://example.com/jee12-phy-6",
                "7": "https://example.com/jee12-phy-7",
                "8": "https://example.com/jee12-phy-8"
            },
            "Chemistry": {
                "1": "https://example.com/jee12-chem-1",
                "2": "https://example.com/jee12-chem-2",
                "3": "https://example.com/jee12-chem-3",
                "4": "https://example.com/jee12-chem-4",
                "5": "https://example.com/jee12-chem-5",
                "6": "https://example.com/jee12-chem-6",
                "7": "https://example.com/jee12-chem-7",
                "8": "https://example.com/jee12-chem-8"
            },
            "Maths": {
                "1": "https://example.com/jee12-maths-1",
                "2": "https://example.com/jee12-maths-2",
                "3": "https://example.com/jee12-maths-3",
                "4": "https://example.com/jee12-maths-4",
                "5": "https://example.com/jee12-maths-5",
                "6": "https://example.com/jee12-maths-6",
                "7": "https://example.com/jee12-maths-7",
                "8": "https://example.com/jee12-maths-8"
            }
        }
    },
    "NEET": {
        "Class 11": {
            "Physics": {
                "1": "https://example.com/neet11-phy-1",
                "2": "https://example.com/neet11-phy-2",
                "3": "https://example.com/neet11-phy-3",
                "4": "https://example.com/neet11-phy-4",
                "5": "https://example.com/neet11-phy-5",
                "6": "https://example.com/neet11-phy-6",
                "7": "https://example.com/neet11-phy-7",
                "8": "https://example.com/neet11-phy-8"
            },
            "Chemistry": {
                "1": "https://example.com/neet11-chem-1",
                "2": "https://example.com/neet11-chem-2",
                "3": "https://example.com/neet11-chem-3",
                "4": "https://example.com/neet11-chem-4",
                "5": "https://example.com/neet11-chem-5",
                "6": "https://example.com/neet11-chem-6",
                "7": "https://example.com/neet11-chem-7",
                "8": "https://example.com/neet11-chem-8"
            },
            "Biology": {
                "1": "https://example.com/neet11-bio-1",
                "2": "https://example.com/neet11-bio-2",
                "3": "https://example.com/neet11-bio-3",
                "4": "https://example.com/neet11-bio-4",
                "5": "https://example.com/neet11-bio-5",
                "6": "https://example.com/neet11-bio-6",
                "7": "https://example.com/neet11-bio-7",
                "8": "https://example.com/neet11-bio-8"
            }
        },
        "Class 12": {
            "Physics": {
                "1": "https://example.com/neet12-phy-1",
                "2": "https://example.com/neet12-phy-2",
                "3": "https://example.com/neet12-phy-3",
                "4": "https://example.com/neet12-phy-4",
                "5": "https://example.com/neet12-phy-5",
                "6": "https://example.com/neet12-phy-6",
                "7": "https://example.com/neet12-phy-7",
                "8": "https://example.com/neet12-phy-8"
            },
            "Chemistry": {
                "1": "https://example.com/neet12-chem-1",
                "2": "https://example.com/neet12-chem-2",
                "3": "https://example.com/neet12-chem-3",
                "4": "https://example.com/neet12-chem-4",
                "5": "https://example.com/neet12-chem-5",
                "6": "https://example.com/neet12-chem-6",
                "7": "https://example.com/neet12-chem-7",
                "8": "https://example.com/neet12-chem-8"
            },
            "Biology": {
                "1": "https://example.com/neet12-bio-1",
                "2": "https://example.com/neet12-bio-2",
                "3": "https://example.com/neet12-bio-3",
                "4": "https://example.com/neet12-bio-4",
                "5": "https://example.com/neet12-bio-5",
                "6": "https://example.com/neet12-bio-6",
                "7": "https://example.com/neet12-bio-7",
                "8": "https://example.com/neet12-bio-8"
            }
        }
    }
}
@edupy.route("/")
def home():
    return render_template_string('''
    <html><head><title>EduPy Home</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
    body { font-family: 'Segoe UI', sans-serif; background: #f0fff0; padding: 20px; }
    label, input, select, button { font-size: 18px; margin: 10px 0; display: block; width: 100%; max-width: 400px; }
    button { background: #4CAF50; color: white; border: none; padding: 10px; border-radius: 8px; }
    </style></head><body>
    <h2>🎓 Welcome to EduPy</h2>
    <form action="/dashboard" method="get">
        <label for="name">Enter Your Name:</label>
        <input type="text" name="name" required>
        <label for="exam">Select Exam:</label>
        <select name="exam" required>
            <option value="MHTCET">MHTCET</option>
            <option value="JEE">JEE</option>
            <option value="NEET">NEET</option>
        </select>
        <button type="submit">Go to Dashboard</button>
    </form>
    </body></html>
    ''')

@edupy.route("/dashboard")
def dashboard():
    name = request.args.get("name")
    exam = request.args.get("exam")
    classes = video_links.get(exam, {}).keys()
    return render_template_string('''
    <html><head><title>Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
    body { font-family: 'Comic Sans MS', cursive; background: #fff9e3; padding: 20px; }
    label, select, input, button { font-size: 18px; margin: 10px 0; display: block; width: 100%; max-width: 400px; }
    button { background: #90ee90; border: none; padding: 10px; border-radius: 8px; }
    </style></head><body>
    <h2>📚 Welcome, {{ name }}</h2>
    <form method="post" action="/watch">
        <input type="hidden" name="name" value="{{ name }}">
        <input type="hidden" name="exam" value="{{ exam }}">
        <label for="cls">Select Class:</label>
        <select name="cls" id="cls" required>
            {% for c in classes %}
            <option value="{{ c }}">{{ c }}</option>
            {% endfor %}
        </select>
        <label for="subject">Subject:</label>
        <select name="subject" id="subject" required></select>
        <label for="lecture">Lecture Number:</label>
        <select name="lecture" id="lecture" required></select>
        <button type="submit">▶️ Watch</button>
    </form>
    <br><a href="/progress?name={{ name }}">📄 View Progress</a>
    <br><button onclick="history.back()">🔙 Go Back</button>
    <script>
    const videoLinks = {{ video_links|tojson }};
    const clsSelect = document.getElementById("cls");
    const subjectSelect = document.getElementById("subject");
    const lectureSelect = document.getElementById("lecture");

    function updateSubjects() {
        const exam = "{{ exam }}";
        const cls = clsSelect.value;
        const subjects = Object.keys(videoLinks[exam][cls]);
        subjectSelect.innerHTML = "";
        subjects.forEach(sub => {
            const opt = document.createElement("option");
            opt.value = sub;
            opt.textContent = sub;
            subjectSelect.appendChild(opt);
        });
        updateLectures();
    }

    function updateLectures() {
        const exam = "{{ exam }}";
        const cls = clsSelect.value;
        const subject = subjectSelect.value;
        const lectures = Object.keys(videoLinks[exam][cls][subject] || {});
        lectureSelect.innerHTML = "";
        lectures.forEach(lec => {
            const opt = document.createElement("option");
            opt.value = lec;
            opt.textContent = "Lecture " + lec;
            lectureSelect.appendChild(opt);
        });
    }

    clsSelect.addEventListener("change", updateSubjects);
    subjectSelect.addEventListener("change", updateLectures);
    updateSubjects();
    </script>
    </body></html>
    ''', name=name, exam=exam, classes=classes, video_links=video_links)
@edupy.route("/watch", methods=["POST"])
def watch():
    name = request.form["name"]
    exam = request.form["exam"]
    cls = request.form["cls"]
    subject = request.form["subject"]
    lecture = request.form["lecture"]

    url = video_links.get(exam, {}).get(cls, {}).get(subject, {}).get(lecture)

    if url:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with sqlite3.connect(DB_FILE) as conn:
            conn.execute(
                "INSERT INTO progress (student_name, board, class, subject, lecture, timestamp) VALUES (?, ?, ?, ?, ?, ?)",
                (name, exam, cls, subject, lecture, timestamp)
            )
        return redirect(url)

    if exam in ["JEE", "NEET"]:
        return "<h3>🚧 This section is under construction. Please check back soon!</h3><br><button onclick='history.back()'>🔙 Go Back</button>"

    return "<h3>❌ Video not found. Please check your selection.</h3><br><button onclick='history.back()'>🔙 Go Back</button>"

@edupy.route("/progress")
def progress():
    name = request.args.get("name")
    with sqlite3.connect(DB_FILE) as conn:
        rows = conn.execute(
            "SELECT board, class, subject, lecture, timestamp FROM progress WHERE student_name = ? ORDER BY timestamp DESC",
            (name,)
        ).fetchall()
    return render_template_string('''
    <html><head><title>Your Progress</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
    body { font-family: 'Comic Sans MS', cursive; background: #f0f8ff; padding: 20px; }
    table { border-collapse: collapse; width: 100%; max-width: 800px; }
    th, td { border: 1px solid #ccc; padding: 8px; text-align: center; }
    th { background-color: #add8e6; }
    </style></head><body>
    <h2>📄 Progress for {{ name }}</h2>
    <table>
        <tr><th>Exam</th><th>Class</th><th>Subject</th><th>Lecture</th><th>Time</th></tr>
        {% for r in rows %}<tr>{% for c in r %}<td>{{ c }}</td>{% endfor %}</tr>{% endfor %}
    </table>
    <br><button onclick="history.back()">🔙 Go Back</button>
    </body></html>
    ''', name=name, rows=rows)

@edupy.route("/teacher")
def teacher():
    with sqlite3.connect(DB_FILE) as conn:
        rows = conn.execute(
            "SELECT student_name, board, class, subject, lecture, timestamp FROM progress ORDER BY timestamp DESC"
        ).fetchall()
    return render_template_string('''
    <html><head><title>Teacher Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
    body { font-family: 'Segoe UI', sans-serif; background: #f9f9f9; padding: 20px; }
    table { border-collapse: collapse; width: 100%; max-width: 1000px; }
    th, td { border: 1px solid #ccc; padding: 8px; text-align: center; }
    th { background-color: #f0c674; }
    </style></head><body>
    <h2>🏫 Student Progress</h2>
    <table>
        <tr><th>Name</th><th>Exam</th><th>Class</th><th>Subject</th><th>Lecture</th><th>Time</th></tr>
        {% for r in rows %}<tr>{% for c in r %}<td>{{ c }}</td>{% endfor %}</tr>{% endfor %}
    </table>
    <br><button onclick="history.back()">🔙 Go Back</button>
    </body></html>
    ''', rows=rows)

if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))
    edupy.run(host="0.0.0.0", port=port)
