from flask import Flask, request, redirect
from core.database import Database
from core.table import Table

app = Flask(__name__)
db = Database()

# Create table
users = Table(
    "users",
    {"id": "INT", "name": "TEXT"},
    primary_key="id"
)
db.create_table(users)

@app.route("/")
def index():
    rows = users.select()

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Simple RDBMS Demo</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                margin: 0;
            }}

            .card {{
                background: white;
                padding: 25px;
                border-radius: 12px;
                width: 400px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.2);
            }}

            h1 {{
                text-align: center;
                color: #333;
            }}

            form {{
                display: flex;
                gap: 10px;
                margin-bottom: 20px;
            }}

            input {{
                flex: 1;
                padding: 8px;
                border-radius: 6px;
                border: 1px solid #ccc;
            }}

            button {{
                background: #667eea;
                color: white;
                border: none;
                padding: 8px 14px;
                border-radius: 6px;
                cursor: pointer;
            }}

            button:hover {{
                background: #5a67d8;
            }}

            .user {{
                background: #f4f6ff;
                padding: 8px;
                border-radius: 6px;
                margin-bottom: 8px;
                font-size: 14px;
            }}

            .footer {{
                text-align: center;
                margin-top: 15px;
                font-size: 12px;
                color: #666;
            }}
        </style>
    </head>

    <body>
        <div class="card">
            <h1>👤 Users</h1>

            <form method="post" action="/add">
                <input name="id" placeholder="ID" required>
                <input name="name" placeholder="Name" required>
                <button>Add</button>
            </form>

            {"".join([f"<div class='user'>ID: {r['id']} — {r['name']}</div>" for r in rows])}

            <div class="footer">
                Powered by <b>My Custom RDBMS</b>
            </div>
        </div>
    </body>
    </html>
    """

@app.route("/add", methods=["POST"])
def add():
    users.insert({
        "id": request.form["id"],
        "name": request.form["name"]
    })
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
