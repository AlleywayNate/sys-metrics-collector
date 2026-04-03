"""
test_metrics.py — Unit tests for metric collection functions.
"""

import pytest
from collector.metrics import get_cpu, get_memory, get_disk, get_network, collect_all


def test_get_cpu_returns_expected_keys():
    result = get_cpu()
    assert "cpu_percent" in result
    assert "cpu_count_logical" in result
    assert "cpu_count_physical" in result


def test_get_cpu_percent_in_valid_range():
    result = get_cpu()
    assert 0.0 <= result["cpu_percent"] <= 100.0


def test_get_memory_returns_expected_keys():
    result = get_memory()
    for key in ("memory_total_mb", "memory_used_mb", "memory_available_mb", "memory_percent"):
        assert key in result


def test_get_memory_values_are_positive():
    result = get_memory()
    assert result["memory_total_mb"] > 0
    assert result["memory_used_mb"] > 0
    assert 0.0 <= result["memory_percent"] <= 100.0


def test_get_disk_returns_expected_keys():
    result = get_disk("/")
    for key in ("disk_total_gb", "disk_used_gb", "disk_free_gb", "disk_percent"):
        assert key in result


def test_get_disk_percent_in_valid_range():
    result = get_disk("/")
    assert 0.0 <= result["disk_percent"] <= 100.0


def test_get_network_returns_expected_keys():
    result = get_network()
    for key in ("net_bytes_sent", "net_bytes_recv", "net_packets_sent", "net_packets_recv"):
        assert key in result


def test_get_network_values_are_non_negative():
    result = get_network()
    assert result["net_bytes_sent"] >= 0
    assert result["net_bytes_recv"] >= 0


def test_collect_all_merges_all_metrics():
    result = collect_all()
    assert "cpu_percent" in result
    assert "memory_percent" in result
    assert "disk_percent" in result
    assert "net_bytes_sent" in result


def test_collect_all_returns_dict():
    result = collect_all()
    assert isinstance(result, dict)
    assert len(result) > 0
