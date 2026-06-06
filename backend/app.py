from flask import Flask, jsonify, request, Response
import os
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Prometheus metrics
REQUEST_COUNTER = Counter('app_request_count', 'Total Request Count', ['endpoint', 'method'])


@app.route('/')
def root():
    REQUEST_COUNTER.labels(endpoint='root', method=request.method).inc()
    return jsonify({"service": "backend", "status": "ok", "env": os.environ.get('APP_ENV', 'dev')})


@app.route('/api/status')
def status():
    REQUEST_COUNTER.labels(endpoint='status', method=request.method).inc()
    return jsonify({"service": "backend", "status": "ok"})


@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
