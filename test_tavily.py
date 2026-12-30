"""Test connection to Tavily search API.

Reads TAVILY_API_KEY from .env and runs a simple search query.
Run with:  python -I test_tavily.py
"""

import os
import sys
import urllib.request
import json


def load_env(path=".env"):
    """Load KEY=VALUE lines from .env into os.environ (without overwriting existing vars)."""
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            os.environ.setdefault(key, value)


def main():
    load_env()
    api_key = os.environ.get("TAVILY_API_KEY", "").strip()

    if not api_key or api_key == "your-api-key-here":
        print("❌ TAVILY_API_KEY not set in .env")
        sys.exit(1)

    url = "https://api.tavily.com/search"
    payload = json.dumps({
        "api_key": api_key,
        "query": "test connection",
        "max_results": 1,
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read().decode("utf-8")
            data = json.loads(body)
    except Exception as exc:  # noqa: BLE001
        print(f"❌ Request failed: {exc}")
        sys.exit(1)

    if data.get("results"):
        print("✅ Tavily connection successful")
        print(f"   Query: {data.get('query')}")
        print(f"   Results: {len(data['results'])}")
        for r in data["results"]:
            print(f"   - {r.get('title')}: {r.get('url')}")
    else:
        print("⚠️  Request succeeded but no results returned")
        print(f"   Response: {body[:500]}")


if __name__ == "__main__":
    main()