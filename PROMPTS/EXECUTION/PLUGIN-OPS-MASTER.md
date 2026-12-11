# PLUGIN-OPS MASTER — Holding HQ işletim sözleşmesi

> Varyant: **cost-guard (kazanan)** + routing tablosu + evidence kapısı  
> Boyut hedefi: 4–12 KiB · 🚩 900k+/900M tek prompt **RED**  
> Damga: 2026-12-11T12:16:00Z = 2026-12-11T15:16:00+03 (Europe/Istanbul)  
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

1. `python3 scripts/validate.py` — **KALDI = DUR**
2. Ethics/secret **scoped** (script `paths` nargs var; arg yoksa default `.` — **çağırma**). New-path = committed ∪ unstaged ∪ staged ∪ untracked; NUL-dedup. Unquoted `$PATHS` **yasak**. Açı köşeli placeholder **verme**.

```bash
set -euo pipefail
plugin_ops_gate_origin_main() {
  if ! git rev-parse --verify origin/main >/dev/null 2>&1; then
    git fetch origin main || { echo "DIFF_FAIL fetch origin/main — DUR (not SKIP)"; return 1; }
    git rev-parse --verify origin/main >/dev/null 2>&1 || {
      echo "DIFF_FAIL origin/main missing after fetch — DUR (not SKIP)"; return 1
    }
  fi
  git merge-base HEAD origin/main >/dev/null || {
    echo "DIFF_FAIL merge-base HEAD origin/main — DUR (not SKIP)"; return 1
  }
}
plugin_ops_collect_paths() {
  local _u f _blob _have_idx _have_head _oids_equal _oid_idx _oid_head
  PATHS_ARR=()
  _PLUGIN_OPS_BLOB_TMPDIR=""
  _u=$(git ls-files -u) || { echo "DIFF_FAIL git ls-files -u — DUR"; return 1; }
  if [ -n "$_u" ]; then
    echo "DIFF_FAIL unmerged (U) — DUR (conflicted; not skip)"
    printf '%s\n' "$_u"
    return 1
  fi
  _zlist=$(mktemp)
  _PLUGIN_OPS_BLOB_TMPDIR=$(mktemp -d) || { echo "DIFF_FAIL mktemp -d — DUR"; return 1; }
  trap 'rm -f "$_zlist"; rm -rf "${_PLUGIN_OPS_BLOB_TMPDIR:-}"' EXIT
  {
    git diff -z --diff-filter=ACMRT --name-only origin/main...HEAD &&
    git diff -z --diff-filter=ACMRT --name-only &&
    git diff -z --diff-filter=ACMRT --cached --name-only &&
    git ls-files -z -o --exclude-standard
  } | awk 'BEGIN{RS="\0";ORS="\0"} NF && !seen[$0]++' >"$_zlist" || {
    echo "DIFF_FAIL committed/worktree name-list — DUR (not SKIP)"; return 1
  }
  mapfile -d '' PATHS_ARR < "$_zlist"
  _tmp=()
  for f in "${PATHS_ARR[@]}"; do
    [ -z "$f" ] && continue
    if [[ -e "$f" || -L "$f" ]]; then
      _tmp+=("$f")
    elif git cat-file -e :"$f" 2>/dev/null || git cat-file -e HEAD:"$f" 2>/dev/null; then
      _have_idx=0
      _have_head=0
      git cat-file -e :"$f" 2>/dev/null && _have_idx=1
      git cat-file -e HEAD:"$f" 2>/dev/null && _have_head=1
      _oids_equal=0
      if [ "$_have_idx" -eq 1 ] && [ "$_have_head" -eq 1 ]; then
        _oid_idx=$(git rev-parse --verify :"$f") || { echo "DIFF_FAIL git rev-parse :$f — DUR"; return 1; }
        _oid_head=$(git rev-parse --verify HEAD:"$f") || { echo "DIFF_FAIL git rev-parse HEAD:$f — DUR"; return 1; }
        if [ -n "$_oid_idx" ] && [ "$_oid_idx" = "$_oid_head" ]; then
          _oids_equal=1
        fi
      fi
      if [ "$_have_idx" -eq 1 ]; then
        _blob=$(mktemp -p "$_PLUGIN_OPS_BLOB_TMPDIR" idx.XXXXXX) || { echo "DIFF_FAIL mktemp idx — DUR"; return 1; }
        git show :"$f" >"$_blob" || { echo "DIFF_FAIL git show index :$f — DUR"; return 1; }
        echo "MATERIALIZE index blob (worktree gone): $f -> $_blob"
        _tmp+=("$_blob")
      fi
      if [ "$_have_head" -eq 1 ] && { [ "$_have_idx" -eq 0 ] || [ "$_oids_equal" -eq 0 ]; }; then
        _blob=$(mktemp -p "$_PLUGIN_OPS_BLOB_TMPDIR" head.XXXXXX) || { echo "DIFF_FAIL mktemp head — DUR"; return 1; }
        git show HEAD:"$f" >"$_blob" || { echo "DIFF_FAIL git show HEAD:$f — DUR"; return 1; }
        echo "MATERIALIZE HEAD blob (worktree gone): $f -> $_blob"
        _tmp+=("$_blob")
      fi
    else
      echo "SKIP missing-on-disk (not in index/HEAD): $f"
    fi
  done
  PATHS_ARR=("${_tmp[@]+"${_tmp[@]}"}")
}
plugin_ops_gate_origin_main || exit 1
plugin_ops_collect_paths || exit 1
if [ ${#PATHS_ARR[@]} -eq 0 ]; then
  echo "SKIP scoped ethics/secret: empty PATHS (diffs succeeded; no disk paths; no blobs)"
else
  ec_ethics=0; python3 scripts/ethics_check.py "${PATHS_ARR[@]}" || ec_ethics=$?
  ec_secret=0; python3 scripts/secret_scan.py "${PATHS_ARR[@]}" || ec_secret=$?
  ec_val=0; python3 scripts/validate.py "${PATHS_ARR[@]}" || ec_val=$?
  if [ "$ec_ethics" -ne 0 ] || [ "$ec_secret" -ne 0 ] || [ "$ec_val" -ne 0 ]; then
    echo "SCAN_FAIL ethics=$ec_ethics secret=$ec_secret validate=$ec_val — DUR"
    exit 1
  fi
fi
```

Boş `PATHS_ARR` yalnız **git/rev-parse/pipefail 0** ve **hiç blob materialize yok** iken `SKIP`. Failed listing → `DIFF_FAIL` + **DUR**; skip-as-clean **yok**.  
`--diff-filter=ACMRT`: T (typechange) diskte veya blob’da taranır — T yolu **atlanmaz**. Unmerged `U`: `git ls-files -u` dolu → `DIFF_FAIL` DUR (conflicted gate skip yok; SCAN_FAIL de kabul).  
Disk `[[ -e $p || -L $p ]]` (dangling symlink dahil) → path taranır (worktree). Missing-on-disk ama `git cat-file -e :$p` veya `HEAD:$p` → **SKIP yok**. Index+HEAD varsa `git rev-parse :$p` vs `HEAD:$p`; OID aynı → tek `mktemp`; farklı veya emin değil → **iki** unique temp, ikisi PATHS_ARR. Path flatten (`tr /_`) **yok**. `mktemp -d` + EXIT `rm -rf`. Missing ve index/HEAD yok (gerçek silme) → skip path, **NOT** `DIFF_FAIL`. `DIFF_FAIL` yalnız git/rev-parse/pipefail fail. Rename hedefi diskte varsa taranır.  
Scanners + `validate.py`: argv’de yoksa **KALDI** (fail-closed). `ec_ethics`/`ec_secret`/`ec_val` herhangi KALDI → snippet **exit 1** (`validate` GECTI maskelemez).  
Repo-wide unscoped tarama = isteğe bağlı **baseline log**; DUR tetiklemez.
3. `python3 scripts/skill_loop.py --dry-run` — dosya yoksa **SKIP + kanıt** (`NO_SKILL_LOOP_ON_MAIN`)

Harici (docs, read-only): `GetDynamicTools` katalog; 1× Elastic-docs `search_docs`; 1× Cloudflare-docs search; 1× Mintlify `search_mintlify`; 1× GitHub issue/PR kanıt.

**DUR:** unpaid invoice · `DIFF_FAIL` · **new-path** ethics KALDI · NEW-PATH `secret_scan.py` / hygiene hit: Anthropic `sk-ant-`, OpenRouter, Slack, Bearer, AWS AKIA, PEM, GitHub PAT — **veya** new-path’te pre-existing olmayan secret_scan hit. Değer yok.  
**İstisna (dosya-wide ignore YOK):** yalnız `uretim/OPENROUTER.md` ve `docs/CILT14-CURSOR-GIGA-SECURITY.md` içinde **origin/main’de zaten duran** pattern = log + devam. Aynı dosyada `git diff origin/main...HEAD -- <path>` ile **eklenen** live-looking secret → **DUR**.  
**DUR değil:** unscoped pre-existing (yalnız o iki dosyadaki eski satırlar) — log + devam **eğer** `validate.py` GECTI ve `DIFF_FAIL` yok.

## 5) Kanıt → DUR

Yaz: `/opt/cursor/artifacts/validate.log` · `mcp-namespace-catalog.txt` · smoke notu.  
Repo: `PROMPTS/EXECUTION/` (bu sözleşme) · `RESEARCH/YYYY-MM-DD_*.md` (URL+ts) · `uretim/TEK-SAYFA-IS-LISTESI.md`.  
Zincir: AUDIT_LOG.jsonl + BILGI_TABANI.md tek satır öğrenim.  
PR: **yeni oturum** `git fetch origin main && git checkout -b cursor/<descriptive>-6a77 origin/main` (current `origin/main`). Bu PR’ın dalı `cursor/plugin-ops-prompt-6a77` **sözleşme varsayılanı değil** — reuse yok. `ManagePullRequest` create; merge **Metin**.

## 6) Çıktı sözleşmesi (kullanıcı sonu)

Türkçe, sinyal. Kazanan adımlar · RUN (çalıştı / auth bekleyen) · Metin P0 = **canlı** `gh pr list` (`--state open`, MERGEABLE/CONFLICTING) + fatura URL · PR URL · damga Europe/Istanbul · Denetim · öğrenim 1 satır.  
#45 **dondurulmaz.** Örnek: açık skill-loop PR varsa URL; merged ise **ONAYLANAN**.

```text
====== PRONT BAŞLANGICI ======
Holding HQ plugin-ops: keşif(katalog+STATE+grep transcript) → üç kova auth
→ routing(script>skill>docs MCP>auth MCP) → RUN≤8 → kanıt artifact → DUR.
900M RED. Secret/exploit/Canva-mutate/katalog-npm/Convex-backend RED.
needsAuth ASSESS. Fatura stop → dashboard/billing. Merge UI.
====== PRONT SONU ======
```
