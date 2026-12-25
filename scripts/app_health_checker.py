#!/usr/bin/env python3
"""Check an HTTP(S) endpoint and return a monitoring-friendly exit code."""

import argparse
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone


def check_url(url: str, timeout: float) -> int:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "AccuKnox-App-Health-Checker/1.0"},
        method="GET",
    )
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")

    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status = response.status
            if 200 <= status < 400:
                print(f"[{timestamp}] HEALTHY - {url} returned HTTP {status}")
                return 0
            print(f"[{timestamp}] UNHEALTHY - {url} returned HTTP {status}")
            return 1
    except urllib.error.HTTPError as exc:
        print(f"[{timestamp}] UNHEALTHY - {url} returned HTTP {exc.code}")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(f"[{timestamp}] UNHEALTHY - {url} could not be reached: {exc}")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the health of an HTTP(S) application.")
    parser.add_argument("url", help="URL to check, for example http://localhost:4499")
    parser.add_argument("--timeout", type=float, default=5.0, help="Request timeout in seconds (default: 5)")
    args = parser.parse_args()

    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero")

    return check_url(args.url, args.timeout)


if __name__ == "__main__":
    sys.exit(main())
