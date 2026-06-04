from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from bounty_monitor_fluxa import analyze_url  # noqa: E402


def normalize_urls(payload: dict) -> list[str]:
    raw = payload.get("prUrls") or []
    urls = [str(item).strip() for item in raw if str(item).strip()]
    if payload.get("deduplicate", True):
        unique: list[str] = []
        seen: set[str] = set()
        for url in urls:
            if url in seen:
                continue
            seen.add(url)
            unique.append(url)
        return unique
    return urls


def local_input_path() -> Path:
    return Path(__file__).resolve().parents[1] / "INPUT.json"


def local_output_path() -> Path:
    return Path(__file__).resolve().parents[1] / "OUTPUT.json"


def run_local() -> int:
    input_path = local_input_path()
    payload = json.loads(input_path.read_text(encoding="utf-8")) if input_path.exists() else {}
    results = []
    for url in normalize_urls(payload):
        analysis = analyze_url(url)
        analysis["source_url"] = url
        results.append(analysis)
    local_output_path().write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


async def run_apify() -> int:
    from apify import Actor

    async with Actor:
        payload = await Actor.get_input() or {}
        urls = normalize_urls(payload)

        if not urls:
            await Actor.fail(status_message="Input must include at least one public GitHub PR URL in prUrls.")
            return 1

        for url in urls:
            analysis = analyze_url(url)
            analysis["source_url"] = url
            await Actor.push_data(analysis)

    return 0


def main() -> int:
    try:
        from apify import Actor  # noqa: F401
    except Exception:
        return run_local()
    return asyncio.run(run_apify())


if __name__ == "__main__":
    raise SystemExit(main())
