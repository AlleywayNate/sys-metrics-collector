"""
exporter.py — HTTP server that exposes metrics in Prometheus text format.
"""

import time
import threading
from prometheus_client import Gauge, start_http_server, REGISTRY, CollectorRegistry
from collector.metrics import collect_all
from collector.logger import get_logger

logger = get_logger()

# Define Prometheus gauges
GAUGES = {
    "cpu_percent":          Gauge("cpu_percent",          "CPU usage percent"),
    "memory_used_mb":       Gauge("memory_used_mb",       "Memory used in MB"),
    "memory_total_mb":      Gauge("memory_total_mb",      "Total memory in MB"),
    "memory_percent":       Gauge("memory_percent",       "Memory usage percent"),
    "disk_used_gb":         Gauge("disk_used_gb",         "Disk used in GB"),
    "disk_total_gb":        Gauge("disk_total_gb",        "Disk total in GB"),
    "disk_percent":         Gauge("disk_percent",         "Disk usage percent"),
    "net_bytes_sent":       Gauge("net_bytes_sent",       "Network bytes sent"),
    "net_bytes_recv":       Gauge("net_bytes_recv",       "Network bytes received"),
}


def update_gauges() -> None:
    """Collect metrics and push values into Prometheus gauges."""
    data = collect_all()
    for key, gauge in GAUGES.items():
        if key in data:
            gauge.set(data[key])


def run_server(port: int = 8000, interval: int = 5) -> None:
    """Start the HTTP metrics server and update on a fixed interval."""
    start_http_server(port)
    logger.info(f"Metrics server started on http://localhost:{port}/metrics")

    while True:
        update_gauges()
        logger.info("Metrics updated")
        time.sleep(interval)
