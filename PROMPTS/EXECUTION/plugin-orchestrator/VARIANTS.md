# VARIANTS — Plugin Orchestrator (A/B/C/D)

> Damga: 2026-12-11T13:59:18+03:00 Europe/Istanbul  
> Seçim: varsayılan **B**. Kullanıcı “hız” derse A; “derinlik” derse C; “yalnız güvenlik” derse D.

## A — Hızlı smoke (1–2 adam-saat eşdeğeri)
**Ne:** Inventory + 1 skill smoke + hooks dry-run + kısa rapor.  
**Seç:** `secret-hygiene` + `archive-loop`.  
**Yapma:** Yeni JOB_CARDS / top100 / 122 prompt.  
**Başarı:** `ORG/PLUGIN_RUNTIME_INVENTORY.md` güncel · validate GECTI.

## B — Önerilen dengeli dilim (3–6 adam-saat) ★
**Ne:** Inventory → SELECT 5–8 skill → DAG → 1 batch üretim:
- +10 JOB_CARDS skeleton (uncarded)
- Experts DELTA +10 slot (1–2 title) veya citation refresh
- Prompts +5 (mevcut title INDEX)
- Forecast +10
- Slash katalog domain→skill routing satırı güncelle
**Paralel:** LATOS cards ‖ Security citation/read-only ‖ Agency QA not (INBOX boşsa REVISE)  
**Başarı:** DAG dosyası + validate + Metin URL raporu.

## C — Derinlik (8–16 adam-saat)
**Ne:** B + skill `references/` genişletme (3 skill) + talent +5 stub + research web pass.  
**Yapma:** 900M · 633×200 tek tur · CANVA:ON (kapı yoksa).  
**Başarı:** references diff + DIGEST + CALENDAR.

## D — Security-only (ASSESS)
**Ne:** `compliance-mapper` `secret-hygiene` `ethics` hooks · MCP security example allowlist dokümanı.  
**Yapma:** IMPLEMENT pin · exploit.  
**Başarı:** ASSESSMENTS notu · secret_scan 0 yeni hit.

## Karar tablosu
| Koşul | Varyant |
|-------|---------|
| İlk kurulum / “eklentileri çalıştır” | **B** |
| CI kırmızı / hızlı kontrol | A |
| Aylık uzman döngüsü | C (+ CALENDAR) |
| Viral eklenti / secret korkusu | D |

## Anti-pattern’ler (varyantlar ortak)
- 688 slash’i sırayla çağırma
- MCP’yi secrets olmadan “zorla aç”
- Conflict’li PR’ı force-merge
- Aynı `STATE.md`’ye 8 agent yazdırma
