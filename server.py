import os
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)
scores = []

@app.route('/submit_scores', methods=['POST'])
def submit_scores():
    data = request.json
    name = data.get("name")
    score = data.get("score")
    if name and isinstance(score, int):
        scores.append({"name": name, "score": score})
        return jsonify({"message": "Score received!"}), 200
    return jsonify({"error": "Invalid data"}), 400

@app.route('/', methods=['GET'])
def home():
    return '<h2>ברוכים הבאים למשחק</h2><p><a href="/scores">מעבר לטבלת השיאים</a></p>'

@app.route('/scores', methods=['GET'])
def score_table():
    sorted_scores = sorted(scores, key=lambda x: x["score"], reverse=True)
    html = """
    <html>
    <head>
        <title>טבלת שיאים</title>
        <style>
            body { font-family: Arial; direction: rtl; text-align: center; background-color: #f0f0f0; }
            table { margin: auto; border-collapse: collapse; width: 50%; }
            th, td { padding: 10px; border: 1px solid #ccc; }
            th { background-color: #ffd700; }
            tr:nth-child(even) { background-color: #ffffff; }
            tr:nth-child(odd) { background-color: #eeeeee; }
        </style>
    </head>
    <body>
        <h2>🎉 טבלת שיאים 🎉</h2>
        <table>
            <tr><th>שם</th><th>ניקוד</th></tr>
            {% for score in scores %}
            <tr><td>{{ score.name }}</td><td>{{ score.score }}</td></tr>
            {% endfor %}
        </table>
    </body>
    </html>
    """
    return render_template_string(html, scores=sorted_scores)

if __name__ == '__main__':
    app.run(debug=True)
