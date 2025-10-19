from datetime import datetime
from flask import Flask, render_template, request, redirect
import requests
import os

app = Flask(__name__)

BIN_ID = "68f57617d0ea881f40ad1264"           # from JSONBin
API_KEY = "$2a$10$7VartHrmAaDs.MS0K5Ub4O58caKrsgH/3Eq48ByH7HiItrco8VrKG"      # from JSONBin
JSONBIN_URL = f"https://api.jsonbin.io/v3/b/68f57617d0ea881f40ad1264"

HEADERS = {
    "X-Master-Key": API_KEY,
    "Content-Type": "application/json"
}

def load_comments():
    response = requests.get(JSONBIN_URL, headers=HEADERS)
    if response.status_code == 200:
        data = response.json()
        return data['record']
    return []

def save_comments(comments):
    payload = {"record": comments}
    response = requests.put(JSONBIN_URL, headers=HEADERS, json=comments)
    return response.status_code == 200

@app.route("/", methods=["GET", "POST"])
def forum():
    comments = load_comments()
    if request.method == "POST":
        name = request.form.get("name", "Anonymous")
        comment = request.form.get("comment", "")
        if comment.strip():  # only save non-empty comments
            timestamp = str(datetime.now())
            comments.append({"name": name, "comment": comment, "timestamp": timestamp})
            save_comments(comments)
        return redirect("/")
    return render_template("forum.html", comments=comments)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
