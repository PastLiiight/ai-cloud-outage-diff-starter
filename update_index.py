from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
import time

APIFY_ACTOR_URL = "https://apify.com/zhengheee/ai-cloud-outage-diff"
PASTLIGHT_URL = "https://pastlight.dev/"
FETCHER_PATH = pathlib.Path(__file__).resolve().parent / "fetch_outages.py"


def escape_cell(value: object, max_len: int = 64) -> str:
    text = str(value or "").replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()
    text = " ".join(text.split())
    if len(text) > max_len:
        return text[: max_len - 1].rstrip() + "…"
    return text or "-"


def fetch_records(days: int, limit: int, timeout: float, retries: int = 3, retry_delay: float = 3.0) -> list[dict]:
    cmd = [
        sys.executable,
        "-B",
        str(FETCHER_PATH),
        "--days",
        str(days),
        "--limit",
        str(limit),
        "--timeout",
        str(timeout),
        "--json",
    ]
    last_err = ""
    for attempt in range(retries):
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if proc.returncode == 0 and proc.stdout.strip():
            data = json.loads(proc.stdout)
            if isinstance(data, list) and len(data) > 0:
                return [row for row in data if isinstance(row, dict)]
            last_err = "empty status payload from fetch_outages.py"
        else:
            last_err = (proc.stderr or proc.stdout).strip()[:300]
        if attempt + 1 < retries:
            time.sleep(retry_delay)
    raise RuntimeError(f"failed to fetch live AI/Cloud provider status: {last_err}")


def render_markdown(records: list[dict], days: int) -> str:
    latest_activity = max(
        (str(r.get("latest_incident_updated_utc") or "") for r in records),
        default="n/a",
    )
    active_outages = sum(1 for r in records if not bool(r.get("is_operational")))
    failover_count = sum(1 for r in records if bool(r.get("failover_recommended")))
    ai_count = sum(1 for r in records if str(r.get("category") or "").startswith("ai_"))

    lines = [
        "# Live AI & Cloud Provider Outage, Incident & Failover Status Index",
        "",
        "Auto-updated daily snapshot monitoring **39 official Atlassian Statuspage v2 JSON APIs** across AI LLM providers, cloud infrastructure, developer tools, and mission-critical SaaS platforms.",
        "",
        f"- **Monitored Live Providers:** `{len(records)}` (`AI API/Infra`: `{ai_count}`, `Active Outages / Degraded`: `{active_outages}`, `Failover Recommended`: `{failover_count}`)",
        f"- **Latest Incident Activity (UTC):** `{latest_activity}` (Lookback window: `{days}d`)",
        f"- **Hosted Apify Actor (128 MB, Zero Proxy Cost, MCP & n8n Failover Ready):** [apify.com/zhengheee/ai-cloud-outage-diff]({APIFY_ACTOR_URL})",
        f"- **Managed Enterprise SLA Dashboards & Private Failover Webhooks:** [pastlight.dev]({PASTLIGHT_URL})",
        "",
        "## Live Status Matrix (Sorted Worst Severity First)",
        "",
        "| Provider | Category | Severity | Routing Action | Health | Active | 7d Inc. | Affected / Latest Incident | SHA-256 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]

    for r in records:
        name = escape_cell(r.get("provider_name") or r.get("provider_slug"), 24)
        page_url = str(r.get("status_page_url") or "").strip()
        provider_cell = f"[{name}]({page_url})" if page_url else name
        cat = escape_cell(r.get("category"), 14)
        sev = str(r.get("severity") or "none").upper()
        routing = escape_cell(r.get("routing_action") or "USE_PRIMARY", 18)
        health = r.get("health_score")
        active = r.get("active_incidents_count", 0)
        recent = r.get("recent_incidents_count", 0)
        degraded = r.get("degraded_components") if isinstance(r.get("degraded_components"), list) else []
        inc_name = escape_cell(r.get("latest_incident_name") or "-", 48)
        inc_url = str(r.get("latest_incident_url") or "").strip()
        if degraded:
            detail = f"{escape_cell(', '.join(degraded[:2]), 42)}"
        elif inc_url and inc_name != "-":
            detail = f"[{inc_name}]({inc_url})"
        else:
            detail = inc_name
        sha = str(r.get("snapshot_sha256") or "")[:12] or "-"
        lines.append(
            f"| {provider_cell} | `{cat}` | **{sev}** | `{routing}` | `{health}` | `{active}` | `{recent}` | {detail} | `{sha}` |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            f"Automate LLM failover routing, SRE Slack/PagerDuty alerts, and SLA audit trails via the hosted Apify Actor at [{APIFY_ACTOR_URL}]({APIFY_ACTOR_URL}), or request custom multi-vendor monitors at [{PASTLIGHT_URL}]({PASTLIGHT_URL}).",
            "",
        ]
    )
    return "\n".join(lines)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="update_index.py")
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--limit", type=int, default=50)
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--output", default="LIVE-CLOUD-STATUS.md")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    try:
        records = fetch_records(args.days, args.limit, args.timeout)
    except (RuntimeError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    rendered = render_markdown(records, args.days)
    output_path = pathlib.Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    previous = output_path.read_text(encoding="utf-8") if output_path.exists() else ""
    if rendered != previous:
        output_path.write_text(rendered, encoding="utf-8", newline="\n")
        print(f"updated {output_path} ({len(records)} providers)")
    else:
        print(f"unchanged {output_path} ({len(records)} providers)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
