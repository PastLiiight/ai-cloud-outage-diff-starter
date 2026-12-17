# AI & Cloud Provider Live Outage & Failover Starter (CLI + n8n + Daily Index)

Zero-dependency Python 3 CLI, auto-updated daily [LIVE-CLOUD-STATUS.md](LIVE-CLOUD-STATUS.md) tracker, and ready-to-import 5-node n8n workflow template monitoring **39 verified official Atlassian Statuspage v2 JSON APIs** across AI LLM APIs, cloud infrastructure, developer platforms, and mission-critical SaaS providers.

## What Is Included
- **`fetch_outages.py`**: Pure Python 3 standard-library concurrent CLI (zero `pip install` needed) querying 39 verified `/api/v2/summary.json` and `/api/v2/incidents.json` endpoints (`OpenAI`, `Anthropic Claude`, `Mistral AI`, `Groq`, `Cohere`, `Perplexity`, `ElevenLabs`, `Deepgram`, `Pinecone`, `Cloudflare`, `Vercel`, `Supabase`, `Netlify`, `Render`, `Fly.io`, `DigitalOcean`, `MongoDB Atlas`, `PlanetScale`, `Snowflake`, `Confluent Cloud`, `HashiCorp Cloud`, `GitHub`, `Linear`, `Sentry`, `CircleCI`, `npm`, `Docker`, `Atlassian`, `Bitbucket`, `Postman`, `Resend`, `LaunchDarkly`, `Shopify`, `Figma`, `Notion`, `Discord`, `Twilio`, `Zapier`, `Dropbox`) with `routing_action` (`USE_PRIMARY` / `DEGRADE_OR_WATCH` / `FAILOVER_NOW`), `health_score`, affected components, incident timeline, and deterministic `snapshot_sha256` hashes.
- **`LIVE-CLOUD-STATUS.md` + `update_index.py`**: Daily GitHub Actions live status matrix refreshed automatically via `.github/workflows/daily-snapshot.yml`.
- **`n8n-ai-cloud-outage-alert.json`**: 5-node n8n workflow template (`Every 15m Poll -> Apify AI & Cloud Outage Diff -> IF Active Outage -> Format Failover Alert -> Slack / PagerDuty Webhook`) ready for one-click import.
- **Hosted Cloud Actor**: Run zero-maintenance MCP failover routing or n8n incident polling on Apify (`128 MB` RAM, zero proxy cost) at [apify.com/zhengheee/ai-cloud-outage-diff](https://apify.com/zhengheee/ai-cloud-outage-diff).

## Quickstart (CLI)

Requires Python 3.10+ with no third-party dependencies:

```bash
python fetch_outages.py --active-only
```

Poll only AI LLM APIs in fast failover-router mode (skips `/incidents.json`) and emit JSON:

```bash
python fetch_outages.py --categories ai_api --fast --json
```

Check specific production dependencies and write a Markdown status brief:

```bash
python fetch_outages.py --providers openai,anthropic,cloudflare,github,vercel,supabase,sentry --out OUTAGE_BRIEF.md
```

### CLI Options
| Flag | Default | Description |
| --- | --- | --- |
| `--providers` | `""` | Comma-separated provider slugs (empty checks all 39 built-in providers). |
| `--categories` | `""` | Comma-separated categories: `ai_api`, `ai_infra`, `cloud_infra`, `devtools`, `saas`, `ecommerce`, `automation`. |
| `--active-only` | `false` | Only return providers currently experiencing outages, degradations, or active incidents. |
| `--min-severity` | `none` | Minimum severity threshold: `none`, `minor`, `major`, `critical`. |
| `--days` | `7` | Lookback window in days (`1` to `90`) for `recent_incidents_count`. |
| `--fast` | `false` | Skip `/api/v2/incidents.json` for sub-2s LLM failover router checks. |
| `--limit` | `50` | Maximum provider records returned (`1` to `200`), sorted worst severity first. |
| `--json` | `false` | Output structured JSON instead of a Markdown table. |
| `--out` | `""` | Write output to a file path instead of stdout. |

## Sample JSON Output (Live Statuspage v2 Record)

```json
{
  "provider_slug": "sentry",
  "provider_name": "Sentry",
  "category": "devtools",
  "severity": "minor",
  "status_indicator": "minor",
  "status_description": "Partially Degraded Service",
  "is_operational": false,
  "routing_action": "DEGRADE_OR_WATCH",
  "failover_recommended": false,
  "health_score": 75,
  "total_components_count": 47,
  "degraded_components_count": 4,
  "degraded_components": [
    "Alerting (degraded_performance)",
    "US Error Ingestion (degraded_performance)",
    "US Errors Alerting (degraded_performance)",
    "US Ingestion (degraded_performance)"
  ],
  "active_incidents_count": 1,
  "scheduled_maintenances_count": 0,
  "recent_incidents_count": 3,
  "latest_incident_id": "d0kxfhw02mm9",
  "latest_incident_name": "Error event processing is delayed",
  "latest_incident_status": "investigating",
  "latest_incident_impact": "minor",
  "latest_incident_updated_utc": "2026-12-17T16:12:35Z",
  "latest_incident_url": "https://stspg.io/6f2l4hk7s56j",
  "latest_incident_timeline": [
    "2026-12-17T16:12:35Z [investigating]: We have identified a potential fix and are working to roll it out."
  ],
  "status_page_url": "https://status.sentry.io",
  "snapshot_sha256": "c7f19d..."
}
```

## n8n Workflow Import Guide

1. Open your n8n workspace and click **Workflows -> Import from File**, then select `n8n-ai-cloud-outage-alert.json`.
2. Configure two n8n environment variables:
   - `APIFY_API_TOKEN`: Your Apify API token for calling the hosted [AI & Cloud Outage Diff Monitor Actor](https://apify.com/zhengheee/ai-cloud-outage-diff).
   - `ALERT_WEBHOOK_URL`: Your Slack Incoming Webhook, PagerDuty, Discord, Microsoft Teams, or Opsgenie webhook endpoint.
3. Optional: edit the JSON body inside **Run Apify AI & Cloud Outage Diff** to scope to your stack (`providers`, `categories`, `customUrls`, or `minSeverity: "major"`).
4. Click **Test Workflow** to confirm active outage alerts format cleanly, then toggle the workflow **Active**.

## Data Sources & Compliance
- Queries exclusively official public Atlassian Statuspage v2 JSON endpoints (`/api/v2/summary.json` and `/api/v2/incidents.json`) with polite bounded concurrency and zero authentication bypass.
- Not affiliated with or endorsed by any listed vendor. Always verify official vendor status pages for contractual SLA claims.

## Hosted Cloud Feed & Managed Enterprise Monitors
- **Hosted Apify Actor (`128 MB`, zero proxy cost, MCP-ready)**: [apify.com/zhengheee/ai-cloud-outage-diff](https://apify.com/zhengheee/ai-cloud-outage-diff)
- **Custom Enterprise SLA Dashboards & Private Incident Webhooks**: [pastlight.dev](https://pastlight.dev/)
