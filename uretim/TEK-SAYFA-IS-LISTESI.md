# TEK SAYFA İŞ LİSTESİ — 2026-12-11 (Europe/Istanbul)

Damga: 2026-12-11T14:20:00+03 · UTC 11:20Z  
Repo: `metinduraktr-44/claude-otonom-sistem` · Dal: `cursor/plugin-ops-prompt-6a77` (bu PR; sonraki oturum reuse yok)

## Metin yapacaklar (URL + not)

| P | İş | URL | Not |
|---|---|---|---|
| P0 | **Fatura / usage** | https://cursor.com/dashboard/billing | Önceki ajan `bc-ae9fda6e` unpaid invoice ile durdu. Öde/limit açmadan Cloud Agent kesilir. |
| P0 | **canlı PR listesi** | `gh pr list --state open` | Anlık 2026-12-11: #45 OPEN dirty. **Dondurma yok** — merged ise ONAYLANAN; yeni skill-loop PR varsa onun URL’i. MERGEABLE/CONFLICTING öncelik. |
| P1 | #45 conflict vs main | aynı PR | main `6cbdbbb4` (2026-12-11 holding-konsolide) sonra dirty. |
| P1 | Gemini key | https://aistudio.google.com/apikey + Cursor Secrets | Chate yapıştırma. |
| P2 | Canva OAuth | Cursor Settings → MCP | Yalnızca `CANVA:ON` sonrası. Şimdi BRIEF-ONLY. |
| P2 | MCP OAuth (77 needsAuth) | Cursor Settings → MCP | Toplu authorize yok; iş geldikçe. |

## Ajan iş (bu tur)

- Plugin-ops MASTER + 3 varyant + RESEARCH URL+ts.
- RUN: validate + MCP katalog 152 + docs smoke (Elastic, Cloudflare, Mintlify) + GitHub #43/#45.
- `skill_loop.py` **main’de yok** → SKIP (dosya #45’te).
- Canva/Gmail/Notion mutate **yok**.
- Merge #45 **yapılmadı** (403).

## Onay kapısı

| Kapı | Durum |
|---|---|
| #43 CLOSE | **CLOSED** (2026-11-27) — tekrar yok |
| #45 MERGE | **Metin UI** — ajan yapamaz |
| CANVA:ON | WAIT |
| 72 rol-kart restore | WAIT |
| Top-100 kişi yayın | WAIT (uydurma yok) |

## Roadmap (ajan, adam-saat değil)

1. Metin fatura + canlı `gh pr list` P0 (o an açık skill-loop varsa MERGE; merged ise ONAYLANAN).
2. Merge sonrası `skill_loop --dry-run` main’de.
3. Plugin-ops PR merge.
4. Auth’lu MCP tek tek (işe göre), blast yok.
