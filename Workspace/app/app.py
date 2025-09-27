from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "OrionisBetelgeuse" 

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "NikoStasyszyn",
    "database": "Classroom",
}


def get_db_connection():
    return mysql.connector.connect(**db_config)


@app.route("/")
def index():
    user_name = session.get("user_name")
    return render_template("index.html", user_name=user_name)


@app.route("/add_subject")
def add_subject():
    return render_template("add_subject.html")


@app.route("/signup")
def signup():
    return render_template("signup.html")


@app.route("/student_signup", methods=["GET", "POST"])
def student_signup():
    if request.method == "POST":
        dni = request.form["dni"]
        email = request.form["email"]
        password = request.form["password"]
        name = request.form["name"]
        last_name = request.form["last_name"]
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Students (dni, email, password, name, last_name) VALUES (%s, %s, %s, %s, %s)",
            (dni, email, password, name, last_name),
        )
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for("student_login"))
    return render_template("student_signup.html")


@app.route("/teacher_signup", methods=["GET", "POST"])
def teacher_signup():
    if request.method == "POST":
        dni = request.form["dni"]
        email = request.form["email"]
        password = request.form["password"]
        name = request.form["name"]
        last_name = request.form["last_name"]
        phone = request.form.get("phone", "")
        subject = request.form.get("subject", "")
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Teachers (dni, email, password, name, last_name, phone, subject) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (dni, email, password, name, last_name, phone, subject),
        )
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for("teacher_login"))
    return render_template("teacher_signup.html")


@app.route("/student_login", methods=["GET", "POST"])
def student_login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT name FROM Students WHERE email=%s AND password=%s",
            (email, password),
        )
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        if result:
            session["user_name"] = result[0]
            return redirect(url_for("index"))
    return render_template("student_login.html")


@app.route("/teacher_login", methods=["GET", "POST"])
def teacher_login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT name FROM Teachers WHERE email=%s AND password=%s",
            (email, password),
        )
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        if result:
            session["user_name"] = result[0]
            return redirect(url_for("index"))
    return render_template("teacher_login.html")


@app.route("/logout")
def logout():
    session.pop("user_name", None)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
