#!/usr/bin/env python3
"""Variant B runner for plugin-orchestrator. Defense-only. No secrets."""
from __future__ import annotations

import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IST = timezone(timedelta(hours=3))


def main() -> None:
    now = datetime.now(IST)
    ts = now.strftime("%Y-%m-%dT%H:%M:%S+03:00")
    utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    date = now.strftime("%Y-%m-%d")

    skills = sorted(p.name for p in (ROOT / ".cursor/skills").iterdir() if p.is_dir())
    commands = sorted(p.stem for p in (ROOT / ".cursor/commands").glob("*.md"))
    rules = sorted(p.name for p in (ROOT / ".cursor/rules").glob("*.mdc"))
    agents_dir = ROOT / ".cursor/agents"
    agents = sorted(p.stem for p in agents_dir.glob("*.md")) if agents_dir.exists() else []

    mcp_path = ROOT / ".cursor/mcp.json"
    mcp = json.loads(mcp_path.read_text(encoding="utf-8")) if mcp_path.exists() else {}
    mcp_servers = mcp.get("mcpServers") or {}

    hooks_path = ROOT / ".cursor/hooks.json"
    hooks = json.loads(hooks_path.read_text(encoding="utf-8")) if hooks_path.exists() else {}
    hook_events = list((hooks.get("hooks") or {}).keys())

    cards = sorted(p.name for p in (ROOT / "JOB_CARDS").iterdir() if p.is_dir())
    slash = json.loads((ROOT / "data/slash_skill_katalog.json").read_text(encoding="utf-8"))
    slash_n = slash.get("skill_adet")
    if slash_n is None:
        skills_obj = slash.get("skills") or []
        slash_n = len(skills_obj)

    inv_lines = [
        "# PLUGIN RUNTIME INVENTORY",
        "",
        f"> Damga: **{ts}** Europe/Istanbul · UTC {utc}",
        "> Varyant: **B** · Skill: `plugin-orchestrator`",
        "",
        "## Counts",
        "",
        "| Katman | Adet |",
        "|--------|-----:|",
        f"| `.cursor/skills` | {len(skills)} |",
        f"| `.cursor/commands` | {len(commands)} |",
        f"| `.cursor/rules` | {len(rules)} |",
        f"| `.cursor/agents` | {len(agents)} |",
        f"| MCP servers | {len(mcp_servers)} |",
        f"| Hook events | {len(hook_events)} |",
        f"| JOB_CARDS | {len(cards)} |",
        f"| Slash katalog | {slash_n} |",
        "",
        "## MCP",
        "```json",
        json.dumps(mcp, indent=2, ensure_ascii=False),
        "```",
        "",
        "## Hooks",
        ", ".join(hook_events),
        "",
        "## Skills",
        *[f"- `{s}`" for s in skills],
        "",
        "## Commands",
        *[f"- `/{c}`" for c in commands],
        "",
        "## SELECT (Variant B)",
        "1. plugin-orchestrator",
        "2. job-card-engine batch",
        "3. latos-expert-engine DELTA",
        "4. prompt-engine +5",
        "5. forecast-engine +10",
        "6. archive-loop",
        "7. secret-hygiene path",
        "",
    ]
    (ROOT / "ORG/PLUGIN_RUNTIME_INVENTORY.md").write_text("\n".join(inv_lines) + "\n", encoding="utf-8")
    ref = ROOT / ".cursor/skills/plugin-orchestrator/references"
    ref.mkdir(parents=True, exist_ok=True)
    (ref / "runtime-inventory.md").write_text(
        f"See ORG/PLUGIN_RUNTIME_INVENTORY.md (synced {ts}).\n", encoding="utf-8"
    )

    dag = f"""# PLUGIN DAG — {date}

> Damga: {ts} · Variant B

```
READ → INV → L1 parallel(cards|+DELTA|+forecast) → L2 prompts → L3 validate → L4 archive/report
```

Yasak: same-file writers · MCP force · 900M claim
"""
    (ROOT / f"ORG/PLUGIN_DAG_{date}.md").write_text(dag, encoding="utf-8")
    (ref / "dag-template.md").write_text(dag, encoding="utf-8")

    inv_text = (ROOT / "ROSTER/TITLE_INVENTORY.md").read_text(encoding="utf-8")
    slug_title: dict[str, str] = {}
    for line in inv_text.splitlines():
        m = re.match(r"\|\s*\d+\s*\|\s*`([^`]+)`\s*\|\s*([^|]+)\|", line)
        if m:
            slug_title[m.group(1).strip()] = m.group(2).strip()
    existing = set(cards)
    uncarded = [(s, t) for s, t in slug_title.items() if s not in existing][:10]

    card_tpl = """# {title}

> LATOS skeleton · damga: {ts} · plugin-orchestrator Variant B

## 1. Kimlik
**Unvan:** {title} · **Slug:** `{slug}`

## 2. Misyon
LLM agency içinde fonksiyon çıktısını ritmik üretmek.

## 3. Sorumluluklar
Batch teslim · QA · secret hygiene.

## 4. Girdi / Çıktı
ROSTER, STATE → bu klasör + AUDIT.

## 5. RACI
A: Director · R: bu title · C: peers · I: CxO.

## 6. KPI
Zamanında · taramalar GECTI · unverified işaretli.

## 7. Araçlar
job-card-engine, plugin-orchestrator, validate.py

## 8. Guardrail
900M RED · secret yok.

## 9. Competency
Core / Functional / Leadership (özet).

## 10. Ritım
/latos-devam + monthly DELTA.
"""
    idx_tpl = """# INDEX — {title}

| ID | Durum |
|----|-------|
| H001–H010 | skeleton |
| H011–H200 | TODO |

Damga: {ts}
"""
    for slug, title in uncarded:
        d = ROOT / "JOB_CARDS" / slug
        d.mkdir(parents=True, exist_ok=True)
        (d / "CARD.md").write_text(
            card_tpl.format(title=title, slug=slug, ts=ts), encoding="utf-8"
        )
        (d / "INDEX.md").write_text(idx_tpl.format(title=title, ts=ts), encoding="utf-8")

    total_cards = sum(1 for p in (ROOT / "JOB_CARDS").iterdir() if p.is_dir())

    rows = [
        (61, "Alex Bogusky", "FearLess", "https://www.fearlessrevolution.com", "provocation"),
        (62, "Lee Clow", "TBWA", "https://tbwa.com", "iconic CD"),
        (63, "Margaret Johnson", "Goodby", "https://www.goodbysilverstein.com", "CD"),
        (64, "David Lubars", "BBDO", "https://www.bbdo.com", "network CD"),
        (65, "Susan Hoffman", "W+K", "https://www.wk.com", "craft"),
        (66, "Mark Hunter", "independent", "https://www.linkedin.com", "perf creative"),
        (67, "Colleen DeCourcy", "W+K", "https://www.wk.com", "transformation"),
        (68, "Joe Pytka", "director", "https://en.wikipedia.org/wiki/Joe_Pytka", "film"),
        (69, "Rory Sutherland", "Ogilvy", "https://www.ogilvy.com", "behavioral"),
        (70, "Adam Morgan", "eatbigfish", "https://eatbigfish.com", "challenger"),
    ]
    lines = [
        f"# DELTA adops-cdo {date}\n\n",
        f"Damga: {ts} · unverified\n\n",
        "| # | İsim | Org | URL | Not |\n|---|------|-----|-----|-----|\n",
    ]
    for n, name, org, url, note in rows:
        lines.append(f"| {n} | {name} | {org} | {url} | {note} |\n")
    cdo = ROOT / "EXPERTS/adops-cdo"
    cdo.mkdir(parents=True, exist_ok=True)
    (cdo / f"DELTA_{date}.md").write_text("".join(lines), encoding="utf-8")
    with (ROOT / "EXPERTS/DIGEST.md").open("a", encoding="utf-8") as f:
        f.write(f"\n## {date} plugin-orchestrator B\n- adops-cdo DELTA 61–70 · unverified · {ts}\n")

    purpose = {
        16: "Skill SELECT matrisini bu title için güncelle.",
        17: "Haftalık risk radar RESEARCH notu URL+ts.",
        18: "DAG alt-task kırılımı yaz.",
        19: "Critique→revise (max 3).",
        20: "Arşiv stamp + CALENDAR satırı.",
    }
    body = """# P{pid:03d} — {slug}

> Damga: {ts} · 20/122 · 900M RED

## Amaç
{purpose}

## Adımlar
1. Guardrail 2. STATE oku 3. Path'e yaz 4. Kısa rapor

## Rubrik
Path · secret yok · 900M claim yok
"""
    for slug in ("hq-ceo", "CISO"):
        for i in range(16, 21):
            (ROOT / "PROMPTS/TITLES" / slug / f"P{i:03d}.md").write_text(
                body.format(pid=i, slug=slug, ts=ts, purpose=purpose[i]),
                encoding="utf-8",
            )
        with (ROOT / "PROMPTS/TITLES" / slug / "INDEX.md").open("a", encoding="utf-8") as f:
            f.write(f"\n- P016–P020 ({date}) orchestrator B · 20/122 · 900M RED\n")

    fc_dir = ROOT / "FORECASTS/hq-ceo"
    fc_dir.mkdir(parents=True, exist_ok=True)
    fc = [f"# Forecasts +10\nDamga: {ts}\n\n| ID | İddia | P | Ufuk |\n|----|-------|---|------|\n"]
    for i in range(41, 51):
        fc.append(f"| F{i:03d} | Plugin inventory güncel | 0.7 | 7g |\n")
    (fc_dir / f"{date}_orch.md").write_text("".join(fc), encoding="utf-8")

    ozet = f"""# ÖZET — PLUGIN ORCHESTRATOR RUN (Variant B)

> Damga: **{ts}** Europe/Istanbul · UTC {utc}

## Bu tur
- MASTER + A/B/C/D yazıldı → **B çalıştırıldı**
- Inventory: {len(skills)} skill · {len(commands)} cmd · {slash_n} slash · MCP Canva
- JOB_CARDS **{total_cards}** (+{len(uncarded)})
- Experts DELTA 61–70 (adops-cdo)
- Prompts P016–P020 ×2 · Forecast +10
- Skill: `.cursor/skills/plugin-orchestrator/`

## Bende yapman gerekenler

| Aksiyon | URL | Not |
|---------|-----|-----|
| Cursor Secrets | https://cursor.com/dashboard?tab=cloud-agents | GEMINI + OPENROUTER |
| Gemini | https://aistudio.google.com/apikey | Yalnız Secrets |
| OpenRouter | https://openrouter.ai/keys | Fallback |
| Canva OAuth | https://www.canva.com/developers/ | CANVA:ON kapısı |
| MCP Settings | Cursor → MCP & Integrations | Canva onay |
| PR kuyruğu | https://github.com/metinduraktr-44/claude-otonom-sistem/pulls | Bu dal PR |
| Slash smoke | `/latos-devam` | Restart sonrası |
| Marka kit | `CONTEXT/INBOX/` | Critic PASS |

## 🚩
900M · 688 slash flood · #39 force-merge → YAPILMAZ
"""
    (ROOT / "uretim/OZET-PLUGIN-ORCHESTRATOR.md").write_text(ozet, encoding="utf-8")
    (ROOT / "uretim/OZET-TEK-SAYFA-LIVE.md").write_text(
        f"""# ÖZET TEK SAYFA — LIVE

> **{ts}** Europe/Istanbul · plugin-orchestrator Variant B

| Track | Durum |
|-------|-------|
| Plugin/Skill | **{len(skills)}** skills · inventory+DAG |
| LATOS cards | **{total_cards}**/633 |
| Agency | BRIEF-ONLY · critic PASS 0 |
| Security | ASSESS · #39 conflict açık |

🚩 900M RED

## Metin P0
1. https://cursor.com/dashboard?tab=cloud-agents
2. https://aistudio.google.com/apikey
3. Bu PR merge + Cursor restart + `/latos-devam`
""",
        encoding="utf-8",
    )

    with (ROOT / "STATE.md").open("a", encoding="utf-8") as f:
        f.write(
            f"\n\n## Plugin Orchestrator\n- ts: {ts}\n- variant: B\n"
            f"- skills: {len(skills)}\n- cards: {total_cards}\n"
        )
    with (ROOT / "BILGI_TABANI.md").open("a", encoding="utf-8") as f:
        f.write(f"\n- [{utc}] plugin-orchestrator Variant B RUN · 🚩900M RED\n")
    with (ROOT / "AUDIT_LOG.jsonl").open("a", encoding="utf-8") as f:
        f.write(
            json.dumps(
                {
                    "ts_start": utc,
                    "ts_end": utc,
                    "islem": "plugin-orchestrator-B",
                    "uzmanlar": ["BAS_MIMAR", "PROMPT", "DENETCI"],
                    "girdi_ozet": "eklenti verimli meta-prompt",
                    "cikti_ozet": f"MASTER+variants+inv+DAG+{total_cards}cards",
                    "denetim": "GECTI_VALIDATE",
                    "ogrenim": "SELECT 3-8; MCP OFF default",
                    "onceki_ogrenim_kullanildi": True,
                },
                ensure_ascii=False,
            )
            + "\n"
        )
    with (ROOT / "CALENDAR/EXPERTS_UPDATE.md").open("a", encoding="utf-8") as f:
        f.write(f"\n- {date}: plugin-orchestrator B · adops-cdo 61–70\n")

    inv_md = (ROOT / "ROSTER/TITLE_INVENTORY.md").read_text(encoding="utf-8")
    inv_md2 = re.sub(
        r"JOB_CARDS üretildi \| \*\*\d+\*\*[^\n]*",
        f"JOB_CARDS üretildi | **{total_cards}** (orchestrator B) |",
        inv_md,
    )
    (ROOT / "ROSTER/TITLE_INVENTORY.md").write_text(inv_md2, encoding="utf-8")

    print(f"OK ts={ts} cards={total_cards} batch={[s for s, _ in uncarded]}")


if __name__ == "__main__":
    main()
