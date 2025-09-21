from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Sample data - in a real app, this would be a database
lessons = {
    "level1": {
        "title": "Introduction to Python",
        "content": "Python is a high-level, interpreted programming language.",
        "quiz": [
            {"question": "What type of language is Python?", "options": ["Low-level", "High-level"], "answer": "High-level"},
            {"question": "Is Python interpreted?", "options": ["True", "False"], "answer": "True"}
        ]
    }
}

user_data = {
    "name": "Student A",
    "xp": 0,
    "badges": [],
    "level": 1,
    "weak_areas": []
}

@app.route('/')
def home():
    """Renders the main page."""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """Renders the user dashboard."""
    return render_template('dashboard.html', user=user_data)

@app.route('/get_lesson/<level_id>')
def get_lesson(level_id):
    """Returns lesson data for a specific level."""
    lesson = lessons.get(level_id)
    if not lesson:
        return jsonify({"error": "Lesson not found"}), 404
    return jsonify(lesson)

@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    """Handles quiz submission and updates user data."""
    data = request.json
    level_id = data.get('level_id')
    user_answers = data.get('answers')

    # Simple logic to check answers and award XP
    correct_answers = 0
    lesson_quiz = lessons.get(level_id, {}).get("quiz", [])
    for i, user_answer in enumerate(user_answers):
        if i < len(lesson_quiz) and user_answer == lesson_quiz[i]['answer']:
            correct_answers += 1

    # Award points based on correct answers
    xp_earned = correct_answers * 10
    user_data['xp'] += xp_earned
    
    # Simple badge logic
    if correct_answers == len(lesson_quiz):
        user_data['badges'].append("Quiz Master")

    # Update level based on XP (simplified)
    if user_data['xp'] > 50:
        user_data['level'] = 2

    return jsonify({
        "message": f"Quiz submitted! You earned {xp_earned} XP.",
        "xp": user_data['xp'],
        "badges": user_data['badges']
    })

if __name__ == '__main__':
    app.run(debug=True)