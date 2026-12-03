import os
import sqlite3
from flask import Flask, render_template, jsonify

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "instance", "coffee.db")

COFFEES = [
    (1, "Espresso", "Strong and bold Italian coffee", "☕"),
    (2, "Cappuccino", "Rich espresso with steamed milk foam", "🥛"),
    (3, "Latte", "Smooth coffee with creamy milk", "🧋"),
    (4, "Mocha", "Delicious chocolate and coffee combination", "🍫"),
    (5, "Americano", "Classic espresso with hot water", "☕"),
    (6, "Cold Brew", "Refreshing slow-steeped cold coffee", "🧊")
]


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS coffees (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                description TEXT NOT NULL,
                emoji TEXT NOT NULL,
                votes INTEGER NOT NULL DEFAULT 0
            )
        """)

        for coffee in COFFEES:
            connection.execute("""
                INSERT OR IGNORE INTO coffees
                (id, name, description, emoji, votes)
                VALUES (?, ?, ?, ?, 0)
            """, coffee)


def get_coffees():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM coffees ORDER BY id"
        ).fetchall()


@app.route("/")
def home():
    return render_template("index.html", coffees=get_coffees())


@app.route("/api/coffees")
def coffee_list():
    coffees = [dict(coffee) for coffee in get_coffees()]
    return jsonify(coffees)


@app.route("/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    with get_connection() as connection:
        cursor = connection.execute("""
            UPDATE coffees
            SET votes = votes + 1
            WHERE id = ?
        """, (coffee_id,))

        if cursor.rowcount == 0:
            return jsonify({
                "success": False,
                "message": "Coffee item not found"
            }), 404

        coffee = connection.execute(
            "SELECT * FROM coffees WHERE id = ?",
            (coffee_id,)
        ).fetchone()

    return jsonify({
        "success": True,
        "message": "Vote recorded successfully!",
        "coffee": dict(coffee)
    })


if __name__ == "__main__":
    initialize_database()
    print("Coffee Rating Application is running!")
    app.run(debug=True)
