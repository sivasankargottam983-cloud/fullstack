from flask import Flask, render_template, request, redirect, url_for
from repository.student_repository import insert_student, get_all_students

app = Flask(__name__)

# Home page → registration form
@app.route("/")
def home_page():
    return render_template("register.html")


# Handle form submission
@app.route("/register", methods=["POST"])
def register_student():
    name = request.form.get("name")
    email = request.form.get("email")
    dob = request.form.get("dob")
    department = request.form.get("department")
    phone = request.form.get("phone")

    insert_student(name, email, dob, department, phone)
    return redirect(url_for("students_page"))


# Show all students
@app.route("/students")
def students_page():
    students = get_all_students()
    return render_template("students.html", students=students)


# Run server
if __name__ == "__main__":
    app.run(debug=True)