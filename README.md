# sys-metrics-collector

A lightweight Python observability agent that collects system metrics (CPU, memory, disk, network) and exposes them in Prometheus format over HTTP — or prints them directly via CLI.

Built to demonstrate cloud-native observability patterns: structured logging, Prometheus exposition format, containerized deployment, and automated tests.

---

## Features

- Real-time system telemetry via `psutil`
- Prometheus-compatible `/metrics` HTTP endpoint
- Structured JSON logs with configurable verbosity
- CLI `--once` mode for one-shot terminal output
- Dockerized — runs as a daemon or one-shot container
- 10 unit tests, all passing

---

## Quick Start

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

---

## Docker

```bash
# Build
docker build -t sys-metrics-collector .

# Run (serves on port 8000)
docker run -p 8000:8000 sys-metrics-collector

# One-shot
docker run sys-metrics-collector python main.py --once
```

---

## Example output (`--once`)

```json
{
  "cpu_percent": 12.4,
  "cpu_count_logical": 16,
  "cpu_count_physical": 8,
  "memory_total_mb": 16384.0,
  "memory_used_mb": 4821.3,
  "memory_available_mb": 11562.7,
  "memory_percent": 29.4,
  "disk_path": "/",
  "disk_total_gb": 931.5,
  "disk_used_gb": 142.3,
  "disk_free_gb": 789.2,
  "disk_percent": 15.3,
  "net_bytes_sent": 1048576,
  "net_bytes_recv": 5242880,
  "net_packets_sent": 8192,
  "net_packets_recv": 12400
}
```

---

## Prometheus metrics endpoint

When running `--serve`, metrics are available at `http://localhost:8000/metrics` in Prometheus text format:

```
# HELP cpu_percent CPU usage percent
# TYPE cpu_percent gauge
cpu_percent 12.4
# HELP memory_used_mb Memory used in MB
# TYPE memory_used_mb gauge
memory_used_mb 4821.3
...
```

This endpoint can be scraped directly by a Prometheus server.

---

## Tests

```bash
pip install pytest
pytest tests/ -v
```

```
tests/test_metrics.py::test_get_cpu_returns_expected_keys        PASSED
tests/test_metrics.py::test_get_cpu_percent_in_valid_range       PASSED
tests/test_metrics.py::test_get_memory_returns_expected_keys     PASSED
tests/test_metrics.py::test_get_memory_values_are_positive       PASSED
tests/test_metrics.py::test_get_disk_returns_expected_keys       PASSED
tests/test_metrics.py::test_get_disk_percent_in_valid_range      PASSED
tests/test_metrics.py::test_get_network_returns_expected_keys    PASSED
tests/test_metrics.py::test_get_network_values_are_non_negative  PASSED
tests/test_metrics.py::test_collect_all_merges_all_metrics       PASSED
tests/test_metrics.py::test_collect_all_returns_dict             PASSED
10 passed
```

---

## Stack

| Tool | Purpose |
|------|---------|
| Python 3.11 | Core language |
| psutil | System metric collection |
| prometheus_client | Prometheus exposition format |
| pytest | Unit testing |
| Docker | Containerized deployment |

---

## Project structure

```
sys-metrics-collector/
├── collector/
│   ├── metrics.py      # psutil metric collection
│   ├── exporter.py     # Prometheus HTTP server
│   └── logger.py       # Structured JSON logging
├── tests/
│   └── test_metrics.py # 10 unit tests
├── main.py             # CLI entrypoint
├── Dockerfile
└── requirements.txt
```
