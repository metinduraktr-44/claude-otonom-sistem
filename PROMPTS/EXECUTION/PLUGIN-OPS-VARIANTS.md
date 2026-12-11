# PLUGIN-OPS — 3 varyant + kazanan

Damga: 2026-12-11T11:20:00Z / 14:20+03 Istanbul.  
Koşu: bu oturum, `origin/main` + canlı MCP katalog (152 namespace). Tam 100 OAuth **yapılmadı** (kısıt).

## Skor kartı (bu tur)

| Kriter | routing-first | evidence-first | cost-guard |
|---|---|---|---|
| 900M/900k tek dosya kaçınma | 2 | 2 | 2 |
| Auth-blast kaçınma | 1 | 1 | **2** |
| Bu repo stdlib gerçekliği | 2 | 1 | **2** |
| Kanıt (URL+ts / status) | 1 | **2** | 2 |
| Önceki ajan fatura ölümü (bc-ae9fda6e) | 0 | 0 | **2** |
| CILT12 696 routing | **2** | 1 | 1 |
| **Toplam** | 8 | 7 | **11** |

**Kazanan: cost-guard.** Master, routing tablosunu adım 3 ve evidence kapısını adım 5 olarak **içerir** (hibrit); birincil dur-kalk cost-guard’dır.

---

## V1 — routing-first

**Hipotez:** Her istek `CILT12` domain→skill→MCP katmanından tek birincile düşer.

**Adımlar:** skill adı → `data/skill_envanteri.json` → domain_id → CILT12 satırı → MCP `is_akis_sirasi` → credential yoksa dry-run.

**Bu turda koşu:** CILT12 okundu (696 skill iddiası, mcp=174 tarihsel). Repo `.cursor/skills` = **41** (plugin cache ayrı). Routing tablosu MASTER §3’e işlendi.

**Kırılma:** 152 canlı namespace’in 77’si `needsAuth`. Routing “MCP varsa çağır” derse fatura+OAuth patlar. Convex plugin `loading` iken “backend öner” bu ürün anayasasına aykırı.

**Karar:** tablo olarak al; varsayılan koşu motoru yapma.

---

## V2 — evidence-first

**Hipotez:** Hiçbir kişi/title/makale uydurulmaz; her iddia URL+ts veya `unverified`/org-repo.

**Adımlar:** WebSearch + docs MCP (Elastic, Cloudflare, Mintlify) + GitHub issue/PR + transcript grep. EXPERTS’e isim yazma.

**Bu turda koşu:** MCP spec 2026-07-28 (org `modelcontextprotocol`); Cursor plugins docs; MCP security/authorization; Cloudflare Code Mode token tablosu; Elastic Agent Builder MCP; Mintlify docs MCP vs authed MCP. PR #43 CLOSED, #45 OPEN dirty, CI validate success.

**Kırılma:** Kanıt turu kendi başına çok arama üretir (maliyet). Kişi listesi üretmez — doğru. Tek başına RUN budget’ı korumaz.

**Karar:** citation kuralı MASTER §0/§5.

---

## V3 — cost-guard (kazanan)

**Hipotez:** Verimli kullanım = az çağrı, doğru kova, erken DUR. Önceki ajan unpaid invoice ile düştü.

**Adımlar:** katalog say → 3 kova → ≤8 smoke → yerel validate → DUR. `needsAuth` liste. Canva ready≠mutate. Fatura URL Metin P0.

**Bu turda koşu:** katalog 152 = ready 28 / needsAuth 77 / loading 34 / error 13. Smoke: Elastic-docs, Cloudflare-docs, Mintlify, cursor-github #43/#45, cursor-cloud transcript. `skill_loop.py` main’de yok → SKIP kanıtı. validate.py koşuldu.

**Kanıt neden kazandı:** (1) bc-ae9fda6e usage stop; (2) Cloudflare Code Mode: 2594 native tool ≈1.17M token vs 2 tool ≈1k; (3) kullanıcı kısıtı “tüm 100+ MCP canlı OAuth yok”.

---

## Uygulama notu

Yeni oturum: `PROMPTS/EXECUTION/PLUGIN-OPS-MASTER.md` yapıştır. V1/V2’yi silme; skor saparsa bu dosyayı güncelle (fazlı, tek dosya şişirme yok).

**Dal sözleşmesi (reuse yok):** sonraki koşu `git checkout -b cursor/<descriptive>-6a77` **current `origin/main`**’den. `cursor/plugin-ops-prompt-6a77` yalnız PR #47 oturum dalı — sözleşmede default branch olarak kopyalama.
