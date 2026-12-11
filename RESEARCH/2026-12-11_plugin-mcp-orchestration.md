# RESEARCH — Plugin / Skill / MCP Orchestration

> Damga: **2026-12-11T13:59:18+03:00** (Europe/Istanbul) · UTC 2026-12-11T10:59:18Z  
> Amaç: Bu holding workspace’teki **tüm eklenti katmanlarını** (Cursor skills, rules, commands, hooks, MCP, slash katalog) verimli çalıştıracak meta-prompt’u kanıta dayalı tasarlamak.  
> Status: `verified-urls` (aşağıdaki kaynaklar) · uzman listesi kısmen `unverified` (insan DIGEST).

## 1) Bu repoda ne var? (ingestion özeti)

| Katman | Sayı / durum | Yol |
|--------|--------------|-----|
| `.cursor/skills/` | **41** skill klasörü | Agency + Security + LATOS |
| `.cursor/commands/` | **34** slash | baslat/devam/sec-*/latos-* |
| `.cursor/rules/*.mdc` | Agency + Security + LATOS | alwaysApply / globs |
| `.cursor/hooks.json` | afterFileEdit + beforeShell + stop | secret_scan, ethics, qa, citation, guard |
| `.cursor/mcp.json` | Canva remote MCP | OAuth user gate |
| Slash katalog | **688** skill index | `data/slash_skill_katalog.json` |
| JOB_CARDS | **73**/633 | fazlı skeleton |
| Holding roles | **633** | `data/holding_istirak_org.json` |

## 2) Web notları (URL + timestamp)

| # | Bulgu | URL | ts |
|---|-------|-----|----|
| 1 | Cursor skills = `SKILL.md` + progressive disclosure; description = discovery; body <~5k token | https://genaibrief.com/tools/cursor-skills/ | 2026-12-11T10:59:18Z |
| 2 | Skill authoring: description = what + when; one skill one job | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | 2026-12-11T10:59:18Z |
| 3 | DAG task runner: default no deps; parallelize independent; never same-file writers | https://github.com/cursor/cookbook/blob/main/.cursor/skills/dag-task-runner/SKILL.md | 2026-12-11T10:59:18Z |
| 4 | Skills vs MCP: skill = playbook; MCP = live tools; combine | https://tech.grahammiranda.com/agent-skills-and-mcp-servers/ | 2026-12-11T10:59:18Z |
| 5 | MCP local security: provenance, pin, isolate, per-server secrets | https://modelcontextprotocol.io/docs/draft/tutorials/security/local-server-security | 2026-12-11T10:59:18Z |
| 6 | MCP security best practices (spec era) | https://modelcontextprotocol.io/docs/2025-06-18/tutorials/security/security_best_practices | 2026-12-11T10:59:18Z |
| 7 | Plugin trust model (hooks/MCP = code execution risk) | https://code.claude.com/docs/en/plugins/security | 2026-12-11T10:59:18Z |
| 8 | Official skills/plugins catalog (Anthropic) | https://github.com/anthropics/claude-plugins-official | 2026-12-11T10:59:18Z |
| 9 | MCP spec / SDK | https://github.com/modelcontextprotocol | 2026-12-11T10:59:18Z |

## 3) Title hiyerarşisi (plugin/MCP domain — C→worker)

| Tier | Title | Sorumluluk |
|------|-------|------------|
| C-level | CISO / CTO / Head of Platform | MCP allowlist, secret policy, plugin trust gate |
| Director | Head of Agent Ops | Skill matrix, slash routing, 7/24 automation |
| Senior | MCP Engineer, Skill Author, Prompt/Ops Engineer | SKILL.md kalitesi, hooks, DAG |
| Mid | Integration Engineer, SecOps Analyst | Semgrep/Snyk/Canva wiring |
| Junior | Plugin QA, Archivist | Inventory diff, citation, monthly DELTA |

## 4) Dünyanın ilgili “en iyileri” (seed 25 — `unverified` genişletme)

| # | İsim | Rol / kurum | Kanıt URL | Not |
|---|------|-------------|-----------|-----|
| 1 | Dario Amodei | Anthropic CEO | https://www.anthropic.com | Agent/skills platform |
| 2 | Daniela Amodei | Anthropic President | https://www.anthropic.com | Org/safety |
| 3 | Amanda Askell | Anthropic | https://www.anthropic.com | Constitutional AI / behavior |
| 4 | Chris Olah | Anthropic | https://transformer-circuits.pub | Interpretability |
| 5 | David Dao / MCP community | MCP | https://modelcontextprotocol.io | Spec adoption |
| 6 | Justin Spahr-Summers et al. | Anthropic research | https://www.anthropic.com/research | Agent safety |
| 7 | Simon Willison | Independent | https://simonwillison.net | Tooling essays, LLM ops |
| 8 | Addy Osmani | Google | https://addyosmani.com | DX / AI coding |
| 9 | swyx (Shawn Wang) | Latent Space | https://www.latent.space | AI eng podcast |
| 10 | Harrison Chase | LangChain | https://www.langchain.com | Agent frameworks |
| 11 | Jerry Liu | LlamaIndex | https://www.llamaindex.ai | RAG/tools |
| 12 | Matei Zaharia | Databricks/Spark | https://cs.stanford.edu/~matei/ | Systems |
| 13 | Chip Huyen | Independent | https://huyenchip.com | ML systems books |
| 14 | Eugene Yan | Amazon | https://eugeneyan.com | Applied ML |
| 15 | Lilian Weng | OpenAI (public writing) | https://lilianweng.github.io | Agent surveys |
| 16 | Andrej Karpathy | Independent | https://karpathy.ai | Education |
| 17 | Boris Cherny | Anthropic/Claude Code ecosystem (public) | https://github.com/anthropics | Claude Code tooling |
| 18 | Cursor team / Anysphere | Cursor | https://cursor.com/docs | Skills/rules/hooks |
| 19 | Kent C. Dodds | Independent | https://kentcdodds.com | DX |
| 20 | Mitchell Hashimoto | Ghostty/Hashi | https://mitchellh.com | Tooling craft |
| 21 | Jessie Frazelle | Independent | https://blog.jessfraz.com | Containers/security |
| 22 | Latacora / security eng culture | Latacora | https://www.latacora.com | AppSec practice |
| 23 | Katie Moussouris | Luta | https://www.lutasecurity.com | Disclosure |
| 24 | Parisa Tabriz | Google | https://www.google.com/about | Product security |
| 25 | Bruce Schneier | Harvard | https://www.schneier.com | Security economics |

**GitHub’lar (pin / allowlist adayları):**
- https://github.com/modelcontextprotocol
- https://github.com/anthropics/claude-plugins-official
- https://github.com/cursor/cookbook
- https://github.com/semgrep/semgrep
- https://github.com/snyk/cli
- https://github.com/aquasecurity/trivy
- https://github.com/sigstore/cosign

## 5) Dersler → meta-prompt tasarımına

1. **Progressive disclosure:** Orchestrator skill kısa; detay `references/`.
2. **DAG:** Skill’leri aynı dosyaya yazmadan paralel kümele (Agency / Security / LATOS).
3. **MCP default OFF:** Canva + Semgrep/Snyk ancak `${VAR}` + kullanıcı OAuth.
4. **Hooks = zorunlu kontrol düzlemi:** secret/ethics/qa/citation — kapatma.
5. **688 slash + 41 skill:** hepsini her turda çağırma; matrix’ten **ilgili** 3–8 skill seç.
6. **900M / 633×122:** 🚩 RED — fazlı INDEX + sample.
7. **Aylık döngü:** READ arşiv → DELTA → DIGEST (CALENDAR).

## 6) Sonraki araştırma tetikleri

- Cursor docs skills/hooks resmi sayfa yenile
- Canva MCP tool listesi istemciye göre değişir → `CANVA_OPS/MCP_TOOLS.md`
- Marketplace plugin isimleri değişebilir → resmî docs doğrula
