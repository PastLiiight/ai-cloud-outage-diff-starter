# Live AI & Cloud Provider Outage, Incident & Failover Status Index

Auto-updated daily snapshot monitoring **39 official Atlassian Statuspage v2 JSON APIs** across AI LLM providers, cloud infrastructure, developer tools, and mission-critical SaaS platforms.

- **Monitored Live Providers:** `39` (`AI API/Infra`: `9`, `Active Outages / Degraded`: `6`, `Failover Recommended`: `3`)
- **Latest Incident Activity (UTC):** `2026-12-25T04:03:22Z` (Lookback window: `7d`)
- **Hosted Apify Actor (128 MB, Zero Proxy Cost, MCP & n8n Failover Ready):** [apify.com/zhengheee/ai-cloud-outage-diff](https://apify.com/zhengheee/ai-cloud-outage-diff)
- **Managed Enterprise SLA Dashboards & Private Failover Webhooks:** [pastlight.dev](https://pastlight.dev/)

## Live Status Matrix (Sorted Worst Severity First)

| Provider | Category | Severity | Routing Action | Health | Active | 7d Inc. | Affected / Latest Incident | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Confluent Cloud](https://status.confluent.cloud) | `cloud_infra` | **MAJOR** | `FAILOVER_NOW` | `35` | `1` | `1` | Confluent Cloud (partial_outage) | `81e319a38a2d` |
| [Deepgram](https://status.deepgram.com) | `ai_api` | **MAJOR** | `FAILOVER_NOW` | `35` | `1` | `0` | Voice Agent API: Downstream Providers (pa… | `1212146c2ffc` |
| [MongoDB Atlas](https://status.mongodb.com) | `cloud_infra` | **MAJOR** | `FAILOVER_NOW` | `35` | `1` | `1` | [Impaired Cluster operations in AWS me-central-1…](https://stspg.io/jwd31x8yx3q5) | `8e988a8abc5e` |
| [Twilio](https://status.twilio.com) | `saas` | **MINOR** | `DEGRADE_OR_WATCH` | `65` | `3` | `20` | Mailsend: Comms API (degraded_performance… | `b2477d00bbad` |
| [Cloudflare](https://www.cloudflarestatus.com) | `cloud_infra` | **MINOR** | `DEGRADE_OR_WATCH` | `65` | `2` | `13` | Albuquerque, United States - (ABQ) (parti… | `7a1bdb39f2ce` |
| [HashiCorp Cloud](https://status.hashicorp.com/) | `cloud_infra` | **MINOR** | `DEGRADE_OR_WATCH` | `75` | `1` | `4` | [We are providing an update on the HCP Terraform…](https://status.hashicorp.com/incidents/01M9W3KK98B4ENHPNQQ8FFCM7A) | `e9d12754459c` |
| [OpenAI](https://status.openai.com/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `4` | [Elevated errors and latency across several APIs](https://status.openai.com/incidents/01MA8FJX2WRMQ34T4AB3ATABZZ) | `f7abad8bbbc4` |
| [GitHub](https://www.githubstatus.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `3` | [Missing Code Scanning/Quality runs on some PRs](https://stspg.io/zcn5640kpqlf) | `f1c1716cf865` |
| [Supabase](https://status.supabase.com/) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `3` | [Project restarts due to backend disk updates](https://status.supabase.com/incidents/01MAE65WTDXSWXZQQA46GAQ68N) | `bc7b9e3eed69` |
| [Anthropic Claude](https://status.claude.com) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [Some users unable to sign in with Apple on the…](https://stspg.io/l42xrw8rf59h) | `cbc593fb2e47` |
| [Dropbox](https://status.dropbox.com) | `saas` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [We are currently experiencing issues with OneDr…](https://stspg.io/dvpc61stlzpd) | `51560a97e6cf` |
| [ElevenLabs](https://status.elevenlabs.io/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [Elevated Latency and Error Rate for ElevenCreat…](https://status.elevenlabs.io/incidents/01MAF3BTHBAATPVZXVHEEGSJ9E) | `927b8973b05e` |
| [Render](https://status.render.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [Issues affecting service availability in Oregon](https://stspg.io/6g8tqzry44js) | `dda92f1662ae` |
| [Resend](https://resend-status.com/) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [Degraded usage reporting](https://resend-status.com/incidents/01MACJSCDN0TX7QQ901MCTQS9K) | `6170a763cd34` |
| [Vercel](https://www.vercel-status.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [Elevated latency and errors in the Blob API in…](https://stspg.io/dgfx36qnw3x5) | `eab9e8c5f43b` |
| [Zapier](https://status.zapier.com/) | `automation` | **NONE** | `USE_PRIMARY` | `100` | `0` | `2` | [Errors and Delays with Wufoo-Triggered Zaps](https://status.zapier.com/incidents/01MAAEJ0RMQAJDRPZ0AFY34MZH) | `17337bffc982` |
| [Docker](https://www.dockerstatus.com/) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Cloud Sandbox can't be created with 'failed MCP…](https://www.dockerstatus.com/incidents/01MA714A0PH2BESQCYTTX25755) | `1fd961af3bc8` |
| [Mistral AI](https://status.mistral.ai) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [API Service Degradation](https://status.mistral.ai/incidents/99b360a5-ef77-443e-87cf-8fa240fcda5e) | `3a45aa5b0930` |
| [Notion](https://www.notion-status.com/) | `saas` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Confluence imports into Notion not working](https://www.notion-status.com/incidents/01MAF3DTC174BTC2E61VH781YN) | `d6a60431f040` |
| [Postman](https://status.postman.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [Flows cloud runs are unavailable](https://stspg.io/nlcx8jhhzxy3) | `cd17296390dc` |
| [Snowflake](https://status.snowflake.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `1` | [INC20000401](https://stspg.io/zwsswrpn2m61) | `e13d557c060e` |
| [Atlassian](https://status.atlassian.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Issues with 403 user authentication errors acro…](https://stspg.io/d9vzr30gswqr) | `1a9b8a97e780` |
| [Bitbucket](https://bitbucket.status.atlassian.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Teams and users fields not populating for Bitbu…](https://stspg.io/fxrp1228cjh4) | `5eeb376c6793` |
| [CircleCI](https://status.circleci.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Error creating pipelines due to bad deployment](https://stspg.io/x8vsfg507467) | `8d19b7d1f956` |
| [Cohere](https://status.cohere.com/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Multiple Endpoint Disruptions](https://status.cohere.com/incidents/01M1ET335FBT8KKCYN3NAEVR04) | `22710b26c63c` |
| [DigitalOcean](https://status.digitalocean.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [AMS3 Network Connectivity](https://stspg.io/yzqznjf8kv5b) | `e344cff3f9e8` |
| [Discord](https://discordstatus.com) | `saas` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Issues detected](https://stspg.io/c6b1zz4k64tl) | `c2f7b410e4d1` |
| [Figma](https://status.figma.com) | `saas` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Temporary Disruption with Sites](https://stspg.io/qsy8x4fdp5j1) | `ae79cd0bdab3` |
| [Fly.io](https://status.flyio.net/) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [API service disruption](https://status.flyio.net/incidents/01M97EV7WDERQWBQFRSKZHXV73) | `3649ac5fb73c` |
| [Groq](https://groqstatus.com/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Model Performance or Availability Issue](https://groqstatus.com/incidents/01M4RNBH8R850TCY7FTW0VBJ1T) | `07910c8025e4` |
| [LaunchDarkly](https://status.launchdarkly.com) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Flag updates delayed for some customers in Sout…](https://stspg.io/p06vscjlvc95) | `efd7a0b03777` |
| [Linear](https://linearstatus.com/) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Delayed updates in the EU region](https://linearstatus.com/incidents/01MA2ABMKA7B1STAW0MFCEFSNR) | `6dcfdec8c6ad` |
| [Netlify](https://www.netlifystatus.com) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Some Agent Runner changes not pushing to Netlif…](https://stspg.io/849dwrdljcb8) | `30fd4bec6c24` |
| [npm](https://status.npmjs.org) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Delays in package publish with provenance](https://stspg.io/f171ft06yffh) | `0e48c18f684d` |
| [Perplexity](https://status.perplexity.com/) | `ai_api` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Third-party Computer connectors unavailable](https://status.perplexity.com/incidents/01M915PACNW98P5015NZ4NTQHE) | `123b664a5106` |
| [Pinecone](https://status.pinecone.io) | `ai_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [5xx errors on some describe and list index oper…](https://stspg.io/vpgc6swgxzqd) | `254352abf7be` |
| [PlanetScale](https://www.planetscalestatus.com/) | `cloud_infra` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Database connectivity in Azure](https://www.planetscalestatus.com/incidents/01M7KQ16MWARKJPGZPKRC3YF3S) | `8d8951d3ed07` |
| [Sentry](https://status.sentry.io) | `devtools` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Error event processing is delayed](https://stspg.io/6f2l4hk7s56j) | `534dd257b97c` |
| [Shopify](https://www.shopifystatus.com) | `ecommerce` | **NONE** | `USE_PRIMARY` | `100` | `0` | `0` | [Shop Pay unavailable](https://stspg.io/1nx1vcvd553l) | `1826a065961a` |

---

Automate LLM failover routing, SRE Slack/PagerDuty alerts, and SLA audit trails via the hosted Apify Actor at [https://apify.com/zhengheee/ai-cloud-outage-diff](https://apify.com/zhengheee/ai-cloud-outage-diff), or request custom multi-vendor monitors at [https://pastlight.dev/](https://pastlight.dev/).
