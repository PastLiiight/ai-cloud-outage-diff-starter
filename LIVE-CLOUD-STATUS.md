# Live AI & Cloud Provider Outage, Incident & Failover Status Index

Auto-updated daily snapshot monitoring **39 official Atlassian Statuspage v2 JSON APIs** across AI LLM providers, cloud infrastructure, developer tools, and mission-critical SaaS platforms.

- **Monitored Live Providers:** `39` (`AI API/Infra`: `9`, `Active Outages / Degraded`: `8`, `Failover Recommended`: `3`)
- **Latest Incident Activity (UTC):** `2026-12-17T16:29:26Z` (Lookback window: `7d`)
- **Hosted Apify Actor (128 MB, Zero Proxy Cost, MCP & n8n Failover Ready):** [apify.com/zhengheee/ai-cloud-outage-diff](https://apify.com/zhengheee/ai-cloud-outage-diff)
- **Managed Enterprise SLA Dashboards & Private Failover Webhooks:** [pastlight.dev](https://pastlight.dev/)

## Live Status Matrix (Sorted Worst Severity First)

| Provider | Category | Severity | Routing Action | Health | Active | 7d Inc. | Affected / Latest Incident | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Deepgram](https://status.deepgram.com) | `ai_api` | **MAJOR** | `FAILOVER_NOW` | `35` | `1` | `1` | Voice Agent API: Downstream Providers (pa… | `1212146c2ffc` |
| [Supabase](https://status.supabase.com/) | `cloud_infra` | **MAJOR** | `FAILOVER_NOW` | `35` | `1` | `2` | [Delayed project operations in EU regions](https://status.supabase.com/incidents/01MA1W338ZY39240D1MZ6A67RX) | `2ee42b8226d9` |
| [MongoDB Atlas](https://status.mongodb.com) | `cloud_infra` | **MAJOR** | `FAILOVER_NOW` | `35` | `1` | `1` | [Impaired Cluster operations in AWS me-central-1…](https://stspg.io/jwd31x8yx3q5) | `8e988a8abc5e` |
| [Cloudflare](https://www.cloudflarestatus.com) | `cloud_infra` | **MINOR** | `DEGRADE_OR_WATCH` | `65` | `2` | `13` | Ahmedabad, India - (AMD) (partial_outage)… | `c63bd5f1070b` |
| [HashiCorp Cloud](https://status.hashicorp.com/) | `cloud_infra` | **MINOR** | `DEGRADE_OR_WATCH` | `70` | `2` | `5` | [HCP Boundary Managing Clusters Degradation](https://status.hashicorp.com/incidents/01M9ZSQYQBMCWB0DVP40P8WEY5) | `94d36133c57d` |
| [Twilio](https://status.twilio.com) | `saas` | **MINOR** | `DEGRADE_OR_WATCH` | `75` | `1` | `34` | Mailsend: Comms API (degraded_performance… | `e2be106bbbd8` |
| [Sentry](https://status.sentry.io) | `devtools` | **MINOR** | `DEGRADE_OR_WATCH` | `75` | `1` | `2` | US Error Ingestion (degraded_performance)… | `7ff0b7e8919c` |
| [Postman](https://status.postman.com) | `devtools` | **MINOR** | `DEGRADE_OR_WATCH` | `75` | `1` | `3` | [Flows cloud runs are unavailable](https://stspg.io/nlcx8jhhzxy3) | `bfbc7b698d76` |
| [GitHub](https://www.githubstatus.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `9` | [Disruption with some GitHub services due to Doc…](https://stspg.io/hg6l0hwynzn8) | `aea752d80d3c` |
| [OpenAI](https://status.openai.com/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `8` | [Some private plugin skills may not load in Chat…](https://status.openai.com/incidents/01M9XP3AVEKE64AMNNWTR9T4TC) | `a55a8e8af7ab` |
| [Mistral AI](https://status.mistral.ai) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `3` | [Vibe Work & Vibe Code Experiencing Service Degr…](https://status.mistral.ai/incidents/75c1fa86-4ae2-41f6-9f69-8b4e3a5520fd) | `a43da8555a9f` |
| [Resend](https://resend-status.com/) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `3` | [Degraded inbound emails](https://resend-status.com/incidents/01MA02C2DYDDDJFE2X9F2BHQK1) | `1e233c5d4c40` |
| [Zapier](https://status.zapier.com/) | `automation` | **NONE** | `USE_PRIMARY` | `100` | `0` | `3` | [Zapier MCP: Unable to connect from Claude](https://status.zapier.com/incidents/01M9XG8D7GDQ4DV6ZPGHS59HAB) | `d4829f9a33c8` |
| [Docker](https://www.dockerstatus.com/) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [Authentication is degraded](https://www.dockerstatus.com/incidents/01M9KC1X3Z86YMGS7KVGSGKAMM) | `acb285e062d8` |
| [Notion](https://www.notion-status.com/) | `saas` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [Search errors for some users](https://www.notion-status.com/incidents/01M9SZ3RKCN91C9RS2Z8HTH5FE) | `ab6bcb243805` |
| [Pinecone](https://status.pinecone.io) | `ai_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [5xx errors on some describe and list index oper…](https://stspg.io/vpgc6swgxzqd) | `254352abf7be` |
| [Vercel](https://www.vercel-status.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [Increased Latency and Errors In Singapore (sin1…](https://stspg.io/7qcrmfv2ctk3) | `50b5b374061b` |
| [Anthropic Claude](https://status.claude.com) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Elevated errors for Claude Fable 5.2, Claude My…](https://stspg.io/pdz23zjf7lbg) | `1f6a031056a8` |
| [Bitbucket](https://bitbucket.status.atlassian.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Teams and users fields not populating for Bitbu…](https://stspg.io/fxrp1228cjh4) | `5eeb376c6793` |
| [CircleCI](https://status.circleci.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Error creating pipelines due to bad deployment](https://stspg.io/x8vsfg507467) | `8d19b7d1f956` |
| [Confluent Cloud](https://status.confluent.cloud) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Partial data unavailability on Confluent Cloud…](https://stspg.io/zp8q75bnkphd) | `2de34b5c70bb` |
| [Dropbox](https://status.dropbox.com) | `saas` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Dropbox is not working as expected for some use…](https://stspg.io/c53gqz3zvbg8) | `0151fd0de414` |
| [LaunchDarkly](https://status.launchdarkly.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Flag updates delayed for some customers in Sout…](https://stspg.io/p06vscjlvc95) | `efd7a0b03777` |
| [Linear](https://linearstatus.com/) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Delayed updates in the EU region](https://linearstatus.com/incidents/01MA2ABMKA7B1STAW0MFCEFSNR) | `6dcfdec8c6ad` |
| [npm](https://status.npmjs.org) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Delays in package publish with provenance](https://stspg.io/f171ft06yffh) | `0e48c18f684d` |
| [Perplexity](https://status.perplexity.com/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Third-party Computer connectors unavailable](https://status.perplexity.com/incidents/01M915PACNW98P5015NZ4NTQHE) | `123b664a5106` |
| [Snowflake](https://status.snowflake.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [INC20000401](https://stspg.io/zwsswrpn2m61) | `a9af0136fead` |
| [Atlassian](https://status.atlassian.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Issues with 403 user authentication errors acro…](https://stspg.io/d9vzr30gswqr) | `1a9b8a97e780` |
| [Cohere](https://status.cohere.com/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Multiple Endpoint Disruptions](https://status.cohere.com/incidents/01M1ET335FBT8KKCYN3NAEVR04) | `22710b26c63c` |
| [DigitalOcean](https://status.digitalocean.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [AMS3 Network Connectivity](https://stspg.io/yzqznjf8kv5b) | `e344cff3f9e8` |
| [Discord](https://discordstatus.com) | `saas` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Issues detected](https://stspg.io/c6b1zz4k64tl) | `c2f7b410e4d1` |
| [ElevenLabs](https://status.elevenlabs.io/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Studio Video Export Failures](https://status.elevenlabs.io/incidents/01M90TBP0JKBYMTQASNSJP3ABJ) | `369d14fd509a` |
| [Figma](https://status.figma.com) | `saas` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Temporary Disruption with Sites](https://stspg.io/qsy8x4fdp5j1) | `ae79cd0bdab3` |
| [Fly.io](https://status.flyio.net/) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [API service disruption](https://status.flyio.net/incidents/01M97EV7WDERQWBQFRSKZHXV73) | `3649ac5fb73c` |
| [Groq](https://groqstatus.com/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Model Performance or Availability Issue](https://groqstatus.com/incidents/01M4RNBH8R850TCY7FTW0VBJ1T) | `07910c8025e4` |
| [Netlify](https://www.netlifystatus.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Some Agent Runner changes not pushing to Netlif…](https://stspg.io/849dwrdljcb8) | `30fd4bec6c24` |
| [PlanetScale](https://www.planetscalestatus.com/) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Database connectivity in Azure](https://www.planetscalestatus.com/incidents/01M7KQ16MWARKJPGZPKRC3YF3S) | `8d8951d3ed07` |
| [Render](https://status.render.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [API Performance Issues](https://stspg.io/pqn6dk6w8xbj) | `2be610dfefdf` |
| [Shopify](https://www.shopifystatus.com) | `ecommerce` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Shop Pay unavailable](https://stspg.io/1nx1vcvd553l) | `1826a065961a` |

---

Automate LLM failover routing, SRE Slack/PagerDuty alerts, and SLA audit trails via the hosted Apify Actor at [https://apify.com/zhengheee/ai-cloud-outage-diff](https://apify.com/zhengheee/ai-cloud-outage-diff), or request custom multi-vendor monitors at [https://pastlight.dev/](https://pastlight.dev/).
