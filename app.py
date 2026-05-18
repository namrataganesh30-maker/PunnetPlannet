# from flask import Flask, render_template, request
# from bloodtype import calculate_blood
# from earlobe import calculate_earlobe
# from widowspeak import calculate_widowspeak
# from tongue import calculate_tongue
#
# app = Flask(__name__)
#
# @app.route("/distribution")
# def distribution():
#     return render_template("distribution.html")
#
# @app.route("/")
# def home():
#     return render_template("blood.html")
#
# @app.route("/blood", methods=["GET", "POST"])
# def blood():
#     probabilities = None
#
#     if request.method == "POST":
#         probabilities = calculate_blood(
#             request.form["p1_abo"],
#             request.form["p1_rh"],
#             request.form["p2_abo"],
#             request.form["p2_rh"]
#         )
#
#     return render_template("blood.html", probabilities=probabilities)
#
#
# @app.route("/earlobe", methods=["GET", "POST"])
# def earlobe():
#     probabilities = None
#
#     if request.method == "POST":
#         probabilities = calculate_earlobe(
#             request.form["parent1"],
#             request.form["parent2"]
#         )
#
#     return render_template("earlobe.html", probabilities=probabilities)
#
# @app.route("/widowspeak", methods=["GET", "POST"])
# def widowspeak():
#     probabilities = None
#
#     if request.method == "POST":
#         probabilities = calculate_widowspeak(
#             request.form["parent1"],
#             request.form["parent2"]
#         )
#
#     return render_template("widowspeak.html", probabilities=probabilities)
#
# @app.route("/tongue", methods=["GET", "POST"])
# def tongue():
#     probabilities = None
#
#     if request.method == "POST":
#         probabilities = calculate_tongue(
#             request.form["parent1"],
#             request.form["parent2"]
#         )
#
#     return render_template("tongue.html", probabilities=probabilities)
#
# if __name__ == "__main__":
#     app.run(debug=True, port=8000)

from flask import Flask, render_template, request
from bloodtype import calculate_blood
from earlobe import calculate_earlobe
from widowspeak import calculate_widowspeak
from tongue import calculate_tongue

app = Flask(__name__)
@app.route("/", methods=["GET", "POST"])
def home():
    return render_template("home.html")
@app.route("/information", methods=["GET", "POST"])
def information():
    return render_template("information.html")
@app.route("/blood", methods=["GET", "POST"])
def bloodType():
    # Blood Type calculator
    blood_probabilities = None
    p1_abo = None
    p1_rh = None
    p2_abo = None
    p2_rh = None
    if request.method == "POST" and "p1_abo" in request.form:
        p1_abo = request.form["p1_abo"]
        p1_rh = request.form["p1_rh"]
        p2_abo = request.form["p2_abo"]
        p2_rh = request.form["p2_rh"]
        blood_probabilities = calculate_blood(
            request.form["p1_abo"],
            request.form["p1_rh"],
            request.form["p2_abo"],
            request.form["p2_rh"]
        )

    # You can also add distribution data here if needed
    # For example, loading CSV or pre-calculated stats

    return render_template("combined.html", probabilities=blood_probabilities, p1_abo = p1_abo, p1_rh = p1_rh, p2_abo = p2_abo, p2_rh = p2_rh)


# Keep other trait routes the same
@app.route("/earlobe", methods=["GET", "POST"])
def earlobe():
    probabilities = None
    parent1 = None
    parent2 = None
    if request.method == "POST":
        parent1 = request.form["parent1"]
        parent2 = request.form["parent2"]
        probabilities = calculate_earlobe(
            request.form["parent1"],
            request.form["parent2"]
        )
    return render_template("earlobe.html", probabilities=probabilities, parent1=parent1, parent2=parent2)


@app.route("/widowspeak", methods=["GET", "POST"])
def widowspeak():
    probabilities = None
    parent1 = None
    parent2 = None
    if request.method == "POST":
        parent1 = request.form["parent1"]
        parent2 = request.form["parent2"]
        probabilities = calculate_widowspeak(
            request.form["parent1"],
            request.form["parent2"]
        )
    return render_template("widowspeak.html", probabilities=probabilities, parent1=parent1, parent2=parent2)


@app.route("/tongue", methods=["GET", "POST"])
def tongue():
    probabilities = None
    parent1 = None
    parent2 = None
    if request.method == "POST":
        parent1 = request.form["parent1"]
        parent2 = request.form["parent2"]
        probabilities = calculate_tongue(
            request.form["parent1"],
            request.form["parent2"]
        )
    return render_template("tongue.html", probabilities=probabilities, parent1=parent1, parent2=parent2)


if __name__ == "__main__":
    app.run(debug=True, port=8000)