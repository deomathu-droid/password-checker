from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def evaluate_password(password):
    checks = {
        "length": len(password) >= 8,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "number": bool(re.search(r"\d", password)),
        "special": bool(re.search(r"[^A-Za-z0-9]", password)),
    }

    score = sum(checks.values())
    if len(password) >= 12:
        score += 1

    if not password:
        strength = "Not checked"
        level = 0
    elif score <= 2:
        strength, level = "Weak", 1
    elif score <= 3:
        strength, level = "Medium", 2
    elif score <= 4:
        strength, level = "Strong", 3
    else:
        strength, level = "Very Strong", 4

    feedback = []
    if not checks["length"]:
        feedback.append("Use at least 8 characters.")
    if not checks["uppercase"]:
        feedback.append("Add at least one uppercase letter (A–Z).")
    if not checks["lowercase"]:
        feedback.append("Add at least one lowercase letter (a–z).")
    if not checks["number"]:
        feedback.append("Include at least one number (0–9).")
    if not checks["special"]:
        feedback.append("Include a special character, such as !, @, # or $.")
    if len(password) < 12 and password:
        feedback.append("For better protection, consider using 12 or more characters.")
    if password and not feedback:
        feedback.append("Good work! Consider using a unique passphrase that you do not reuse.")

    return {
        "strength": strength,
        "level": level,
        "checks": checks,
        "feedback": feedback,
        "score": min(score, 6)
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    data = request.get_json(silent=True) or {}
    password = data.get("password", "")
    if not isinstance(password, str):
        return jsonify({"error": "Invalid password value"}), 400
    return jsonify(evaluate_password(password))

if __name__ == "__main__":
    app.run(debug=True)
