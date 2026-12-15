from flask import Flask, render_template, request, redirect, url_for, jsonify, abort
import os
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

STATUSES = ["To Read", "Reading", "Completed"]


def get_db_connection():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5
    )


def initialize_database():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id SERIAL PRIMARY KEY,
                    title VARCHAR(200) NOT NULL,
                    author VARCHAR(200) NOT NULL,
                    status VARCHAR(50) NOT NULL DEFAULT 'To Read'
                )
            """)


@app.route("/")
def index():
    with get_db_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT * FROM books ORDER BY id DESC")
            books = cur.fetchall()

    return render_template("index.html", books=books)


@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        status = request.form.get("status", "To Read")

        if not title or not author or status not in STATUSES:
            abort(400, "Invalid book details")

        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO books (title, author, status) VALUES (%s, %s, %s)",
                    (title, author, status)
                )

        return redirect(url_for("index"))

    return render_template("form.html", book=None, statuses=STATUSES)


@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit_book(book_id):
    with get_db_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT * FROM books WHERE id = %s", (book_id,))
            book = cur.fetchone()

    if not book:
        abort(404)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        status = request.form.get("status", "To Read")

        if not title or not author or status not in STATUSES:
            abort(400, "Invalid book details")

        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    UPDATE books
                    SET title = %s, author = %s, status = %s
                    WHERE id = %s
                    """,
                    (title, author, status, book_id)
                )

        return redirect(url_for("index"))

    return render_template("form.html", book=book, statuses=STATUSES)


@app.route("/delete/<int:book_id>", methods=["POST"])
def delete_book(book_id):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM books WHERE id = %s", (book_id,))

    return redirect(url_for("index"))


@app.route("/health")
def health():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")

        return jsonify(status="healthy", database="connected")
    except psycopg2.Error:
        return jsonify(status="unhealthy", database="disconnected"), 503
