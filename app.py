"""
Flask & MongoDB Atlas Assignment
---------------------------------
Task 1: JSON API route (/api) that reads data from a backend JSON file
        (data.json) and returns it as a JSON response.

Task 2: A frontend form (/) that submits data into MongoDB Atlas.
        - On success  -> redirect to /success ("Data submitted successfully")
        - On error    -> render the same form page with the error message,
                          no redirection.
"""

import os
import json
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError, ConfigurationError
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# App & config setup
# ---------------------------------------------------------------------------
load_dotenv()  # loads variables from a local .env file (not committed to git)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")

MONGO_URI = os.environ.get("MONGO_URI")
DB_NAME = os.environ.get("DB_NAME", "flask_mongo_assignment")
COLLECTION_NAME = os.environ.get("COLLECTION_NAME", "submissions")

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

# Lazily-created Mongo client so the app can still start (and /api can still
# work) even if MONGO_URI is missing / unreachable during local development.
_client = None
_collection = None


def get_collection():
    """Return the MongoDB collection, creating the connection on first use."""
    global _client, _collection
    if _collection is not None:
        return _collection

    if not MONGO_URI:
        raise ConfigurationError(
            "MONGO_URI is not set. Add it to your .env file or environment "
            "variables (see .env.example)."
        )

    _client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    # Force a round trip so connection errors surface immediately.
    _client.admin.command("ping")
    _collection = _client[DB_NAME][COLLECTION_NAME]
    return _collection


# ---------------------------------------------------------------------------
# Task 1: JSON API route
# ---------------------------------------------------------------------------
@app.route("/api", methods=["GET"])
def api():
    """Read data from data.json on the backend and return it as JSON."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            items = json.load(f)
        return jsonify({"success": True, "count": len(items), "data": items}), 200
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        return jsonify({"success": False, "error": str(exc)}), 500


# ---------------------------------------------------------------------------
# Task 2: Frontend form -> MongoDB Atlas
# ---------------------------------------------------------------------------
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", error=None, form_data={})


@app.route("/submit", methods=["POST"])
def submit():
    form_data = {
        "name": request.form.get("name", "").strip(),
        "email": request.form.get("email", "").strip(),
        "message": request.form.get("message", "").strip(),
    }

    # --- basic server-side validation -------------------------------------
    if not form_data["name"] or not form_data["email"] or not form_data["message"]:
        return render_template(
            "index.html",
            error="All fields (name, email, message) are required.",
            form_data=form_data,
        )

    if "@" not in form_data["email"]:
        return render_template(
            "index.html",
            error="Please enter a valid email address.",
            form_data=form_data,
        )

    # --- insert into MongoDB Atlas ------------------------------------------
    try:
        collection = get_collection()
        document = {**form_data, "created_at": datetime.now(timezone.utc)}
        collection.insert_one(document)
    except (PyMongoError, ConfigurationError) as exc:
        # Error -> stay on the same page, show the error, do NOT redirect.
        return render_template(
            "index.html",
            error=f"Could not save data to MongoDB Atlas: {exc}",
            form_data=form_data,
        )

    # Success -> redirect to a different page with a success message.
    return redirect(url_for("success"))


@app.route("/success", methods=["GET"])
def success():
    return render_template("success.html")

# ---------------------------------------------------------------------------
# Task 3: Backend API for To-Do items (added in master_2)
# ---------------------------------------------------------------------------
TODO_COLLECTION_NAME = os.environ.get("TODO_COLLECTION_NAME", "todo_items")

_todo_collection = None


def get_todo_collection():
    """Return the MongoDB todo_items collection."""
    global _client, _todo_collection
    if _todo_collection is not None:
        return _todo_collection

    if not MONGO_URI:
        raise ConfigurationError(
            "MONGO_URI is not set. Add it to your .env file or environment "
            "variables (see .env.example)."
        )

    if _client is None:
        _client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        _client.admin.command("ping")

    _todo_collection = _client[DB_NAME][TODO_COLLECTION_NAME]
    return _todo_collection


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    """Accept itemName and itemDescription via POST, store in MongoDB."""
    item_name = request.form.get("itemName", "").strip()
    item_description = request.form.get("itemDescription", "").strip()

    if not item_name or not item_description:
        return jsonify({
            "success": False,
            "error": "Both itemName and itemDescription are required."
        }), 400

    try:
        collection = get_todo_collection()
        document = {
            "itemName": item_name,
            "itemDescription": item_description,
            "created_at": datetime.now(timezone.utc),
        }
        result = collection.insert_one(document)
        return jsonify({
            "success": True,
            "message": "To-Do item saved successfully!",
            "insertedId": str(result.inserted_id),
        }), 201
    except (PyMongoError, ConfigurationError) as exc:
        return jsonify({
            "success": False,
            "error": f"Could not save to MongoDB: {exc}"
        }), 500


# ---------------------------------------------------------------------------
# Task 3: To-Do Page (frontend route added in master_1)
# ---------------------------------------------------------------------------
@app.route("/todo", methods=["GET"])
def todo():
    """Render the To-Do item submission form."""
    return render_template("todo.html", error=None, success=None)


if __name__ == "__main__":
    app.run(debug=True)
