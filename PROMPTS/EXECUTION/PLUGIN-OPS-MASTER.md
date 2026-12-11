# PLUGIN-OPS MASTER — Holding HQ işletim sözleşmesi

> Varyant: **cost-guard (kazanan)** + routing tablosu + evidence kapısı  
> Boyut hedefi: 4–12 KiB · 🚩 900k+/900M tek prompt **RED**  
> Damga: 2026-12-11T11:05:00Z = 2026-12-11T14:05:00+03 (Europe/Istanbul)  
> MODE: CANVA=`BRIEF-ONLY` · Security=`ASSESS-ONLY` · Convex bu repo için backend **değil**

## 0) Kırmızı çizgi (atlanmaz)

| Kural | Eylem |
|---|---|
| Secret | Chate/commit yok. `${VAR}` / `vault://` / `<REDACTED>` |
| Canva | Mutate yok (`create-design`, `edit-design`, `export-design` kapalı). Katalog OK |
| Exploit/phishing | RED. `scripts/ethics_check.py` |
| katalog/ | `npm install` yok |
| MCP blast | 100+ OAuth **yasak**. `GetDynamicTools` → status; `needsAuth`/`error`/`loading` = ASSESS listesi |
| Fatura | Usage/invoice stop → DUR; Metin: https://cursor.com/dashboard/billing |
| gh write | 403 beklenir. PR: `ManagePullRequest` create. Merge Metin UI |
| Kişi | Uydurma yok. URL+ts yoksa `unverified` veya **yalnızca org/repo** |
| Convex | Plugin hazır olsa bile bu Python-stdlib ürüne varsayılan backend önerme |

## 1) Keşif (ucuz, zorunlu)

1. Oku: `STATE.md` · `CONTEXT/CONTEXT_BRIEF.md` · `docs/CILT12-MCP-SKILL-ROUTING-DETAY.md` · `BILGI_TABANI.md` (son 3 başlık).
2. Transcript: `cursor-cloud` `batch-fetch-details` + **grep** (lineer tam okuma yok).
3. Envanter: `GetDynamicTools` (katalog) → namespace × `namespaceStatus`. Repo skills: `.cursor/skills/*/SKILL.md` (bu main: 41). Holding INDEX 696 CILT12’de; `scripts/skill_loop.py` **main’de yok** (#45 dalında).
4. GitHub kanıt: `cursor-github` read-only (`get_issue`, `get_pull_request`, `list_check_runs_for_ref`).

Dur: katalog yoksa RUN etme.

## 2) Auth durumu (üç kova)

| Kova | Status | RUN |
|---|---|---|
| A | `ready` + docs/read-only | 3–8 smoke |
| B | `needsAuth` / `loading` | ASSESS-ONLY satır; OAuth zorlama yok |
| C | `error` | log; retry yok |

Canva `ready` olsa bile kova **B** say (BRIEF-ONLY). Gmail/Notion/Shopify mutate = kova B.

## 3) Routing (istek → 1 birincil)

Sıra: **stdlib script > repo skill > docs MCP > authenticated product MCP**.

| İstek | Birincil | Yedek | Yasak |
|---|---|---|---|
| Denetim | `python3 scripts/validate.py` | ethics/secret_scan | — |
| Skill/title döngü | `skill_loop.py --dry-run` (varsa) | CILT12 INDEX | 696×122×900M |
| Kanal spec | `.cursor/skills/spec-matrix` | `scripts/spec_validate.py` | Canva mutate |
| Brief | `brief-writer` | BRIEFS/ | CANVA:ON yokken API |
| Security gap | `compliance-mapper` / `threat-modeling` | ASSESS doküman | exploit PoC **YASAK** |
| Docs | Elastic-docs / Cloudflare-docs / Mintlify / Twilio-docs | WebSearch | scrape+unlocker varsayılan |
| GitHub | `cursor-github` | `gh` read | `gh pr merge` |
| Cloud ajan | `cursor-cloud` | — | 100 ajan paralel |
| Faturalama | dashboard URL | ofershap/cursor-usage (Enterprise, key yoksa ASSESS) | token chate |
| Convex/Prisma | ASSESS | — | bu repo backend |

Skill adı → `data/skill_envanteri.json` → domain → CILT12 satırı. Credential yoksa dry-run + AUDIT.

## 4) RUN (sınırlı gerçek koşu)

Budget: **≤8** harici çağrı + yerel script.

Zorunlu yerel:

1. `python3 scripts/validate.py`
2. `python3 scripts/ethics_check.py` (varsa)
3. `python3 scripts/secret_scan.py` (varsa; değer loglama yok)
4. `python3 scripts/skill_loop.py --dry-run` — dosya yoksa **SKIP + kanıt** (`NO_SKILL_LOOP_ON_MAIN`)

Harici (docs, read-only): `GetDynamicTools` katalog; 1× Elastic-docs `search_docs`; 1× Cloudflare-docs search; 1× Mintlify `search_mintlify`; 1× GitHub issue/PR kanıt.

Dur koşulları: unpaid invoice · ethics KALDI · secret sızıntı adayı · Canva mutate talebi MODE dışı.

## 5) Kanıt → DUR

Yaz: `/opt/cursor/artifacts/validate.log` · `mcp-namespace-catalog.txt` · smoke notu.  
Repo: `PROMPTS/EXECUTION/` (bu sözleşme) · `RESEARCH/YYYY-MM-DD_*.md` (URL+ts) · `uretim/TEK-SAYFA-IS-LISTESI.md`.  
Zincir: AUDIT_LOG.jsonl + BILGI_TABANI.md tek satır öğrenim.  
PR: branch `cursor/plugin-ops-prompt-6a77` ← `origin/main`; `ManagePullRequest` create; merge **Metin**.

## 6) Çıktı sözleşmesi (kullanıcı sonu)

Türkçe, sinyal. Kazanan adımlar · RUN (çalıştı / auth bekleyen) · Metin P0 URL (fatura + #45 MERGE) · PR URL · damga Europe/Istanbul · Denetim · öğrenim 1 satır.

```text
====== PRONT BAŞLANGICI ======
Holding HQ plugin-ops: keşif(katalog+STATE+grep transcript) → üç kova auth
→ routing(script>skill>docs MCP>auth MCP) → RUN≤8 → kanıt artifact → DUR.
900M RED. Secret/exploit/Canva-mutate/katalog-npm/Convex-backend RED.
needsAuth ASSESS. Fatura stop → dashboard/billing. Merge UI.
====== PRONT SONU ======
```
