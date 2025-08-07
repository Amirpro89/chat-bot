from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/", methods=["GET", "POST"])
def index():
    response = ""
    if request.method == "POST":
        user_message = request.form["message"]  # ✅ اینجا تغییر دادی
        # پاسخ ساختگی
        if "سلام" in user_message:
            response = "سلام عزیز دل!"
        else:
            response = "متوجه نشدم."
    return render_template("index.html", response=response)

    if "سلام" in user_message:
        reply = "سلام دوست خوبم! چطور می‌تونم کمکت کنم؟"
    elif "خداحافظ" in user_message:
        reply = "خداحافظ! امیدوارم زود برگردی."
    else:
        reply = "من هنوز نمی‌دونم چی بگم 😅"

    return jsonify({"response": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
