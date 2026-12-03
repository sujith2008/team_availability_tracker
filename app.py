from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

DATABASE = "team.db"


# Database connection
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database and sample users
def create_database():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS team (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER DEFAULT 1
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM team")

    if cursor.fetchone()[0] == 0:
        users = [
            ("Alex Rivers", "Senior Developer", 1),
            ("Samantha Chen", "UX Designer", 0),
            ("Jordan Taylor", "Project Manager", 1),
            ("Maria Garcia", "Marketing Lead", 1),
            ("David Wilson", "Software Engineer", 0)
        ]

        cursor.executemany(
            "INSERT INTO team (name, role, available) VALUES (?, ?, ?)",
            users
        )

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Get all team members
@app.route("/api/team")
def get_team():
    conn = get_db()

    members = conn.execute(
        "SELECT * FROM team ORDER BY id"
    ).fetchall()

    conn.close()

    return jsonify([dict(member) for member in members])


# Update availability
@app.route("/api/team/<int:user_id>", methods=["POST"])
def update_availability(user_id):
    data = request.get_json()

    available = data.get("available")

    if type(available) is not bool:
        return jsonify({"error": "Invalid availability value"}), 400

    conn = get_db()

    cursor = conn.execute(
        "UPDATE team SET available = ? WHERE id = ?",
        (int(available), user_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "message": "Availability updated successfully",
        "available": available
    })


if __name__ == "__main__":
    create_database()
    app.run(debug=True)