import os
import socket
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    host = socket.gethostname()
    return f"Hello from OpenShift, Vaibhav! Pod: {host}"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
