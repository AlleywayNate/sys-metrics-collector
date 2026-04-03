# sys-metrics-collector

A lightweight Python observability agent that collects system metrics (CPU, memory, disk, network) and exposes them in Prometheus format over HTTP, or prints them directly via CLI.

## What it does

- Collects real-time system telemetry using `psutil`
- Serves metrics at `http://localhost:8000/metrics` in Prometheus text format
- CLI `--once` mode for one-shot terminal output
- Structured JSON logging with configurable verbosity
- Dockerized for easy deployment

## Usage

```bash
# Install dependencies
pip install -r requirements.txt

# One-shot: print metrics to terminal and exit
python main.py --once

# Serve metrics over HTTP (default port 8000)
python main.py --serve

# Custom port
python main.py --serve --port 9100
```

## Example output (`--once`)

```
{
  "cpu_percent": 12.4,
  "memory_used_mb": 4821,
  "memory_total_mb": 16384,
  "memory_percent": 29.4,
  "disk_used_gb": 142.3,
  "disk_total_gb": 931.5,
  "disk_percent": 15.3,
  "net_bytes_sent": 1048576,
  "net_bytes_recv": 5242880
}
```

## Stack

- Python 3.11+
- [psutil](https://github.com/giampaolo/psutil) — system metrics
- [prometheus_client](https://github.com/prometheus/client_python) — Prometheus exposition format
- Docker — containerized deployment
