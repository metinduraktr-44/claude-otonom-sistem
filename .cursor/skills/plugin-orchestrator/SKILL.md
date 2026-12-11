---
name: plugin-orchestrator
description: "Use when enabling, routing, or efficiently running Cursor skills, slash commands, hooks, and MCP plugins in this holding repo; builds inventory, DAG, and phased skill selection. Prefer over calling all 688 slash skills."
---

# Plugin Orchestrator

# GUARDRAIL AKTİF — savunma-only, secret-redakte, exploit-yok

## When
- User asks to run/use all plugins/skills/MCP efficiently
- Meta-prompt / orchestrator / eklenti routing
- After adding many skills; need SELECT not flood

## Do
1. Read `PROMPTS/EXECUTION/plugin-orchestrator/MASTER.md` + `VARIANTS.md`
2. Default **Variant B** unless user picks A/C/D
3. Follow MASTER loop: READ → INVENTORY → SELECT → DAG → EXECUTE → VALIDATE → ARCHIVE → REPORT
4. Progressive detail: `references/runtime-inventory.md`, `references/dag-template.md`
5. Hybrid: if this skill not loaded, apply MASTER.md inline — same output paths

## Don't
- Invoke all 688 slash skills
- Enable MCP without `${VAR}` / OAuth
- Claim 900M char prompts done
- Parallel-write the same file

## Outputs
- `ORG/PLUGIN_RUNTIME_INVENTORY.md`
- `ORG/PLUGIN_DAG_YYYY-MM-DD.md`
- `uretim/OZET-PLUGIN-ORCHESTRATOR.md`
