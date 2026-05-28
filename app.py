from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


# =========================
# HOME PAGE
# =========================

@app.route('/')
def home():
    return render_template("index.html")


# =========================
# CHAT TUTOR
# =========================

@app.route('/chat', methods=['POST'])
def chat():

    data = request.get_json()

    question = data.get('question')

    answer = f"""
AI Tutor Response

Question:
{question}

Python is a powerful programming language used in:
- AI
- Web Development
- Automation
- Data Science
"""

    return jsonify({
        "answer": answer
    })


# =========================
# NOTES GENERATOR
# =========================

@app.route('/notes', methods=['POST'])
def notes():

    data = request.get_json()

    topic = data.get('topic')

    notes = f"""
Generated Notes on: {topic}

1. Introduction
2. Definition
3. Features
4. Advantages
5. Applications
6. Conclusion
"""

    return jsonify({
        "notes": notes
    })


# =========================
# QUIZ GENERATOR
# =========================

@app.route('/quiz', methods=['POST'])
def quiz():

    data = request.get_json()

    topic = data.get('topic')

    quiz = f"""
Quiz on: {topic}

1. What is Python?
2. Define AI.
3. What is Machine Learning?
4. Difference between HTML and CSS?
"""

    return jsonify({
        "quiz": quiz
    })


# =========================
# SUMMARY GENERATOR
# =========================

@app.route('/summary', methods=['POST'])
def summary():

    data = request.get_json()

    text = data.get('text')

    summary = f"""
Summary:

{text[:100]}

This is AI generated summary.
"""

    return jsonify({
        "summary": summary
    })


# =========================
# RUN APP
# =========================

if __name__ == "__main__":
    app.run(debug=True)