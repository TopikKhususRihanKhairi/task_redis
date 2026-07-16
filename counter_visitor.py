from flask import Flask
import redis

app = Flask(__name__)

r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

@app.route("/")
def index():

    visitor = r.incr("visitor_count")

    return f"""
    <h1>Visitor Counter</h1>
    <h2>{visitor}</h2>
    """

if __name__ == "__main__":
    app.run(debug=True)