"""
metrics.py — System metric collection stubs.
Each function will return a dict of collected values.
"""


def get_cpu() -> dict:
    """Returns CPU usage metrics."""
    raise NotImplementedError


def get_memory() -> dict:
    """Returns memory usage metrics."""
    raise NotImplementedError


def get_disk(path: str = "/") -> dict:
    """Returns disk usage metrics for the given path."""
    raise NotImplementedError


def get_network() -> dict:
    """Returns cumulative network I/O counters."""
    raise NotImplementedError


def collect_all() -> dict:
    """Collects all metrics and returns a single merged dict."""
    raise NotImplementedError
