🚀 Complete Observability System
Flask + Prometheus + Grafana + Loki + Promtail + Jaeger

This project demonstrates a full observability setup for a Python Flask application, including:

✔ Metrics (Prometheus)
✔ Dashboards (Grafana)
✔ Logs (Loki + Promtail)
✔ Tracing (Jaeger)
✔ Docker Compose Setup
✔ Single Command Deployment

📌 Project Architecture
                  ┌───────────┐
        Logs ───► │  Promtail │ ───► Loki (Log Storage)
                  └───────────┘
                       ▲
                       │
               (Container Logs)

┌───────────┐     Metrics     ┌─────────────┐
│   Flask   │ ───────────────►│ Prometheus  │
│  App.py   │                 └─────────────┘
│  (Traces) │───────────────► Jaeger
└───────────┘

             Dashboards, Metrics, Logs, Traces
                        ▼
                 ┌───────────┐
                 │  Grafana  │
                 └───────────┘

✨ Features
🔹 1. Flask Application

Exposes a /metrics endpoint for Prometheus

Emits logs to stdout (Promtail will collect)

Sends tracing spans to Jaeger

🔹 2. Prometheus

Scrapes Flask application metrics

Ships data to Grafana for visualization

🔹 3. Grafana

Central observability dashboard

Connects to:

Prometheus (metrics)

Loki (logs)

Jaeger (traces)

🔹 4. Loki + Promtail

Promtail collects container logs

Loki stores logs

Grafana displays them

🔹 5. Jaeger

End-to-end distributed tracing

Shows span timelines

Integrated into Grafana

📁 Folder Structure
complete-observability/
│── app.py
│── requirements.txt
│── Dockerfile
│── docker-compose.yml
│── prometheus.yml
│── loki-config.yml
│── promtail-config.yml
│── README.md

🐳 Docker Compose Setup
▶️ Start the full stack
docker compose up -d --build

⛔ Stop everything:
docker compose down

🌐 Access the Services
Service	URL
Flask App	http://localhost:5000

Prometheus	http://localhost:9090

Grafana	http://localhost:3000

Jaeger	http://localhost:16686

Loki API	http://localhost:3100
📊 Grafana Data Sources to Add

1️⃣ Prometheus

http://prometheus:9090


2️⃣ Loki

http://loki:3100


3️⃣ Jaeger

http://jaeger:16686

🧪 Test Metrics
Hit the app:
curl http://localhost:5000/


Then check Prometheus:

request_count_total
