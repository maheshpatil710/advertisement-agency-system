from flask import Flask, render_template
from db import get_connection

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend"
)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/test-db')
def test_db():
    try:
        conn = get_connection()
        return "Database connected successfully"
    except:
        return "Database connection failed"

app.run(debug=True)
