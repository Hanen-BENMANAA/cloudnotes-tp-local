# CloudNotes - API de notes (version de DÉPART, volontairement vulnérable)
import sqlite3

from flask import Flask, jsonify

app = Flask(__name__)


def get_db():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, owner TEXT, body TEXT)")
    db.executemany(
        "INSERT INTO notes (id, owner, body) VALUES (?, ?, ?)",
        [(1, "alice", "note publique"), (2, "bob", "note privee de bob")],
    )
    return db


@app.route("/notes/<nid>")
def get_note(nid):
    db = get_db()
    # DEFAUT : requête construite par concaténation -> injection SQL (TP 2)
    rows = db.execute("SELECT * FROM notes WHERE id = ?", (nid,)).fetchall()
    return jsonify([dict(r) for r in rows])


if __name__ == "__main__":
    # DEFAUT : mode debug actif en production (TP 2)
    app.run(host="0.0.0.0", port=5000)  # nosemgrep: python.flask.security.audit.app-run-param-config.avoid_app_run_with_bad_host
