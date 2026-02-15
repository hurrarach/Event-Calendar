from flask import Flask, render_template

app = Flask(__name__)

events = [
    {"date": "2026-03-10", "title": "AI Industry Conference", "location": "Dubai"},
    {"date": "2026-03-15", "title": "Cybersecurity Summit", "location": "London"},
    {"date": "2026-04-02", "title": "Tech Innovators Expo", "location": "New York"},
    {"date": "2026-04-18", "title": "Cloud Computing Forum", "location": "Singapore"},
]

@app.route("/")
def home():
    return render_template("index.html", events=events)

if __name__ == "__main__":
    app.run(debug=True)
