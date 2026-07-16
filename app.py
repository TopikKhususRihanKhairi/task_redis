from flask import Flask
import redis

app = Flask(__name__)

r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

@app.route("/")
def home():
    return "Redis Connected!"

@app.route("/save")
def save():

    r.set("nama", "Rihan")

    return "Data berhasil disimpan"

@app.route("/get")
def get_data():

    nama = r.get("nama")

    return nama

@app.route("/delete")
def delete():

    r.delete("nama")

    return "Data dihapus"

if __name__ == "__main__":
    app.run(debug=True)