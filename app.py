from flask import Flask, Response, g
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

REQUESTS = Counter(
    "app_requests_total", "Total HTTP requests", ["method", "endpoint", "status"]
)
LATENCY = Histogram("app_request_duration_seconds", "Request duration")

@app.before_request
def start_timer():
    g.start_time = time.time()

@app.after_request
def record_metrics(response):
    if getattr(g, "start_time", None):
        LATENCY.observe(time.time() - g.start_time)
    REQUESTS.labels(request.method, request.endpoint or "unknown", response.status_code).inc()
    return response

@app.route("/")
def home():
    return {"message": "DevOps Kubernetes Platform", "status": "running"}

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

from flask import request
