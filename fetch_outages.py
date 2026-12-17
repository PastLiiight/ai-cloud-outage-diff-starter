from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import hashlib
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = "PastLight-AiCloudOutageStarter/1.0 (+https://pastlight.dev/)"
APIFY_ACTOR_URL = "https://apify.com/zhengheee/ai-cloud-outage-diff"
PASTLIGHT_URL = "https://pastlight.dev/"
CONCURRENCY = 10

BUILTIN_PROVIDERS = [
    {"slug": "openai", "name": "OpenAI", "category": "ai_api", "base": "https://status.openai.com"},
    {"slug": "anthropic", "name": "Anthropic Claude", "category": "ai_api", "base": "https://status.claude.com"},
    {"slug": "mistral", "name": "Mistral AI", "category": "ai_api", "base": "https://status.mistral.ai"},
    {"slug": "groq", "name": "Groq", "category": "ai_api", "base": "https://groqstatus.com"},
    {"slug": "cohere", "name": "Cohere", "category": "ai_api", "base": "https://status.cohere.com"},
    {"slug": "perplexity", "name": "Perplexity", "category": "ai_api", "base": "https://status.perplexity.com"},
    {"slug": "elevenlabs", "name": "ElevenLabs", "category": "ai_api", "base": "https://status.elevenlabs.io"},
    {"slug": "deepgram", "name": "Deepgram", "category": "ai_api", "base": "https://status.deepgram.com"},
    {"slug": "pinecone", "name": "Pinecone", "category": "ai_infra", "base": "https://status.pinecone.io"},
    {"slug": "cloudflare", "name": "Cloudflare", "category": "cloud_infra", "base": "https://www.cloudflarestatus.com"},
    {"slug": "vercel", "name": "Vercel", "category": "cloud_infra", "base": "https://www.vercel-status.com"},
    {"slug": "supabase", "name": "Supabase", "category": "cloud_infra", "base": "https://status.supabase.com"},
    {"slug": "netlify", "name": "Netlify", "category": "cloud_infra", "base": "https://www.netlifystatus.com"},
    {"slug": "render", "name": "Render", "category": "cloud_infra", "base": "https://status.render.com"},
    {"slug": "flyio", "name": "Fly.io", "category": "cloud_infra", "base": "https://status.flyio.net"},
    {"slug": "digitalocean", "name": "DigitalOcean", "category": "cloud_infra", "base": "https://status.digitalocean.com"},
    {"slug": "mongodb_atlas", "name": "MongoDB Atlas", "category": "cloud_infra", "base": "https://status.mongodb.com"},
    {"slug": "planetscale", "name": "PlanetScale", "category": "cloud_infra", "base": "https://www.planetscalestatus.com"},
    {"slug": "snowflake", "name": "Snowflake", "category": "cloud_infra", "base": "https://status.snowflake.com"},
    {"slug": "confluent", "name": "Confluent Cloud", "category": "cloud_infra", "base": "https://status.confluent.cloud"},
    {"slug": "hashicorp", "name": "HashiCorp Cloud", "category": "cloud_infra", "base": "https://status.hashicorp.com"},
    {"slug": "github", "name": "GitHub", "category": "devtools", "base": "https://www.githubstatus.com"},
    {"slug": "linear", "name": "Linear", "category": "devtools", "base": "https://linearstatus.com"},
    {"slug": "sentry", "name": "Sentry", "category": "devtools", "base": "https://status.sentry.io"},
    {"slug": "circleci", "name": "CircleCI", "category": "devtools", "base": "https://status.circleci.com"},
    {"slug": "npm", "name": "npm", "category": "devtools", "base": "https://status.npmjs.org"},
    {"slug": "docker", "name": "Docker", "category": "devtools", "base": "https://www.dockerstatus.com"},
    {"slug": "atlassian", "name": "Atlassian", "category": "devtools", "base": "https://status.atlassian.com"},
    {"slug": "bitbucket", "name": "Bitbucket", "category": "devtools", "base": "https://bitbucket.status.atlassian.com"},
    {"slug": "postman", "name": "Postman", "category": "devtools", "base": "https://status.postman.com"},
    {"slug": "resend", "name": "Resend", "category": "devtools", "base": "https://resend-status.com"},
    {"slug": "launchdarkly", "name": "LaunchDarkly", "category": "devtools", "base": "https://status.launchdarkly.com"},
    {"slug": "shopify", "name": "Shopify", "category": "ecommerce", "base": "https://www.shopifystatus.com"},
    {"slug": "figma", "name": "Figma", "category": "saas", "base": "https://status.figma.com"},
    {"slug": "notion", "name": "Notion", "category": "saas", "base": "https://www.notion-status.com"},
    {"slug": "discord", "name": "Discord", "category": "saas", "base": "https://discordstatus.com"},
    {"slug": "twilio", "name": "Twilio", "category": "saas", "base": "https://status.twilio.com"},
    {"slug": "zapier", "name": "Zapier", "category": "automation", "base": "https://status.zapier.com"},
    {"slug": "dropbox", "name": "Dropbox", "category": "saas", "base": "https://status.dropbox.com"},
]

PROVIDER_ALIASES = {
    "claude": "anthropic",
    "mongodb": "mongodb_atlas",
    "fly": "flyio",
}

SEVERITY_RANK = {
    "none": 0,
    "minor": 1,
    "major": 2,
    "critical": 3,
}


def clean_text(val: object) -> str:
    if val is None:
        return ""
    return re.sub(r"\s+", " ", str(val)).strip()


def normalize_utc(raw: object) -> str | None:
    s = clean_text(raw)
    if not s:
        return None
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        dt = datetime.datetime.fromisoformat(s)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.timezone.utc)
    return dt.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_utc_dt(raw: object) -> datetime.datetime | None:
    iso = normalize_utc(raw)
    if not iso:
        return None
    return datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))


def normalize_severity_token(raw: object) -> str:
    token = clean_text(raw).lower()
    if token == "critical":
        return "critical"
    if token == "major":
        return "major"
    if token in {"minor", "maintenance"}:
        return "minor"
    return "none"


def max_severity(a: str, b: str) -> str:
    return a if SEVERITY_RANK[a] >= SEVERITY_RANK[b] else b


def compute_snapshot_sha256(record: dict[str, object]) -> str:
    canonical = {
        "provider_slug": record["provider_slug"],
        "severity": record["severity"],
        "status_indicator": record["status_indicator"],
        "status_description": record["status_description"],
        "degraded_components": record["degraded_components"],
        "active_incidents_count": record["active_incidents_count"],
        "scheduled_maintenances_count": record["scheduled_maintenances_count"],
        "latest_incident_id": record["latest_incident_id"],
        "latest_incident_name": record["latest_incident_name"],
        "latest_incident_status": record["latest_incident_status"],
        "latest_incident_impact": record["latest_incident_impact"],
        "latest_incident_updated_utc": record["latest_incident_updated_utc"],
    }
    payload = json.dumps(canonical, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def build_timeline(incident: dict[str, object] | None) -> list[str]:
    if not isinstance(incident, dict):
        return []
    updates = incident.get("incident_updates")
    if not isinstance(updates, list):
        return []
    out: list[str] = []
    for u in updates[:5]:
        if not isinstance(u, dict):
            continue
        ts = normalize_utc(u.get("updated_at") or u.get("created_at") or u.get("display_at")) or ""
        st = clean_text(u.get("status")).lower() or "update"
        body = clean_text(u.get("body"))[:240]
        if body:
            out.append(f"{ts} [{st}]: {body}".strip())
    return out


def normalize_provider_record(
    target: dict[str, str],
    summary_data: dict[str, object],
    incidents_data: dict[str, object] | None,
    lookback_days: int,
    now_dt: datetime.datetime,
) -> dict[str, object]:
    page = summary_data.get("page") if isinstance(summary_data.get("page"), dict) else {}
    status_obj = summary_data.get("status") if isinstance(summary_data.get("status"), dict) else {}
    raw_indicator = clean_text(status_obj.get("indicator")).lower() or "none"
    status_description = clean_text(status_obj.get("description")) or "Unknown"
    components = summary_data.get("components") if isinstance(summary_data.get("components"), list) else []
    active_incidents = summary_data.get("incidents") if isinstance(summary_data.get("incidents"), list) else []
    maintenances = (
        summary_data.get("scheduled_maintenances")
        if isinstance(summary_data.get("scheduled_maintenances"), list)
        else []
    )
    all_incidents = (
        incidents_data.get("incidents")
        if isinstance(incidents_data, dict) and isinstance(incidents_data.get("incidents"), list)
        else active_incidents
    )

    degraded_set: set[str] = set()
    has_major_outage = False
    leaf_components = 0
    for comp in components:
        if not isinstance(comp, dict) or comp.get("group"):
            continue
        leaf_components += 1
        st = clean_text(comp.get("status")).lower()
        if st and st != "operational":
            degraded_set.add(f"{clean_text(comp.get('name'))} ({st})")
            if st == "major_outage":
                has_major_outage = True
    unique_degraded = sorted(degraded_set)[:20]

    severity = normalize_severity_token(raw_indicator)
    for inc in active_incidents:
        if isinstance(inc, dict):
            severity = max_severity(severity, normalize_severity_token(inc.get("impact")))
    if has_major_outage:
        severity = max_severity(severity, "major")
    elif severity == "none" and (unique_degraded or active_incidents):
        severity = "minor"

    cutoff_dt = now_dt - datetime.timedelta(days=lookback_days)
    recent_count = 0
    for inc in all_incidents:
        if not isinstance(inc, dict):
            continue
        dt = parse_utc_dt(inc.get("updated_at") or inc.get("created_at"))
        if dt is not None and dt >= cutoff_dt:
            recent_count += 1

    primary_inc = active_incidents[0] if active_incidents else (all_incidents[0] if all_incidents else None)
    if not isinstance(primary_inc, dict):
        primary_inc = None

    latest_inc_id = clean_text(primary_inc.get("id")) or None if primary_inc else None
    latest_inc_name = clean_text(primary_inc.get("name")) or None if primary_inc else None
    latest_inc_status = clean_text(primary_inc.get("status")).lower() or None if primary_inc else None
    latest_inc_impact = clean_text(primary_inc.get("impact")).lower() or None if primary_inc else None
    latest_inc_updated = (
        normalize_utc(primary_inc.get("updated_at") or primary_inc.get("created_at"))
        if primary_inc
        else None
    )
    status_page_url = re.sub(r"^http://", "https://", clean_text(page.get("url")) or target["base"], flags=re.IGNORECASE)
    latest_inc_url = None
    if primary_inc:
        shortlink = clean_text(primary_inc.get("shortlink"))
        if shortlink:
            latest_inc_url = shortlink
        elif latest_inc_id:
            latest_inc_url = f"{status_page_url.rstrip('/')}/incidents/{latest_inc_id}"
    timeline = build_timeline(primary_inc)

    is_operational = severity == "none" and len(active_incidents) == 0 and len(unique_degraded) == 0
    if severity in {"critical", "major"} or has_major_outage:
        routing_action = "FAILOVER_NOW"
    elif not is_operational:
        routing_action = "DEGRADE_OR_WATCH"
    else:
        routing_action = "USE_PRIMARY"

    base_health = 10 if severity == "critical" else 35 if severity == "major" else 75 if severity == "minor" else 100
    penalty = max(0, len(active_incidents) - 1) * 5 + (5 if len(unique_degraded) > 5 else 0)
    health_score = 100 if is_operational else max(0, min(100, base_health - penalty))

    record: dict[str, object] = {
        "provider_slug": target["slug"],
        "provider_name": target["name"],
        "category": target["category"],
        "severity": severity,
        "status_indicator": raw_indicator,
        "status_description": status_description,
        "is_operational": is_operational,
        "routing_action": routing_action,
        "failover_recommended": routing_action == "FAILOVER_NOW",
        "health_score": health_score,
        "total_components_count": leaf_components,
        "degraded_components_count": len(unique_degraded),
        "degraded_components": unique_degraded,
        "active_incidents_count": len(active_incidents),
        "scheduled_maintenances_count": len(maintenances),
        "recent_incidents_count": recent_count,
        "latest_incident_id": latest_inc_id,
        "latest_incident_name": latest_inc_name,
        "latest_incident_status": latest_inc_status,
        "latest_incident_impact": latest_inc_impact,
        "latest_incident_updated_utc": latest_inc_updated,
        "latest_incident_url": latest_inc_url,
        "latest_incident_timeline": timeline,
        "status_page_url": status_page_url,
        "page_updated_at_utc": normalize_utc(page.get("updated_at")),
        "checked_at_utc": now_dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    record["snapshot_sha256"] = compute_snapshot_sha256(record)
    return record


def fetch_json_with_retry(url: str, timeout: float = 12.0, max_attempts: int = 2) -> dict[str, object]:
    headers = {"Accept": "application/json", "User-Agent": USER_AGENT}
    last_err: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return json.loads(raw)
        except urllib.error.HTTPError as exc:
            if exc.code not in {429, 500, 502, 503, 504} or attempt == max_attempts:
                raise RuntimeError(f"HTTP {exc.code}") from None
            time.sleep(0.5 * attempt)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_err = exc
            if attempt < max_attempts:
                time.sleep(0.5 * attempt)
                continue
            raise RuntimeError(str(exc)) from None
    raise RuntimeError(str(last_err or "request failed"))


def fetch_one_provider(
    target: dict[str, str],
    include_recent: bool,
    days: int,
    timeout: float,
    now_dt: datetime.datetime,
) -> dict[str, object]:
    summary_data = fetch_json_with_retry(f"{target['base']}/api/v2/summary.json", timeout=timeout)
    if not isinstance(summary_data, dict) or not isinstance(summary_data.get("status"), dict):
        raise RuntimeError("invalid statuspage v2 summary payload")
    incidents_data = None
    if include_recent:
        try:
            incidents_data = fetch_json_with_retry(f"{target['base']}/api/v2/incidents.json", timeout=timeout)
        except RuntimeError:
            incidents_data = None
    return normalize_provider_record(target, summary_data, incidents_data, days, now_dt)


def select_targets(providers_csv: str, categories_csv: str) -> list[dict[str, str]]:
    targets = list(BUILTIN_PROVIDERS)
    if providers_csv.strip():
        allowed: set[str] = set()
        for part in providers_csv.split(","):
            token = re.sub(r"[^a-z0-9_]+", "_", clean_text(part).lower()).strip("_")
            if token:
                allowed.add(PROVIDER_ALIASES.get(token, token))
        targets = [p for p in targets if p["slug"] in allowed]
    if categories_csv.strip():
        allowed_cats = {
            re.sub(r"[^a-z0-9_]+", "_", clean_text(part).lower()).strip("_")
            for part in categories_csv.split(",")
            if clean_text(part)
        }
        targets = [p for p in targets if p["category"] in allowed_cats]
    return targets


def fetch_outages(
    providers_csv: str = "",
    categories_csv: str = "",
    active_only: bool = False,
    min_severity: str = "none",
    days: int = 7,
    include_recent: bool = True,
    limit: int = 50,
    timeout: float = 12.0,
) -> tuple[list[dict[str, object]], dict[str, str]]:
    targets = select_targets(providers_csv, categories_csv)
    if not targets:
        return [], {}

    days_clamped = max(1, min(90, int(days)))
    limit_clamped = max(1, min(200, int(limit)))
    sev_key = min_severity.lower() if min_severity.lower() in SEVERITY_RANK else "none"
    min_rank = SEVERITY_RANK[sev_key]
    now_dt = datetime.datetime.now(datetime.timezone.utc)

    collected: list[dict[str, object]] = []
    failed: dict[str, str] = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=min(CONCURRENCY, len(targets))) as pool:
        future_map = {
            pool.submit(fetch_one_provider, t, include_recent, days_clamped, timeout, now_dt): t
            for t in targets
        }
        for fut in concurrent.futures.as_completed(future_map):
            target = future_map[fut]
            try:
                collected.append(fut.result())
            except Exception as exc:
                failed[target["slug"]] = str(exc)

    if not collected and failed:
        raise RuntimeError(f"all status providers failed: {json.dumps(failed)}")

    filtered = [
        r
        for r in collected
        if (not active_only or not bool(r["is_operational"]))
        and SEVERITY_RANK[str(r["severity"])] >= min_rank
    ]
    filtered.sort(
        key=lambda r: (
            -SEVERITY_RANK[str(r["severity"])],
            -int(r["active_incidents_count"]),
            -int(r["degraded_components_count"]),
            -int(r["recent_incidents_count"]),
            str(r["provider_slug"]),
        )
    )
    return filtered[:limit_clamped], failed


def render_markdown(records: list[dict[str, object]], failed: dict[str, str], days: int) -> str:
    now_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    degraded = sum(1 for r in records if not bool(r["is_operational"]))
    failovers = sum(1 for r in records if bool(r["failover_recommended"]))
    lines = [
        "# Live AI & Cloud Provider Outage & Failover Status Brief",
        "",
        f"- Checked: `{now_utc}`",
        f"- Providers Returned: `{len(records)}` | Active Outages / Degraded: `{degraded}` | Failover Recommended: `{failovers}` | Incident Window: `{days}d`",
        "",
    ]

    if not records:
        lines.append("_No providers matched the current filter criteria._")
        lines.append("")
    else:
        lines.append("| Provider | Category | Severity | Routing | Health | Active Inc. | Recent Inc. | Latest Incident | SHA-256 |")
        lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for r in records:
            name_cell = f"[{r['provider_name']}]({r['status_page_url']})"
            inc_name = clean_text(r.get("latest_incident_name") or "-").replace("|", "/")[:56]
            if r.get("latest_incident_url") and inc_name != "-":
                inc_cell = f"[{inc_name}]({r['latest_incident_url']})"
            else:
                inc_cell = inc_name
            sha = str(r.get("snapshot_sha256") or "")[:12]
            lines.append(
                f"| {name_cell} | `{r['category']}` | **{str(r['severity']).upper()}** | `{r['routing_action']}` | `{r['health_score']}` | `{r['active_incidents_count']}` | `{r['recent_incidents_count']}` | {inc_cell} | `{sha}` |"
            )
        lines.append("")

    if failed:
        lines.append(f"- Unreachable during check: `{', '.join(sorted(failed.keys()))}`")
        lines.append("")

    lines.extend(
        [
            "---",
            f"- **Hosted Cloud Actor (128 MB, zero proxy, n8n/MCP ready)**: [apify.com/zhengheee/ai-cloud-outage-diff]({APIFY_ACTOR_URL})",
            f"- **Managed SLA Dashboards & Private Failover Alerts**: [pastlight.dev]({PASTLIGHT_URL})",
        ]
    )
    return "\n".join(lines) + "\n"


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fetch_outages.py",
        description="Zero-dependency CLI monitoring 39 official AI & Cloud Statuspage v2 feeds.",
    )
    parser.add_argument("--providers", default="", help="Comma-separated provider slugs.")
    parser.add_argument("--categories", default="", help="Comma-separated categories (ai_api,cloud_infra,devtools,saas,ecommerce,automation).")
    parser.add_argument("--active-only", action="store_true", help="Only return providers with active outages or degradations.")
    parser.add_argument("--min-severity", default="none", choices=["none", "minor", "major", "critical"])
    parser.add_argument("--days", type=int, default=7, help="Lookback days for recent incident counts (1-90).")
    parser.add_argument("--fast", action="store_true", help="Skip /incidents.json for fastest failover router checks.")
    parser.add_argument("--limit", type=int, default=50, help="Maximum providers returned (1-200).")
    parser.add_argument("--timeout", type=float, default=12.0, help="HTTP timeout per provider in seconds.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output structured JSON.")
    parser.add_argument("--out", default="", help="Write output to file instead of stdout.")
    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = build_arg_parser().parse_args(argv if argv is not None else sys.argv[1:])
    try:
        records, failed = fetch_outages(
            providers_csv=args.providers,
            categories_csv=args.categories,
            active_only=args.active_only,
            min_severity=args.min_severity,
            days=args.days,
            include_recent=not args.fast,
            limit=args.limit,
            timeout=args.timeout,
        )
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = (
        json.dumps(records, indent=2, ensure_ascii=False) + "\n"
        if args.as_json
        else render_markdown(records, failed, args.days)
    )
    if args.out:
        pathlib.Path(args.out).write_text(output, encoding="utf-8")
    else:
        sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
