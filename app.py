from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "fsdafion1o3h2-h145pkdsamnf12039125345kdaxnfposdfnapí31r1a"

tiers = {"GOD": [], "S": [], "A": [], "B": [], "C": [], "D": []}


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "degustacao" and password == "mulheres":
            session["logged_in"] = True
        else:
            flash("Usuário ou senha incorreto.")
    return render_template("login.html")


def login_required(f):
    @wraps(f)
    def decorate_function(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorate_function


@app.route("/logout")
def logout():
    session.pop("logged_in", None)
    return redirect(url_for("login"))


@app.route("/")
def index():
    return render_template("index.html", tiers=tiers)


@app.route("/add", methods=["POST"])
def add_item():
    item = request.form.get("item")
    tier = request.form.get("tier")
    if item and tier in tiers:
        tiers[tier].append(item)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
