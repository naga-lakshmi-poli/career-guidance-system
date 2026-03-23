from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ---------- LOGIN ----------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "1234":
            return redirect(url_for("student_form"))
        else:
            return "<h3>Login Failed ❌</h3>"

    return render_template("login.html")

# ---------- STUDENT FORM ----------
@app.route("/student", methods=["GET", "POST"])
def student_form():
    if request.method == "POST":

        stream = request.form.get("stream")
        subject = request.form.get("subject")
        skill = request.form.get("skill")
        interest = request.form.get("interest")
        personality = request.form.get("personality")

        # ---------- PERFECT RULES ----------

        # Technology
        if stream == "MPC" and skill == "Coding" and interest == "Technology":
            career = "Software Engineer"

        elif stream == "MPC" and skill == "Analytical":
            career = "AI Engineer"

        elif stream == "MPC" and skill == "Coding" and personality == "Ambivert":
            career = "Data Scientist"

        # Medical
        elif stream == "BiPC" and subject == "Biology" and interest == "Healthcare":
            career = "Doctor"

        elif stream == "BiPC" and skill == "Analytical":
            career = "Pharmacist"

        elif stream == "BiPC" and skill == "Communication":
            career = "Nurse"

        # Business
        elif stream == "MEC" and subject == "Economics":
            career = "Business Analyst"

        elif stream == "MEC" and skill == "Communication":
            career = "Financial Advisor"

        # Commerce
        elif stream == "CEC" and subject == "Commerce":
            career = "Accountant"

        elif stream == "CEC" and skill == "Communication":
            career = "Marketing Manager"

        # Arts
        elif stream == "Arts" and interest == "Media" and personality == "Extrovert":
            career = "Journalist"

        elif stream == "Arts":
            career = "Content Writer"

        # Default
        else:
            career = "Career Not Found"

        return render_template("result.html", career=career)

    return render_template("student_form.html")

# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)