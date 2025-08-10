from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def check_password_strength(password):
    strength_points = 0
    suggestions = []

    if len(password) >= 8:
        strength_points += 1
    else:
        suggestions.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        strength_points += 1
    else:
        suggestions.append("Add uppercase letters")

    if re.search(r"[a-z]", password):
        strength_points += 1
    else:
        suggestions.append("Add lowercase letters")

    if re.search(r"[0-9]", password):
        strength_points += 1
    else:
        suggestions.append("Include numbers")

    if re.search(r"[^A-Za-z0-9]", password):
        strength_points += 1
    else:
        suggestions.append("Use special characters (e.g., @, #, $, %)")

    if strength_points <= 2:
        strength = "Weak"
    elif strength_points <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    data = request.get_json()
    password = data.get('password', '')
    strength, suggestions = check_password_strength(password)
    return jsonify({"strength": strength, "suggestions": suggestions})

if __name__ == "__main__":
    app.run(debug=True)
