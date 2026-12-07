from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def index():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username.strip() != "" and password.strip() != "":
            return redirect(url_for("welcome", name=username))
        else:
            error = "Username dan password wajib diisi!"
    return render_template("login.html", error=error)

@app.route("/welcome/<name>")
def welcome(name):
    return render_template("welcome.html", name=name)

if __name__ == "__main__":
    app.run(debug=True)