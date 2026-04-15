from flask import Flask, render_template, request

app = Flask(__name__)

def check_password_strength(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter (A-Z)")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter (a-z)")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add at least one number (0-9)")

    if any(c in "!@#$%^&*()_+-=[]{}|;':\",./<>?" for c in password):
        score += 1
    else:
        suggestions.append("Add at least one special character (!@#$...)")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions

@app.route("/", methods=["GET", "POST"])
def index():
    strength = None
    suggestions = []
    password = ""

    if request.method == "POST":
        password = request.form["password"]
        strength, suggestions = check_password_strength(password)

    return render_template("index.html", strength=strength, suggestions=suggestions, password=password)

if __name__ == "__main__":
    app.run(debug=True)
