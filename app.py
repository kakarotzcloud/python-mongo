from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
import os

app = Flask(__name__)

# ---- Read environment variables ----
MONGO_USER = os.getenv("MONGO_USER")
MONGO_PASS = os.getenv("MONGO_PASS")
MONGO_HOST = os.getenv("MONGO_HOST", "localhost")
MONGO_DB   = os.getenv("MONGO_DB", "mydb")
MONGO_COLL = os.getenv("MONGO_COLL", "users")

# ---- Mongo Connection ----
if MONGO_USER and MONGO_PASS:
    mongo_uri = (
        f"mongodb://{MONGO_USER}:{MONGO_PASS}"
        f"@{MONGO_HOST}:27017/{MONGO_DB}?authSource=admin"
    )
else:
    mongo_uri = f"mongodb://{MONGO_HOST}:27017/{MONGO_DB}"

client = MongoClient(mongo_uri)

db = client[MONGO_DB]
collection = db[MONGO_COLL]


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        data = {
            "first_name": request.form.get("first_name"),
            "last_name": request.form.get("last_name"),
            "email": request.form.get("email")
        }
        collection.insert_one(data)
        return redirect("/")

    users = list(collection.find({}, {"_id": 0}))
    return render_template("index.html", users=users)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
