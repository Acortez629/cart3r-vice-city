from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/manifest.webmanifest")
def manifest():
    return send_from_directory("static", "manifest.webmanifest",
                               mimetype="application/manifest+json")

@app.get("/sw.js")
def service_worker():
    response = send_from_directory("static", "sw.js",
                                   mimetype="application/javascript")
    response.headers["Service-Worker-Allowed"] = "/"
    response.headers["Cache-Control"] = "no-cache"
    return response

if __name__ == "__main__":
    # For local testing only. Use a production WSGI server when deploying.
    app.run(host="0.0.0.0", port=5000, debug=False)
