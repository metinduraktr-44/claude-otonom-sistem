# RESEARCH — plugin-ops kaynaklar

Erişim: 2026-12-11T11:05:00Z = **2026-12-11T14:05:00+03 Europe/Istanbul**.  
Kural: kişi adı **yok** (kanıtsız bio yok). Atıf: org / repo / resmi doküman. `unverified` kişi listesi üretilmedi.

## Transcript (bu sohbet zinciri)

- Ajan kök: `bc-34f7d44a-0a49-46f2-bea2-df27222b6a77` — https://cursor.com/agents/bc-34f7d44a-0a49-46f2-bea2-df27222b6a77
- Fetch: `cursor-cloud` `batch-fetch-details` includeTranscripts → `/tmp/cursor/cloud-agent-transcripts/2026-12-11T10-58-24Z-a1b8/`
- Grep (lineer okuma yok): mega-pront 900B/900M RED; LATOS GIGA; skill loop INDEX 696; PR #43; PR #45; ajan `bc-ae9fda6e-a02d-5b57-a9cd-77e9c6b5ab71` **unpaid invoice** stop.

## Repo / GitHub (kanıt)

| İddia | URL | Not | ts |
|---|---|---|---|
| #43 CLOSED (merged_at null) | https://github.com/metinduraktr-44/claude-otonom-sistem/pull/43 | closed_at 2026-11-27T10:37:12Z | API 2026-12-11 |
| #45 OPEN, mergeable=false dirty | https://github.com/metinduraktr-44/claude-otonom-sistem/pull/45 | HEAD `f1a58ab3`; INDEX 675 pending / 21 partial | API 2026-12-11 |
| #45 GHA `validate` success ×2 | check-runs on `f1a58ab3` | Bugbot usage-limit **neutral**; CodeRabbit skipped | 2026-11-27Z |
| CILT12 routing | repo `docs/CILT12-MCP-SKILL-ROUTING-DETAY.md` | skill=696 · domain=50 · mcp=174 (üretim 2026-08-25Z) | dosya |
| skill_loop main | — | `scripts/skill_loop.py` **yok** on `origin/main` @ `6cbdbbb4` | 2026-12-11 |

## Protokol / eklenti (org-repo)

| Kaynak | URL | Ne alındı |
|---|---|---|
| MCP spec repo | https://github.com/modelcontextprotocol/modelcontextprotocol | Spec + schema; docs Mintlify site |
| MCP 2026-07-28 release | https://github.com/modelcontextprotocol/modelcontextprotocol/releases | Stable revision `2026-07-28` |
| Spec index | https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/index.mdx | Host/client/server; tools/resources/prompts; consent |
| Spec 2025-11-25 (önceki) | https://modelcontextprotocol.io/specification/2025-11-25 | User consent, tool safety |
| Authorization | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization | RFC 8707 audience; token passthrough yasak |
| Security best practices | https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices | Confused deputy; per-client consent |
| Cursor plugins | https://cursor.com/docs/plugins.md | Agent Plugins + Cursor Plugins; skills+MCP; marketplace |
| Cursor billing dashboard (resmi) | https://cursor.com/docs/account/teams/dashboard | Usage, invoices, spend limits |
| Cursor billing UI | https://cursor.com/dashboard/billing | Metin P0 (unpaid invoice mesajı transcript) |
| Cloudflare MCP servers | https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/ | Code Mode ~1k token vs native ~1.17M / 2594 tools |
| Cloudflare spec note | https://developers.cloudflare.com/changelog/post/2026-07-28-cloudflare-mcp-servers-mcp-2026-07-28/ | Product MCP → spec 2026-07-28 |
| workers-oauth-provider | https://github.com/cloudflare/workers-oauth-provider | MCP 2026-07-28 auth split (changelog 2026-10-01) |
| Elastic Agent Builder MCP | https://www.elastic.co/docs/explore-analyze/ai-features/agent-builder/mcp-server | Cursor/Claude Desktop connect; API key (docs MCP smoke 2026-12-11) |
| Elastic MCP tools | https://www.elastic.co/docs/explore-analyze/ai-features/agent-builder/tools/mcp-tools | Remote MCP tools in Agent Builder |
| Mintlify docs MCP | https://www.mintlify.com/docs/ai/model-context-protocol | Site docs MCP (read) vs authed project MCP |
| Mintlify MCP (OAuth) | https://www.mintlify.com/docs/ai/mintlify-mcp | `https://mcp.mintlify.com` — mutate için OAuth |
| cursor-usage (topluluk plugin) | https://github.com/ofershap/cursor-usage | Enterprise Admin API MCP; **bu koşuda key yok → ASSESS** |
| cursor-usage DEV post | https://dev.to/ofershap/i-built-a-cursor-plugin-to-track-my-teams-ai-spend-from-the-ide-2d53 | 2026-02-19; spendCents yorumu |
| MCP inspector | https://github.com/modelcontextprotocol/inspector | Resmi debug client (Cloudflare docs atıfı) |

## Canlı envanter (bu VM, 2026-12-11T10:58Z)

`GetDynamicTools` catalog: **152** namespace → ready **28** · needsAuth **77** · loading **34** · error **13**.  
Özet: `/opt/cursor/artifacts/mcp-namespace-catalog.txt`.

Ready (docs/smoke aday): `Elastic-docs`, `Cloudflare-docs`, `Mintlify`, `Confidence-docs`, `Twilio-docs`, `Sinch-docs`, `Paradedb`, `Infobip-search`, `cursor-*`.  
Ready ama **mutate yasak / BRIEF-ONLY**: `Canva` (41 tools).  
Ready ama bu görevde kullanılmadı (PII/mutate): Gmail, Notion, Shopify, Floot, GitLab, Turso, Godaddy, Google-calendar.

## Title / “en iyi kişi”

Üretilmedi. Resmi title’lar MCP spec’te rol: Host, Client, Server — kişi değil. Topluluk yazar adları repo owner login olarak durur; bio/ünvan uydurulmadı.
