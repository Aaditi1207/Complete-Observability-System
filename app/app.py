from flask import Flask, Response
import logging
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import time
from jaeger_client import Config

app = Flask(__name__)

# Logging
logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

# Prometheus metric
REQUEST_COUNT = Counter('request_count_total', 'Total Requests Count')

# Jaeger Tracer
def init_tracer():
    config = Config(
        config={
            'sampler': {'type': 'const', 'param': 1},
            'logging': True,
        },
        service_name='observability_app'
    )
    return config.initialize_tracer()

tracer = init_tracer()


@app.route('/')
def home():
    REQUEST_COUNT.inc()
    log.info("Home endpoint accessed")

    with tracer.start_span('home_request') as span:
        span.set_tag("path", "/")
        time.sleep(0.5)

    return "Observability System Running!"


@app.route('/metrics')
def metrics():
    # IMPORTANT FIX: return correct content type
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

