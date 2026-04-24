from flask import Flask ,jsonify
from monitor import get_stats


app=Flask(__name__)

@app.route("/")

def home():
    return "<h1> Syswatch is running</h1>"

@app.route("/stats")
def stats():
    data = get_stats()
    return jsonify(data)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)




