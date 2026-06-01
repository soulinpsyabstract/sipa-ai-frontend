from flask import Flask, jsonify, send_from_directory
import os, datetime

app = Flask(__name__, static_folder="static")


@app.route("/")
def index():
    return jsonify({
        "service": "SIPA AI Frontend",
        "status": "ok",
        "ts": str(datetime.datetime.utcnow())
    })


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
