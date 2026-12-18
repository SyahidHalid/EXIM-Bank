# python -m venv venv
# venv\Scripts\activate
# pip install -r requirements.txt
# python app.py
# http://127.0.0.1:5000

from flask import Flask, render_template

app = Flask(__name__)

# Portfolio projects
projects = [
    {
        "title": "SME Intelligence Hub",
        "description": (
            "A data intelligence prototype for customer "
            "profiling, analytics, and business insights."
        ),
        "technology": ["Python", "Pandas", "SQL Server", "Streamlit"],
        "status": "Prototype"
    },
    {
        "title": "Data Automation",
        "description": (
            "Python-based data processing and automation "
            "for reporting and analytics workflows."
        ),
        "technology": ["Python", "Pandas", "SQL"],
        "status": "Portfolio Concept"
    },
    {
        "title": "Interactive Analytics",
        "description": (
            "Interactive dashboards for exploring "
            "business data and visualizing insights."
        ),
        "technology": ["Python", "Power BI", "Streamlit"],
        "status": "Portfolio Concept"
    }
]


@app.route("/")
def home():
    return render_template("index.html", title="Home")


@app.route("/about")
def about():
    return render_template("about.html", title="About Me")


@app.route("/projects")
def portfolio():
    return render_template(
        "projects.html",
        title="Projects",
        projects=projects
    )


@app.route("/apps")
def apps():
    return render_template("apps.html", title="Python Apps")


if __name__ == "__main__":
    app.run(debug=True)