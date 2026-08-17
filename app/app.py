from flask import Flask
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

REQUEST_COUNT = Counter("http_requests_total", "Total HTTP requests", ["endpoint"])
REQUEST_LATENCY = Counter("http_request_latency_seconds_total", "Total latency seconds", ["endpoint"])

_leak = []  # never cleared

@app.route("/health")
def health():
    return "ok"

@app.route("/fast")
def fast():
    start = time.time()
    REQUEST_COUNT.labels(endpoint="/fast").inc()
    REQUEST_LATENCY.labels(endpoint="/fast").inc(time.time() - start)
    return "fast ok"

@app.route("/slow")
def slow():
    start = time.time()
    _leak.append("x" * 1024 * 1024)  # ~1MB retained per call
    time.sleep(2)
    REQUEST_COUNT.labels(endpoint="/slow").inc()
    REQUEST_LATENCY.labels(endpoint="/slow").inc(time.time() - start)
    return "slow ok"

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
