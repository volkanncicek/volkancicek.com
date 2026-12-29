---
name: yayin-oncesi
description: Pelican blog yazısını yayımlamadan önce denetler; production build alır, tüm linkleri HTTP ile tarar, frontmatter eksiklerini ve og:image'ı kontrol eder, Türkçe metinde em dash arar, ürün adlarının hâlâ güncel olduğunu ve tarih aritmetiğinin tuttuğunu doğrular. Bir content/posts/*.md dosyası yazıldığında veya düzenlendiğinde, commit ya da push'tan önce kullanın. Kullanıcı "yazıyı denetle", "yayına hazır mı", "linkleri kontrol et", "commit'leyelim mi" dediğinde de tetiklenir.
allowed-tools: Read, Grep, Glob, Bash, Edit, Agent
---

> Bu dosya bilerek Türkçedir: reposu da hedef kitlesi de Türkçe. `~/.claude/rules/writing.md` içindeki belgelenmiş istisna budur, İngilizceye çevirme.

Yayımlanacak yazıyı bu sırayla denetle. Her adımın çıktısını göster; geçti/kaldı diye özetle. Hiçbir şeyi tahmin etme, hepsini komutla ölç.

Denetlenecek yazı belli değilse, `git status` ile değişmiş ya da yeni eklenmiş `content/posts/*.md` dosyasını bul.

## 1. Production build

```bash
uv run pelican content -s publishconf.py
```

`publishconf.py` şart — `pelicanconf.py` dev içindir, `SITEURL=""` olduğu için feed'leri ve mutlak linkleri bozar. Uyarı çıkarsa raporla.

## 2. Frontmatter tam mı

Zorunlu alanlar: `Title`, `Date`, `Category`, `Tags`, `Slug`; Türkçe yazıda ayrıca `Lang: tr`. `Slug` eksikse Pelican Türkçe karakterlerden bozuk URL üretir.

`Image` alanı eksikse **LinkedIn önizlemesi sitenin jenerik görseline düşer.** Yazının kendi görseli yoksa yazara sor: görsel üretilsin mi, yoksa bilerek mi boş bırakıldı?

## 3. Em dash ve Türkçe olmayan yapılar

```bash
grep -c '—' content/posts/<dosya>.md
```

**Sıfır olmalı.** Yazarın diğer yazılarında hiç em dash yok; onun yerine iki nokta, noktalı virgül, virgül, parantez ya da cümleyi bölmek kullanılıyor. Bulursan her birini bağlamına uygun alternatifle değiştirmeyi öner.

Ayrıca şunları ara: "ve"den önce virgül (İngilizce Oxford comma kalıntısı), gereksiz edilgen çatı, "-ebilir" yığılması, kök tekrarı ("kimliğiyle kimlik doğrular" gibi).

## 4. Linkler

Yazıdaki her linkin HTTP durumunu kontrol et:

```bash
grep -oh 'https\?://[^)]*' content/posts/<dosya>.md | sed 's/[.,;]$//' | sort -u | while read -r u; do
  echo "$(curl -s -o /dev/null -w '%{http_code}' -L --max-time 20 -A 'Mozilla/5.0' "$u")  $u"
done | sort
```

404 kabul edilemez. 403 genelde bot engelidir (Gartner, Microsoft, Medium, Fast Company böyle davranır) — linkin geçerli olduğunu tarayıcıdan teyit et, sorun değil.

İç linkleri de kontrol et: `/blog/<slug>` biçimindeki bağlantıların gerçek bir yazıya denk geldiğini `content/posts/` altında doğrula.

## 5. Ürün ve araç referansları hâlâ geçerli mi

Bu blogun konusu AI araçları ve o alan hızla ölüyor. Yazıda adı geçen her ürün için hâlâ var mı diye bak. Yaşanmış örnekler: Windsurf → Devin Desktop (Haziran 2026), Gemini CLI → Antigravity CLI (Haziran 2026), AutoGen → bakım modu (Nisan 2026).

Eski yazılara verilen iç linkler de bu yüzden bayatlar; yazı eski bir yazıya atıf yapıyorsa oradaki ürün adının hâlâ doğru olduğunu kontrol et.

## 6. Tarih aritmetiği

"Beş ay önce", "dört ay sonra" gibi ifadeleri **hesapla**, gözle kestirme:

```bash
python -c "
from datetime import date
a=date(2026,2,10); b=date(2026,7,14)
print((b-a).days, 'gun =', round((b-a).days/30.44,1), 'ay')"
```

Frontmatter'daki `Date` ile metin içindeki "bugün itibarıyla" tipi damgaların tutarlı olduğunu doğrula. Canlı rakam veriyorsan (GitHub yıldızı gibi) `gh api` ile tazele.

## 7. Mermaid diyagramı varsa tema satırı

Koyu temada doğru görünmesi için `%%{init: ...}%%` bloğu şart. Referans olarak `content/posts/dgx-spark-ekip-icin-inference-merkezi.md` içindeki bloğu kullan; aynısını kopyala.

## 8. og:image doğru mu

Build sonrası çıktıyı kontrol et:

```bash
grep -o '<meta property="og:image"[^>]*>' output/blog/<slug>.html
```

`og-image.png` çıkıyorsa bu fallback demektir, yazının kendi görseli yok. Görsel varsa: 1.91:1 oranında (ideal 2400x1260), PNG, 5 MB altında olmalı. Metin içeren görsellerde PNG şart — JPEG metni bulanıklaştırır.

**Görsel bir kez yayımlandıktan sonra üstüne yazma.** LinkedIn görseli kendi CDN'ine kopyalıyor; aynı URL'de içeriği değiştirirsen eski kopyayı göstermeye devam eder. Değişiklik gerekiyorsa yeni bir dosya adı ver.

## 9. Olgusal doğrulama

Yazıda rakam, tarih, sürüm ya da tırnak içi alıntı varsa `source-verifier` subagent'ını çalıştır. Alıntılar birebir eşleşmeli; eşleşmiyorsa tırnak kalkmalı.

## Kapanış

`output/` dizinini **asla** commit'leme, `.gitignore`'da kalmalı.

Sonuçları özetle ve net söyle: yayımlanabilir mi, yoksa önce düzeltilmesi gereken ne var?
