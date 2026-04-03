"""
main.py — CLI entrypoint for sys-metrics-collector.

Usage:
    python main.py --once              # print metrics to stdout and exit
    python main.py --serve             # run HTTP server on port 8000
    python main.py --serve --port 9100 # run on custom port
"""

import argparse
import json
from collector.metrics import collect_all
from collector.exporter import run_server
from collector.logger import get_logger


def main():
    parser = argparse.ArgumentParser(
        description="sys-metrics-collector: collect and expose system metrics"
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--once", action="store_true", help="Print metrics once and exit")
    group.add_argument("--serve", action="store_true", help="Serve metrics over HTTP")
    parser.add_argument("--port", type=int, default=8000, help="HTTP port (default: 8000)")
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")

    args = parser.parse_args()
    logger = get_logger(verbose=args.verbose)

    if args.once:
        metrics = collect_all()
        print(json.dumps(metrics, indent=2))
    elif args.serve:
        run_server(port=args.port)


if __name__ == "__main__":
    main()
