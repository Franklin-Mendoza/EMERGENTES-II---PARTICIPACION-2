from flask import Flask, request, render_template, url_for, redirect
import sqlite3

app = Flask(__name__)


def init_database():
    con = sqlite3.connect("cardex.db")
    con.execute("""
        CREATE TABLE IF NOT EXISTS personas (
            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            telefono TEXT NOT NULL,
            fecha_nac DATE NOT NULL
        )
    """)
    con.commit()
    con.close()


init_database()


@app.route("/")
def index():
    con = sqlite3.connect("cardex.db")
    con.row_factory = sqlite3.Row
    cursor = con.cursor()
    cursor.execute("SELECT * FROM personas")
    personas = cursor.fetchall()
    con.close()
    return render_template("index.html", personas=personas)


@app.route("/create")
def create():
    return render_template("create.html")


@app.route("/save", methods=["POST"])
def save():
    nombre = request.form["nombre"]
    telefono = request.form["telefono"]
    fecha_nac = request.form["fecha_nac"]
    con = sqlite3.connect("cardex.db")
    cursor = con.cursor()
    cursor.execute("""
        INSERT INTO personas (nombre, telefono, fecha_nac)
        VALUES (?, ?, ?)
    """, (nombre, telefono, fecha_nac))
    con.commit()
    con.close()
    return redirect(url_for("index"))


@app.route("/edit/<int:id>")
def persona_edit(id):
    con = sqlite3.connect("cardex.db")
    con.row_factory = sqlite3.Row
    cursor = con.cursor()
    cursor.execute("SELECT * FROM personas WHERE id = ?", (id,))
    persona = cursor.fetchone()
    con.close()
    return render_template("edit.html", persona=persona)


@app.route("/update", methods=["POST"])
def persona_update():
    id = request.form["id"]
    nombre = request.form["nombre"]
    telefono = request.form["telefono"]
    fecha_nac = request.form["fecha_nac"]
    con = sqlite3.connect("cardex.db")
    cursor = con.cursor()
    cursor.execute("""
        UPDATE personas
        SET nombre = ?, telefono = ?, fecha_nac = ?
        WHERE id = ?
    """, (nombre, telefono, fecha_nac, id))
    con.commit()
    con.close()
    return redirect(url_for("index"))


@app.route("/delete/<int:id>")
def persona_delete(id):
    con = sqlite3.connect("cardex.db")
    cursor = con.cursor()
    cursor.execute("DELETE FROM personas WHERE id = ?", (id,))
    con.commit()
    con.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
