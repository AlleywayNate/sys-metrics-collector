"""
metrics.py — System metric collection using psutil.
Each function returns a flat dict of named metric values.
"""

import psutil


def get_cpu() -> dict:
    """Returns CPU usage percent (non-blocking, 0.1s interval)."""
    return {
        "cpu_percent": psutil.cpu_percent(interval=0.1),
        "cpu_count_logical": psutil.cpu_count(logical=True),
        "cpu_count_physical": psutil.cpu_count(logical=False),
    }


def get_memory() -> dict:
    """Returns virtual memory usage in MB and percent."""
    mem = psutil.virtual_memory()
    return {
        "memory_total_mb": round(mem.total / 1024 / 1024, 1),
        "memory_used_mb": round(mem.used / 1024 / 1024, 1),
        "memory_available_mb": round(mem.available / 1024 / 1024, 1),
        "memory_percent": mem.percent,
    }


def get_disk(path: str = "/") -> dict:
    """Returns disk usage for the given mount path in GB and percent."""
    disk = psutil.disk_usage(path)
    return {
        "disk_path": path,
        "disk_total_gb": round(disk.total / 1024 / 1024 / 1024, 2),
        "disk_used_gb": round(disk.used / 1024 / 1024 / 1024, 2),
        "disk_free_gb": round(disk.free / 1024 / 1024 / 1024, 2),
        "disk_percent": disk.percent,
    }


def get_network() -> dict:
    """Returns cumulative network I/O counters in bytes."""
    net = psutil.net_io_counters()
    return {
        "net_bytes_sent": net.bytes_sent,
        "net_bytes_recv": net.bytes_recv,
        "net_packets_sent": net.packets_sent,
        "net_packets_recv": net.packets_recv,
    }


def collect_all() -> dict:
    """Collects all metrics and returns a single merged dict."""
    result = {}
    result.update(get_cpu())
    result.update(get_memory())
    result.update(get_disk("/"))
    result.update(get_network())
    return result
