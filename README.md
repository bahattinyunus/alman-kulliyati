# Alman Külliyatı (alman-kulliyati)

<p align="center">
  <img src="assets/images/banner_alman_kulliyati.jpg" alt="Alman Külliyatı Banner" width="100%">
</p>

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Docs](https://img.shields.io/badge/Docs-42%20Monografi-blue.svg)](#14-dizin-yapısı-ve-külliyat-modülleri)
[![Language](https://img.shields.io/badge/Dil-Türkçe%20%7C%20Almanca%20%7C%20Latince-red.svg)](README.md)
[![Status](https://img.shields.io/badge/Sürüm-Bütünleşik%20Akademik%20Külliyat%20v5.0-brightgreen.svg)](README.md)
[![Web App](https://img.shields.io/badge/Web%20App-İnteraktif%20Portal-gold.svg)](index.html)

> *"Germania, omnis a Gallis Raetisque et Pannoniis Rheno et Danuvio fluminibus, a Sarmatis Dacisque mutuo metu aut montibus separatur."*  
> *(Germania; Galya, Raetia ve Pannonia'dan Ren ve Tuna nehirleriyle; Sarmatlar ve Daçyalılardan ise karşılıklı korku veya dağlarla ayrılır.)*  
> — **Tacitus**, *De Origine et Situ Germanorum* (M.S. 98)

> *"Das Deutsche Volk ist ein Volk der Dichter und Denker."*  
> *(Alman milleti, şairler ve düşünürler milletidir.)*  
> — **Jean Paul** (1808)

> *"Deutschland ist ein unruhiges Herz Europas."*  
> *(Almanya, Avrupa'nın huzursuz yüreğidir.)*  
> — **Thomas Mann**, *Deutschland und die Deutschen* (1945)

Germen kabilelerinin antik ormanlarından modern sanayi, felsefe, klasik müzik, hukuk, jeopolitik, mitoloji, havacılık, dışavurumcu ve yeni sinema, sosyoloji ve Energiewende'ye uzanan tarihsel, sosyolojik, felsefi ve kurumsal kodları inceleyen kapsamlı, açık kaynaklı dijital başvuru külliyatı.

---

## 🌟 Öne Çıkan Özellikler ve Araçlar

* 🌐 **[İnteraktif Web Portalı (index.html)](index.html):** Canlı metin arama, 23 düğümlü interaktif kavram ağı (Knowledge Graph), 25 öğrenme kartı (Flashcards), 16 Federal Eyalet Atlası, Almanca sesli telaffuz motoru (Web Speech API), kronolojik zaman tüneli, terimler sözlüğü, alıntılar duvarı ve 25 soruluk bilgi yarışması (Quiz).
* 📖 **42 Kapsamlı Akademik Monografi:** Antik Çağ'dan Zeitenwende ve Atomausstieg'e, Hanse Birliği'nden 1866 Königgrätz'a, Jena Reformları ve Kurtuluş Savaşları'ndan Romantizme, Kölner Dom'dan Modernist Mimarlık Tarihi'ne, Friedrich List'ten Bismarck Sosyal Devlet Devrimi'ne 12 temel modülde derinlemesine akademik incelemeler.
* 🏛️ **16 Federal Eyalet Atlası:** Almanya'nın 16 eyaletinin başkent, nüfus, GSYİH, sanayi omurgası ve anayasal rollerini inceleyen interaktif rehber ve CLI modülü.
* 📚 **[A'dan Z'ye Kavramlar Sözlüğü (docs/sozluk_ve_kavramlar.md)](docs/sozluk_ve_kavramlar.md):** 150+ Almanca tarih, felsefe, siyaset, mitoloji, sosyoloji ve hukuk teriminin etimolojik ve kavramsal analizi.
* 🎓 **[Akademik Kaynakça ve Okuma Rehberi (docs/kaynakca_ve_okuma_rehberi.md)](docs/kaynakca_ve_okuma_rehberi.md):** 10 tematik alanda tasnif edilmiş birincil ve ikincil kaynaklar atlası.
* 💻 **[Python Külliyat CLI Aracı (scripts/kulliyat.py)](scripts/kulliyat.py):** Terminal içi arama, istatistik analizi, eyaletler atlası (`--states`), 25 soruluk bilgi yarışması, 25 adet öğrenme kartı (`--flashcards`), interaktif kütüphane okuyucusu (`--interactive`), JSON API dışa aktarımı (`--json-export`) ve tek parça birleşik e-kitap dossier derleme aracı.
* ⚙️ **[Otomatik Bütünlük ve Bağlantı Testi (scripts/verify_integrity.py)](scripts/verify_integrity.py):** GitHub Actions CI ile entegre kırık link ve UTF-8 doğrulama sistemi.

---

## 📌 İçindekiler Tablosu

- [1. Tarihsel Matris ve Kırılma Noktaları](#1-tarihsel-matris-ve-kırılma-noktaları)
  - [Antik Çağ ve Roma Duvarı (Limes Germanicus)](#antik-çağ-ve-roma-duvarı-limes-germanicus)
  - [Şarlman Mirası ve Kutsal Roma (800–1806)](#şarlman-mirası-ve-kutsal-roma-8001806)
  - [Hanse Birliği ve Kuzey Ticareti (1150–1669)](#hanse-birliği-ve-kuzey-ticareti-11501669)
  - [Reformasyon ve Otuz Yıl Savaşları (1618–1648)](#reformasyon-ve-otuz-yıl-savaşları-16181648)
  - [Alman Dualizmi ve 1866 Kardeş Savaşı (Bruderkrieg)](#alman-dualizmi-ve-1866-kardeş-savaşı-bruderkrieg)
  - [Prusya Disiplini ve Bismarck'ın Reelpolitiği](#prusya-disiplini-ve-bismarckın-reelpolitiği)
  - [1848 Paulskirche Parlamentosu ve Liberal Çıkmaz](#1848-paulskirche-parlamentosu-ve-liberal-çıkmaz)
  - [I. Dünya Savaşı ve Schlieffen Planı İflası](#i-dünya-savaşı-ve-schlieffen-planı-iflası)
  - [Weimar Dönemi ve Kriz Dinamikleri](#weimar-dönemi-ve-kriz-dinamikleri)
- [2. Kapsamlı Analiz: Hitler ve III. Reich Neden Başarısız Oldu?](#2-kapsamlı-analiz-hitler-ve-iii-reich-neden-başarısız-oldu)
- [3. Büyük Tarihsel ve Sosyolojik Tartışmalar (Historiografi)](#3-büyük-tarihsel-ve-sosyolojik-tartışmalar-historiografi)
- [4. Kardeş Halklar ve Germen Dil Ağacı](#4-kardeş-halklar-ve-germen-dil-ağacı)
- [5. Düşünce Dünyası: Alman İdealizmi, Eleştirel Teori ve Felsefe](#5-düşünce-dünyası-alman-i̇dealizmi-eleştirel-teori-ve-felsefe)
- [6. Kültür, Klasik Müzik, Sinema ve Tiyatro](#6-kültür-klasik-müzik-sinema-ve-tiyatro)
- [7. Bilim Devrimi, Havacılık, Mühendislik ve Energiewende](#7-bilim-devrimi-havacılık-mühendislik-ve-energiewende)
- [8. Hukuk Felsefesi, Pandekt Hukuku, Grundgesetz ve Sosyal Piyasa](#8-hukuk-felsefesi-pandekt-hukuku-grundgesetz-ve-sosyal-piyasa)
- [9. Jeopolitik, Transatlantik Güvenlik, AB ve Dış Politika](#9-jeopolitik-transatlantik-güvenlik-ab-ve-dış-politika)
- [10. Mitoloji, Epos ve Grimm Folklor Geleneği](#10-mitoloji-epos-ve-grimm-folklor-geleneği)
- [11. Toplum Yapısı, Sosyoloji Ekolü ve Göç Dinamikleri](#11-toplum-yapısı-sosyoloji-ekolü-ve-göç-dinamikleri)
- [12. Coğrafi Omurga, 16 Federal Eyalet ve Federalizm](#12-coğrafi-omurga-16-federal-eyalet-ve-federalizm)
- [13. Kronolojik Matris: Antik Çağ'dan Günümüze](#13-kronolojik-matris-antik-çağdan-günümüze)
- [14. Dizin Yapısı ve Külliyat Modülleri](#14-dizin-yapısı-ve-külliyat-modülleri)
- [15. CLI Araçları ve Kullanım Kılavuzu](#15-cli-araçları-ve-kullanım-kılavuzu)
- [16. Katkı ve Katılım](#16-katkı-ve-katılım)
- [17. Lisans](#17-lisans)

---

## 1. Tarihsel Matris ve Kırılma Noktaları

### Antik Çağ ve Roma Duvarı (Limes Germanicus)
M.S. 9 yılında Cherusci şefi Arminius önderliğinde kazanılan **Teutoburg Ormanı Muharebesi** (*Clades Variana*), Roma İmparatorluğu'nun Elbe Nehri'ne (*Albis*) genişleme doktrinini kalıcı olarak yıktı. Roma'nın 17, 18 ve 19. lejyonlarının topyekûn imhası, imparatorluğu Ren (*Rhenus*) ve Tuna (*Danuvius*) nehirleri hattına çekilmeye mecbur bıraktı. Bu kırılma, Germen kabilelerinin Latinleşmesini engelleyerek kıtada ayrı bir Germen-Kuzey kültürel blokunun doğmasını sağladı.  
👉 *Ayrıntılı monografi:* [Teutoburg Ormanı ve Arminius Analizi](docs/01_antik_ve_orta_cag/teutoburg_ormani_ve_arminius.md)

> *"Quintili Vare, legiones redde!"*  
> *(Quintilius Varus, lejyonlarımı geri ver!)*  
> — **İmparator Augustus** (Suetonius aktarımıyla)

### Şarlman Mirası ve Kutsal Roma (800–1806)
Frank Kralı Şarlman'ın (*Karl der Große*) 800 yılında Roma'da Papa tarafından taç giydirilmesi ve 843 Verdun Antlaşması ile Doğu Frank Krallığı'nın (*Francia Orientalis*) ortaya çıkışı, 962'de I. Otto ile **Kutsal Roma Cermen İmparatorluğu**'na dönüştü. Tek bir merkezi monarşi yerine yüzlerce egemen dükalık, piskoposluk ve serbest imparatorluk şehrinden (*Freie Reichsstadt*) oluşan çok parçalı (*Kleinstaaterei*) zemin, Almanya'nın tek bir merkeze bağlı kalmayıp polisentrik bir sanayi ve kültür ağı geliştirmesini sağladı.  
👉 *Ayrıntılı monografiler:* [Kutsal Roma İmparatorluğu](docs/01_antik_ve_orta_cag/kutsal_roma_imparatorlugu.md) ve [Kleinstaaterei Düzeni](docs/02_prusya_ve_imparatorluk/kleinstaaterei_yapisi.md)

### Hanse Birliği ve Kuzey Ticareti (1150–1669)
Lübeck, Hamburg, Bremen, Rostock ve Danzig liderliğinde Baltık ve Kuzey Denizi ticaretini kontrol eden **Hanse Birliği**, erken kapitalizmin, tüccar cumhuriyetlerinin ve sınır ötesi deniz hukukunun temellerini attı. Dört büyük Kontor (Londra, Bergen, Novgorod, Brugge) ve Lübeck Hukuku (*Lübisches Recht*), Alman tüccar patrisyenliğinin Avrupa çapındaki kurumsal egemenliğini tesis etti.  
👉 *Ayrıntılı monografi:* [Hanse Birliği ve Kuzey Ticareti](docs/01_antik_ve_orta_cag/hanse_birligi_ve_kuzey_ticareti.md)

### Reformasyon ve Otuz Yıl Savaşları (1618–1648)
Martin Luther'in 1517'de Wittenberg Saray Kilisesi kapısına astığı 95 Tez ile başlayan süreç, Kitab-ı Mukaddes'in Almancaya çevrilmesiyle standart Yüksek Almancanın (*Hochdeutsch*) doğmasını sağladı. Ardından gelen Otuz Yıl Savaşları, Alman coğrafyasının demografik ve ekonomik omurgasını kırdı; nüfusun yaklaşık üçte biri yok oldu. 1648 Vestfalya Barışı ise egemen devletler düzeninin (*Westphalian Sovereignty*) temelini attı.  
👉 *Ayrıntılı monografi:* [Martin Luther, Reformasyon ve Otuz Yıl Savaşları](docs/01_antik_ve_orta_cag/martin_luther_ve_reformasyon.md)

### Alman Dualizmi ve 1866 Kardeş Savaşı (Bruderkrieg)
1740 Silezya Savaşları ile başlayan ve 1866 Königgrätz Muharebesi ile sonuçlanan **Alman Dualizmi** (*Deutscher Dualismus*), Katolik çok-uluslu Habsburg Hanedanı (Avusturya) ile Protestan homojen Hohenzollern Hanedanı (Prusya) arasındaki liderlik kavgasıdır. Bismarck ve Moltke'nin yedi haftalık savaşta kazandığı zafer, Avusturya'yı Almanya dışına iterek Küçük Almanya (*Kleindeutsche Lösung*) ve 1871 İmparatorluğu'nun yolunu açtı.  
👉 *Ayrıntılı monografi:* [Alman Dualizmi ve 1866 Savaşı](docs/02_prusya_ve_imparatorluk/avusturya_prusya_dualizmi_ve_1866.md)

### Prusya Disiplini ve Bismarck'ın Reelpolitiği
Mirabeau'nun *"Pek çok devlet bir orduya sahiptir; ancak Prusya'da bir ordunun devleti vardır"* tespitiyle özetlenen Prusya askeri-bürokratik disiplini, 19. yüzyılda Alman birliğinin ana motoru oldu. Şansölye Otto von Bismarck, 1871'de Versay Sarayı'nda II. Reich'ı ilan ederek Almanya'yı birleştirdi.  
👉 *Ayrıntılı monografiler:* [Prusya Askeri Doktrini](docs/02_prusya_ve_imparatorluk/prusya_askeri_doktrini.md), [Prusya Reformları ve Kurtuluş Savaşı](docs/02_prusya_ve_imparatorluk/prusya_reformlari_ve_1813_kurtulus_savasi.md) ve [Bismarck Diplomasisi ve 1871 Birleşmesi](docs/02_prusya_ve_imparatorluk/bismarck_diplomasisi_ve_1871.md)

---

## 2. Kapsamlı Analiz: Hitler ve III. Reich Neden Başarısız Oldu?

Nasyonal Sosyalist rejimin ve Adolf Hitler'in topyekûn çöküşü tesadüfi askeri aksaklıklardan değil; köklü stratejik, lojistik, kurumsal ve ideolojik yapısal çıkmazlardan kaynaklandı.  
👉 *Detaylı monografiler:* [Hitler ve III. Reich Neden Başarısız Oldu?](docs/03_yirminci_yuzyil_ve_harp_tarihi/hitlerin_stratejik_hatalari_ve_cokus.md) ve [Barbarossa Harekâtı ve Lojistik İflas](docs/03_yirminci_yuzyil_ve_harp_tarihi/barbarossa_ve_lojistik_iflas.md)

---

## 3. Büyük Tarihsel ve Sosyolojik Tartışmalar (Historiografi)

* **Sonderweg (Özel Yol) Tezi:** Almanya'nın burjuva devrimi yaşamaksızın otokratik Prusya aristokrasisi vesayetinde sanayileşmesi ve bunun Nazizme zemin hazırladığı tezi.
* **Fischer Tezi:** Almanya'nın I. Dünya Savaşı'na kazara girmediği, planlı bir dünya hegemonyası (*Griff nach der Weltmacht*) hedeflediği belgesi.
* **Historikerstreit:** Ernst Nolte'nin revizyonizmine karşı Habermas'ın Holokost'un mutlak tekilliğini ve **Verfassungspatriotismus** (Anayasal Yurtseverlik) ilkesini savunması.
* **Leopold von Ranke ve Bilimsel Tarihyazımı:** *"Wie es eigentlich gewesen"* — Olayların ahlak dersi dağıtılmaksızın birincil arşiv belgeleriyle nesnel aktarımı.
* **Max Weber ve Hukuki-Rasyonel Bürokrasi:** Demir Kafes (*Stählernes Gehäuse*) ve Dünyanın Büyüsünün Bozulması (*Entzauberung der Welt*).

---

## 4. Kardeş Halklar ve Germen Dil Ağacı

Germen halkları, ortak bir proto-Germen dil kökünden türeyerek coğrafi dağılım ve tarihi göçlerle farklı kollara ayrılmıştır:  
👉 *Detaylı analizler:* [Germen Dil Ağacı ve Lehçeler](docs/04_germen_halklari_ve_dil/germen_dil_agaci_ve_lehceler.md), [Avusturya ve İsviçre Ayrımı](docs/04_germen_halklari_ve_dil/avusturya_ve_isvicre_ayrimi.md) ve [Felemenk ve İskandinav İlişkisi](docs/04_germen_halklari_ve_dil/felemenk_ve_iskandinav_iliskisi.md)

---

## 5. Düşünce Dünyası: Alman İdealizmi, Eleştirel Teori ve Felsefe

<p align="center">
  <img src="assets/images/banner_dichter_und_denker.jpg" alt="Dichter und Denker Banner" width="100%">
</p>

Alman düşünce yapısı; felsefi sorgulama, sistematik mantık, toplumsal eleştiri ve derin varoluşsal arayışların birleşimidir.  
👉 *Ayrıntılı felsefi monografiler:* [Kant, Hegel ve Alman İdealizmi](docs/05_felsefe_sanat_ve_sanayi/kant_hegel_ve_alman_idealizmi.md), [Alman Romantizmi ve Doğa Felsefesi](docs/05_felsefe_sanat_ve_sanayi/alman_romantizmi_ve_doga_felsefesi.md), [Frankfurt Okulu ve Eleştirel Teori](docs/05_felsefe_sanat_ve_sanayi/frankfurt_okulu_ve_elestirel_teori.md), [Nietzsche, Schopenhauer ve Varoluşçuluk](docs/05_felsefe_sanat_ve_sanayi/nietzsche_ve_varolusculuk.md) ve [Bauhaus Tasarım Devrimi](docs/05_felsefe_sanat_ve_sanayi/bauhaus_tasarim_devrimi.md)

---

## 6. Kültür, Klasik Müzik, Sinema ve Tiyatro

Almanya ve Avusturya coğrafyası, klasik müziğin, dışavurumcu sinemanın ve modern sahne sanatlarının en büyük başyapıtlarına can vermiştir:  
👉 *Ayrıntılı monografiler:* [Alman Klasik Müziği ve Opera](docs/06_kultur_ve_sanat/alman_klasik_muzigi_ve_opera.md), [Alman Edebiyatı ve Tiyatrosu](docs/06_kultur_ve_sanat/alman_edebiyati_ve_tiyatrosu.md), [Alman Mimarlık Tarihi: Gotikten Modernizme](docs/06_kultur_ve_sanat/alman_mimarisi_gotikten_modernizme.md), [Weimar Dışavurumcu Sineması ve Bertolt Brecht](docs/06_kultur_ve_sanat/alman_disavurumcu_sinemasi_ve_tiyatrosu.md) ve [Yeni Alman Sineması ve Oberhausen Manifestosu](docs/06_kultur_ve_sanat/yeni_alman_sinemasi_ve_oberhausen.md)

---

## 7. Bilim Devrimi, Havacılık, Mühendislik ve Energiewende

Almanya'nın küresel teknoloji liderliği, nükleer enerjiden çıkışı ve yenilenebilir enerji devriminin yapısal dinamikleri:  
👉 *Ayrıntılı monografiler:* [Alman Bilim Devrimi ve Humboldt Modeli](docs/07_bilim_teknoloji_ve_sanayi/alman_bilim_devrimi_ve_humboldt_modeli.md), [Alman Havacılık ve Roket Mühendisliği Tarihi](docs/07_bilim_teknoloji_ve_sanayi/alman_havacilik_ve_roket_muhendisligi.md), [Alman Otomotiv ve Ağır Sanayi](docs/07_bilim_teknoloji_ve_sanayi/alman_otomotiv_ve_agir_sanayi_tarihi.md), [Energiewende ve Ekolojik Dönüşüm](docs/07_bilim_teknoloji_ve_sanayi/energiewende_ve_ekolojik_donusum.md) ve [Mittelstand ve DIN Standartları](docs/05_felsefe_sanat_ve_sanayi/mittelstand_ve_din_standartlari.md)

---

## 8. Hukuk Felsefesi, Pandekt Hukuku, Grundgesetz ve Sosyal Piyasa

Kıta Avrupası ve dünya hukukuna yön veren kavramsal ve anayasal doktrinler:  
👉 *Ayrıntılı monografiler:* [Alman Hukuk Felsefesi, Pandekt Hukuku ve Radbruch Formülü](docs/08_hukuk_devlet_ve_ekonomi/alman_hukuk_felsefesi_ve_pandekt.md), [Tarihçi İktisat Okulu ve Sosyal Devlet](docs/08_hukuk_devlet_ve_ekonomi/alman_iktisat_ekolu_ve_sosyal_devlet.md), [Grundgesetz ve Hukuk Devleti](docs/08_hukuk_devlet_ve_ekonomi/grundgesetz_ve_hukuk_devleti.md) ve [Sosyal Piyasa Ekonomisi ve Ordoliberalizm](docs/08_hukuk_devlet_ve_ekonomi/sosyal_piyasa_ekonomisi_ve_ordoliberalizm.md)

---

## 9. Jeopolitik, Transatlantik Güvenlik, AB ve Dış Politika

Almanya'nın savaş sonrası uluslararası sisteme yeniden entegrasyonu, NATO ittifakı ve Avrupa liderliği dinamiği:  
👉 *Ayrıntılı monografiler:* [Transatlantik İttifakı, NATO ve Savunma Mimarisi](docs/09_jeopolitik_ve_dis_politika/transatlantik_ve_nato_guvenlik_mimarisi.md), [Almanya, Avrupa Birliği ve İsteksiz Hegemonya](docs/09_jeopolitik_ve_dis_politika/almanya_avrupa_birligi_ve_hegemonya.md) ve [Ostpolitik ve Doğu Avrupa Stratejisi](docs/09_jeopolitik_ve_dis_politika/ostpolitik_ve_dogu_avrupa_stratejisi.md)

---

## 10. Mitoloji, Epos ve Grimm Folklor Geleneği

Antik inançlardan Romantik halkbilimine uzanan kültürel bilinçdışı:  
👉 *Ayrıntılı monografi:* [Germen Mitolojisi ve Grimm Masalları](docs/10_mitoloji_ve_folklor/germen_mitolojisi_ve_folklor_gelenegi.md)

---

## 11. Toplum Yapısı, Sosyoloji Ekolü ve Göç Dinamikleri

Modern sosyolojinin kurucuları, toplum modelleri ve Almanya'nın çokkültürlü dönüşümü:  
👉 *Ayrıntılı monografiler:* [Alman Sosyolojisi ve Bilimsel Tarih Ekolü](docs/11_sosyoloji_ve_zihniyet_analizi/alman_sosyoloji_ve_tarih_ekolu.md) ve [Alman Toplum Yapısı ve Göç Dinamikleri](docs/11_sosyoloji_ve_zihniyet_analizi/alman_toplum_yapisi_ve_goc_dinamikleri.md)

---

## 12. Coğrafi Omurga, 16 Federal Eyalet ve Federalizm

Almanya'nın çok merkezli polisentrik yapısı, eyaletlerin anayasal rolleri ve mali dengeleme sistemi:  
👉 *Ayrıntılı monografi:* [Almanya'nın Coğrafi Omurgası, 16 Eyalet ve Federalizm](docs/12_cografya_ve_federal_yapi/16_eyalet_ve_bolgesel_farkliliklar.md)

---

## 13. Kronolojik Matris: Antik Çağ'dan Günümüze

| Yıl / Eşik | Tarihsel Olay | Kültürel ve Jeopolitik Kırılma |
| :--- | :--- | :--- |
| **M.S. 9** | Teutoburg Ormanı Zaferi | Roma'nın Ren hattına çekilmesi, Germen bağımsızlığı |
| **800** | Şarlman'ın İmparatorluk Tacı | Roma mirasının Hristiyan-Germen senteziyle diriltilmesi |
| **843** | Verdun Antlaşması | Doğu Frank Krallığı'nın doğuşu (Almanya'nın çekirdeği) |
| **962** | I. Otto ve Kutsal Roma | Kutsal Roma Cermen İmparatorluğu'nun kuruluşu |
| **1077** | Canossa Yürüyüşü | İmparator-Papalık çekişmesi (*Investiturstreit*) |
| **1159** | Lübeck ve Hanse Birliği | Kuzey/Baltık serbest şehir federasyonu ve Lübeck Hukuku |
| **1356** | Altın Boğa Fermanı (*Goldene Bulle*) | 7 Seçici Prensli seçimli anayasal düzenin tesisi |
| **1517** | Martin Luther'in 95 Tezi | Reformasyon ve Protestanlığın doğuşu |
| **1522–1534** | Luther'in İncil Tercümesi | Ortak Yüksek Almancanın (*Neuhochdeutsch*) doğması |
| **1618–1648** | Otuz Yıl Savaşları | Demografik çöküş, nüfusun üçte birinin kaybı |
| **1648** | Vestfalya Barışı (*Pax Westphalica*) | Egemen devletler sistemi ve Kleinstaaterei onayı |
| **1740–1786** | II. Friedrich (Büyük Friedrich) | Prusya'nın büyük askeri güce dönüşmesi ve Silezya fethi |
| **1806** | Kutsal Roma'nın Lağvı | Napolyon işgali ve son imparator II. Franz'ın çekilmesi |
| **1807** | Stein-Hardenberg Reformları | Prusya'da serfliğin lağvı ve modern yurttaş devleti |
| **1810** | Berlin Üniversitesi Kuruluşu | Wilhelm von Humboldt araştırma-eğitim reformu |
| **1812** | Grimm Kardeşler Masalları | Halkbilim ve milli hafıza derlemesinin başlangıcı |
| **1813** | Leipzig Uluslar Muharebesi | Kurtuluş Savaşları (*Befreiungskriege*) ve Napolyon hezimeti |
| **1834** | Zollverein (Alman Gümrük Birliği) | Siyasetten önce ekonomik birleşmenin tamamlanması |
| **1841** | Friedrich List & Bebek Sanayi | *Erziehungszoll* ile genç sanayileri koruma doktrini |
| **1848** | Paulskirche Meclisi | Başarısız liberal devrim ve anayasa girişimi |
| **1866** | Königgrätz Muharebesi | Avusturya'nın elenmesi ve Küçük Almanya (*Kleindeutschland*) |
| **1871** | Versay'da II. Reich'ın İlanı | Bismarck önderliğinde Alman Birliği'nin kurulması |
| **1883–1889** | Bismarck Sosyal Güvenlik Devrimi | Dünyanın ilk zorunlu sağlık, kaza ve emeklilik sigortaları |
| **1886** | Karl Benz ve İlk Otomobil Patenti| Dünyada modern karayolu ulaşımının doğuşu |
| **1887** | "Made in Germany" Yasası | İngiliz damgasının küresel kalite mührüne dönüşmesi |
| **1890** | Bismarck'ın Görevden Alınması | II. Wilhelm ve maceracı *Weltpolitik* dönemi |
| **1900** | Bürgerliches Gesetzbuch (BGB) | Alman Medeni Kanunu'nun yürürlüğe girişi |
| **1900** | Max Planck ve Kuantum Hipotezi | Modern kuantum fiziğinin doğuşu |
| **1907** | Deutscher Werkbund'un Kuruluşu | Sanat ve sanayinin sentezi; modern endüstriyel tasarım |
| **1914–1918** | I. Dünya Savaşı | İmparatorluğun çöküşü, yıkım ve açlık |
| **1919** | Weimar Cumhuriyeti ve Bauhaus | İlk demokrasi deneyimi, modernizm ve kültür patlaması |
| **1923** | Ruhr İşgali ve Hiperenflasyon | 1 Dolar = 4,2 Trilyon Mark; orta sınıfın mülksüzleşmesi |
| **1927** | Metropolis & Dışavurumculuk | Fritz Lang'ın bilimkurgu ve mimari başyapıtı |
| **1942** | Peenemünde V-2 Füzesi | İnsan yapımı ilk nesnenin uzay sınırını aşması |
| **1933–1945** | Nasyonal Sosyalizm ve III. Reich | Diktatörlük, Holokost, II. Dünya Savaşı ve topyekûn yıkım |
| **1945** | Sıfır Saati (*Stunde Null*) | Almanya'nın dört Müttefik bölgesine bölünmesi |
| **1946** | Radbruch Formülü | Kanuni haksızlık ve kanunüstü adalet doktrini |
| **1948** | D-Mark Reformu ve Erhard | Sosyal piyasa ekonomisinin ve mucizenin başlangıcı |
| **1949** | Grundgesetz ve İki Almanya | BRD (Batı) ve DDR (Doğu) anayasal bölünmesi |
| **1955** | Bundeswehr ve NATO Katılımı | Federal Ordu'nun kuruluşu ve Innere Führung doktrini |
| **1961** | Berlin Duvarı ve Türk İşgücü | Soğuk Savaş duvarı ve Türkiye ile İşgücü Anlaşması |
| **1962** | Oberhausen Manifestosu | Yeni Alman Sineması ve auteur yönetmen akımının doğuşu |
| **1963** | Élysée Antlaşması | Franko-Alman dostluğunun ve AB motorunun tesisi |
| **1970** | Willy Brandt'ın Diz Çöküşü | Ostpolitik, Varşova Gettosu Anıtı ve Doğu ile barış |
| **1989** | Berlin Duvarı'nın Yıkılışı | 9 Kasım gecesi barışçıl devrim ve halkın zaferi |
| **1990** | Yeniden Birleşme (*Wiedervereinigung*)| 2+4 Antlaşması ve 3 Ekim Birleşmesi |
| **2000** | EEG Yasası ve Energiewende | Yenilenebilir enerji alım garantisi ile yeşil dönüşüm |
| **2022** | Zeitenwende ve Yeni Jeopolitik | Enerji krizi, 100 milyar € savunma fonu ve AB liderliği |
| **2023** | Atomausstieg | Son üç nükleer reaktörün kapatılmasıyla nükleere kesin veda |

---

## 14. Dizin Yapısı ve Külliyat Modülleri

```text
alman-kulliyati/
├── index.html                                 <-- İnteraktif Web Ansiklopedisi (v5.0) & Eyalet Atlası
├── kulliyat.json                              <-- JSON API formatında tam metin veri seti
├── CONTRIBUTING.md                            <-- Katkı ve yazım ilkeleri rehberi
├── LICENSE                                    <-- MIT Lisansı
├── README.md                                  <-- Ana dizin ve başvuru belgesi
├── docs/
│   ├── sozluk_ve_kavramlar.md                 <-- A'dan Z'ye 150+ terim sözlüğü
│   ├── kaynakca_ve_okuma_rehberi.md           <-- 10 alanda akademik kaynakça atlası
│   ├── alman_kulliyati_tum_metinler.md        <-- Bütünleşik tek parça e-kitap metni (v5.0)
│   ├── 01_antik_ve_orta_cag/
│   │   ├── teutoburg_ormani_ve_arminius.md
│   │   ├── kutsal_roma_imparatorlugu.md
│   │   ├── martin_luther_ve_reformasyon.md
│   │   └── hanse_birligi_ve_kuzey_ticareti.md
│   ├── 02_prusya_ve_imparatorluk/
│   │   ├── prusya_askeri_doktrini.md
│   │   ├── prusya_reformlari_ve_1813_kurtulus_savasi.md
│   │   ├── bismarck_diplomasisi_ve_1871.md
│   │   ├── kleinstaaterei_yapisi.md
│   │   └── avusturya_prusya_dualizmi_ve_1866.md
│   ├── 03_yirminci_yuzyil_ve_harp_tarihi/
│   │   ├── weimar_cumhuriyeti_ve_enflasyon.md
│   │   ├── hitlerin_stratejik_hatalari_ve_cokus.md
│   │   ├── barbarossa_ve_lojistik_iflas.md
│   │   └── bolunme_ve_1990_birlesmesi.md
│   ├── 04_germen_halklari_ve_dil/
│   │   ├── germen_dil_agaci_ve_lehceler.md
│   │   ├── avusturya_ve_isvicre_ayrimi.md
│   │   └── felemenk_ve_iskandinav_iliskisi.md
│   ├── 05_felsefe_sanat_ve_sanayi/
│   │   ├── kant_hegel_ve_alman_idealizmi.md
│   │   ├── alman_romantizmi_ve_doga_felsefesi.md
│   │   ├── frankfurt_okulu_ve_elestirel_teori.md
│   │   ├── nietzsche_ve_varolusculuk.md
│   │   ├── bauhaus_tasarim_devrimi.md
│   │   └── mittelstand_ve_din_standartlari.md
│   ├── 06_kultur_ve_sanat/
│   │   ├── alman_klasik_muzigi_ve_opera.md
│   │   ├── alman_edebiyati_ve_tiyatrosu.md
│   │   ├── alman_mimarisi_gotikten_modernizme.md
│   │   ├── alman_disavurumcu_sinemasi_ve_tiyatrosu.md
│   │   └── yeni_alman_sinemasi_ve_oberhausen.md
│   ├── 07_bilim_teknoloji_ve_sanayi/
│   │   ├── alman_bilim_devrimi_ve_humboldt_modeli.md
│   │   ├── alman_havacilik_ve_roket_muhendisligi.md
│   │   ├── alman_otomotiv_ve_agir_sanayi_tarihi.md
│   │   └── energiewende_ve_ekolojik_donusum.md
│   ├── 08_hukuk_devlet_ve_ekonomi/
│   │   ├── sosyal_piyasa_ekonomisi_ve_ordoliberalizm.md
│   │   ├── grundgesetz_ve_hukuk_devleti.md
│   │   ├── alman_hukuk_felsefesi_ve_pandekt.md
│   │   └── alman_iktisat_ekolu_ve_sosyal_devlet.md
│   ├── 09_jeopolitik_ve_dis_politika/
│   │   ├── almanya_avrupa_birligi_ve_hegemonya.md
│   │   ├── ostpolitik_ve_dogu_avrupa_stratejisi.md
│   │   └── transatlantik_ve_nato_guvenlik_mimarisi.md
│   ├── 10_mitoloji_ve_folklor/
│   │   └── germen_mitolojisi_ve_folklor_gelenegi.md
│   ├── 11_sosyoloji_ve_zihniyet_analizi/
│   │   ├── alman_toplum_yapisi_ve_goc_dinamikleri.md
│   │   └── alman_sosyoloji_ve_tarih_ekolu.md
│   └── 12_cografya_ve_federal_yapi/
│       └── 16_eyalet_ve_bolgesel_farkliliklar.md
├── scripts/
│   ├── kulliyat.py                            <-- CLI, arama, istatistik, eyalet atlası, quiz, flashcards, json & export
│   └── verify_integrity.py                   <-- Bütünlük ve link test aracı
└── .github/workflows/
    └── ci.yml                                 <-- GitHub Actions CI iş akışı
```

---

## 15. CLI Araçları ve Kullanım Kılavuzu

Külliyat içindeki Python araç setini terminalden kolayca çalıştırabilirsiniz:

```bash
# 1. Külliyat içinde tam metin arama yap
python scripts/kulliyat.py --search "Radbruch"

# 2. Hacim, kelime ve okuma süresi istatistiklerini görüntüle
python scripts/kulliyat.py --stats

# 3. 16 Federal Eyalet atlasını ve ekonomik profillerini terminalde incele
python scripts/kulliyat.py --states

# 4. İnteraktif terminal bilgi yarışmasını (Quiz) başlat
python scripts/kulliyat.py --quiz

# 5. İnteraktif terminal öğrenme kartlarını (Flashcards) başlat
python scripts/kulliyat.py --flashcards

# 6. Belirli bir monografiyi doğrudan terminalde oku
python scripts/kulliyat.py --read "energiewende"

# 7. İnteraktif terminal kütüphanesini aç ve listeden seçerek oku
python scripts/kulliyat.py --interactive

# 8. Tüm külliyatı tek bir derlenmiş e-kitap / Markdown dosyasına aktar
python scripts/kulliyat.py --export

# 9. Tüm külliyatı API ve veri entegrasyonu için JSON formatında dışa aktar
python scripts/kulliyat.py --json-export

# 10. Tüm bağlantıların ve Markdown dosyalarının bütünlüğünü test et
python scripts/verify_integrity.py
```

---

## 16. Katkı ve Katılım

Külliyatın zenginleşmesi için tarihsel dokümanlar, akademik analizler ve sosyolojik çalışmalar ekleyebilirsiniz. Detaylı rehber ve ilkeler için lütfen [CONTRIBUTING.md](CONTRIBUTING.md) dosyasını inceleyiniz.

> *"Es ist nicht genug zu wissen, man muß auch anwenden; es ist nicht genug zu wollen, man muß auch tun."*  
> *(Bilmek yetmez, uygulamak gerekir; istemek yetmez, yapmak gerekir.)*  
> — **Johann Wolfgang von Goethe**, *Wilhelm Meisters Wanderjahre* (1821)

---

## 17. Lisans

Bu külliyat [MIT Lisansı](LICENSE) kapsamında açık kaynak olarak yayımlanmaktadır.

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>Alman Külliyatı (alman-kulliyati) — KÜLTÜR &amp; ARAŞTIRMA</h3>

<p>
  <i>Kültür, tarih ve düşünce mirasını teknolojiyle buluşturan araştırma projesi.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/alman-kulliyati#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-K%C3%9CLT%C3%9CR%20%26%20ARA%C5%9ETIRMA-C8102E?style=for-the-badge" alt="PROJECT FOCUS: KÜLTÜR & ARAŞTIRMA" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/alman-kulliyati#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
