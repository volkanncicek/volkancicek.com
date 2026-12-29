---
name: linkedin-yazisi
description: Yayımlanmış bir blog yazısından LinkedIn gönderisi üretir; Volkan'ın gönderi formatını (vuruş ilk satırda, kısa paragraflar, ok işaretli link, hashtag'ler) uygular ve takvim çelişkisi ile kanonik URL tuzaklarından kaçınır. Kullanıcı "LinkedIn yazısı hazırla", "bunu LinkedIn'de paylaşalım", "gönderi yaz" dediğinde kullanın.
allowed-tools: Read, Grep, Glob, Bash
---

> Bu dosya bilerek Türkçedir: reposu da hedef kitlesi de Türkçe. `~/.claude/rules/writing.md` içindeki belgelenmiş istisna budur, İngilizceye çevirme.

Blog yazısından LinkedIn gönderisi üret. Önce yazıyı oku, sonra taslağı sun ve onay bekle.

## Volkan'ın formatı

Mevcut gönderilerinin ortak deseni: somut ve kişisel bir açılış, kısa paragraflar (bir-iki cümle), ortada bir kırılma cümlesi, "yazdım" ile kapanış, `→` işaretli link, beş-yedi hashtag. Yaklaşık 150-250 kelime.

## Vuruş ilk satırda olmalı

LinkedIn ilk iki-üç satırdan sonrasını "daha fazla göster" arkasına saklıyor. Kancanın orada tamamlanması gerekiyor.

Kurulum değil, sonuç ile başla. "Serinin ilk yazısında Windsurf'ü örnek göstermiştim" zayıftır, çünkü vuruş ikinci cümlede kalır. "Windsurf öldü. Gemini CLI kapandı. AutoGen bakım moduna alındı." güçlüdür, çünkü ilk satırda gerilim var ve okuyucu tıklamadan kapatamıyor.

## Dil

**Em dash (—) kullanma.** Türkçe metinde yasak; iki nokta, noktalı virgül, virgül ya da cümleyi bölerek yaz. Bu, Volkan'ın en net kuralı.

Cümleler kısa ve bildirimsel olsun. Danışman dili ("şu üç adımı izleyin") ve pazarlama dili ("devrim niteliğinde") kullanma.

## İki tuzak

**Takvim çelişkisi.** Blog yayın tarihi ile LinkedIn'de paylaşma tarihi farklı. "Beş ay önce yazdım" dersen ve okuyucu feed'de "2mo" görürse çelişki doğar. Süreyi okuyucunun feed'inden değil, anlattığın olgunun kendisinden ölç: "Windsurf dört ay sonra öldü" güvenlidir, çünkü aracın ömrünü ölçüyor, okuyucunun ne zaman gördüğünü değil.

**Kanonik URL.** Linki `.html` uzantısı olmadan ver: `https://volkancicek.com/blog/<slug>`. Uzantılı hali yönlendirmeye giriyor ve LinkedIn önizlemesini bozabiliyor. Sayfanın kendi `og:url` etiketi de uzantısız.

## Görsel

Yazının frontmatter'ında `Image:` alanı yoksa LinkedIn önizlemesi sitenin jenerik görseline düşer. Varsa, o görselin 1200x630 (1.91:1) olduğunu doğrula.

Yayımlanmış bir görselin üstüne yazma; LinkedIn onu kendi CDN'ine kopyalıyor ve aynı URL'de içerik değişince eskisini göstermeye devam ediyor. Değişiklik gerekiyorsa yeni dosya adı ver.

Paylaşmadan önce LinkedIn Post Inspector'a kanonik URL'yi girip "Inspect"e basmak önbelleği temizler.

## Hashtag

Beş ile yedi arası, konuya özgü. Yazının kendi konusuna göre seç; her gönderiye aynı etiketleri yapıştırma.
