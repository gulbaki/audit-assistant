# Audit Assistant

[**Claude için ZIP’i indir**](https://github.com/gulbaki/audit-assistant/releases/latest/download/audit-assistant.zip) · [English](README.en.md) · [Skill’i incele](skills/audit-assistant/SKILL.md)

Banka ve muhasebe kayıtlarının toplamı aynıysa tüm ödemeler eşleşmiş midir? Paketteki örnek denetimde iki tarafta da **6.500 TL** görünüyor. Ancak bir ödeme yalnızca bankada, bir diğeri yalnızca muhasebede yer alıyor.

Audit Assistant, dört denetim işini tek bir Claude Skill’inde toplar. Türkçe veya İngilizce sorabilirsin. İsteğine göre ilgili yöntemleri seçer ve bulguları kaynak kayıtlarla ilişkilendirir.

## Kurulum

1. [audit-assistant.zip](https://github.com/gulbaki/audit-assistant/releases/latest/download/audit-assistant.zip) dosyasını indir ve sıkıştırılmış halde bırak. GitHub’ın **Code → Download ZIP** seçeneği tüm depoyu içerir.
2. [Claude → Plugins](https://claude.ai/plugins) sayfasında **Add → Upload plugin** ile dosyayı yükle. Eski arayüzde **Customize → Skills → + → Create skill → Upload a skill** yolunu kullan.
3. Skill’in etkin olduğunu kontrol et. Yeni bir sohbette aşağıdaki isteği dene.

> Audit Assistant ile örnek denetimi çalıştır. Eşleşmeyen ödemeleri, onay zamanlarını ve bütçe sapmasını tek tabloda göster. Hangi belgeleri istemeliyim?

Örnek için dosya yüklemen gerekmez. Paketteki [muhasebe kayıtları](skills/audit-assistant/assets/demo-ledger.csv) ve [banka hareketleri](skills/audit-assistant/assets/demo-bank.csv) kurgusaldır.

<details>
<summary>Örnek denetimin sonucunu kontrol et</summary>

| Kontrol | Beklenen sonuç |
| --- | --- |
| Kayıt eşleştirme | Her kaynakta 6 işlem var. 5 çift eşleşiyor. Yalnızca muhasebede P-04, yalnızca bankada P-07 var. |
| Açık tutar | İki tarafta da 350 TL açık. Net fark 0 TL, brüt açık tutar 700 TL. Açılış ve kapanış bakiyeleri olmadan tam bakiye mutabakatı yapılamaz. |
| Örneklem | 1.000 TL ve üzerindeki 3 muhasebe kaydı seçiliyor. Toplam 5.050 TL. |
| Onay zamanı | P-01 zamanında onaylanmış. P-02 için onay ödemeden 45 dakika sonra kaydedilmiş. P-05 için onay zamanı eksik. |
| Bütçe | 6.500 TL gider, 6.000 TL bütçeyi 500 TL aşıyor. Olumsuz sapma %8,33. |

Öncelikle P-04 ve P-07 için banka dekontlarını ve kayıt referanslarını, P-02 ve P-05 için onay geçmişini iste. Açık kalemler tek başına zarar veya suistimal kanıtı sayılmaz.

</details>

## Kendi dosyalarınla kullan

| İş | Örnek istek |
| --- | --- |
| [Denetim ve örneklem](skills/audit-assistant/references/audit-support.md) | “Ödeme listesindeki benzersiz işlem numaralarını kontrol et. 20 kaydı rastgele seç ve seçimi tekrar edebilmem için yöntemi belgele.” |
| [İç kontrol ve SOX testi](skills/audit-assistant/references/sox-testing.md) | “Satın alma prosedürünü onay kayıtlarıyla karşılaştır. Eksik kanıtları, doğrulanmış ihlallerden ayrı göster.” |
| [Mutabakat](skills/audit-assistant/references/reconciliation.md) | “Ekstre ve muhasebe kayıtlarını işlem numarası, para birimi ve tutara göre eşleştir. Mükerrer adayları açık bırak.” |
| [Sapma analizi](skills/audit-assistant/references/variance-analysis.md) | “Bütçeyle gerçekleşeni karşılaştır. Fiyat ve miktar etkilerini hesapla, açıklanamayan farkı ayrı yaz.” |

Kurumun onayladığı yöntemi, eşiği ve dönemi belirt. Yalnızca paylaşma yetkin olan verileri kullan. Çıktılar uzman incelemesine sunulan taslaklardır. Pakette ayrıca bir [çalışma kağıdı şablonu](skills/audit-assistant/assets/workpaper.md) bulunur.

## Claude Code

ZIP içindeki `audit-assistant` klasörünü kişisel kullanım için `~/.claude/skills/` altına, tek proje için `.claude/skills/` altına çıkar. Klasörün doğrudan içinde `SKILL.md` olmalı. Claude Code’da `/audit-assistant örnek denetimi çalıştır` yaz.

Kurulum seçeneği görünmüyorsa [Claude yardımındaki](https://support.claude.com/en/articles/12512180-use-skills-in-claude) kod çalıştırma ve kurum izinlerini kontrol et. [Claude Code belgeleri](https://code.claude.com/docs/en/skills) de yerel kurulum yollarını açıklıyor.

## Kaynak ve lisans

Anthropic’in dört finans Skill’inden bağımsız olarak uyarlanmıştır. [Kaynaklar ve değişiklikler](skills/audit-assistant/SOURCES.md) · [Apache 2.0](LICENSE)

Kaynak koddan paketlemek için önce `python3 tools/package.py`, ardından doğrulamak için `python3 tools/package.py --check` çalıştır. Kurulum ZIP’i yalnızca metin ve CSV dosyaları içerir.
