#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Alman Külliyatı - CLI & Yönetim Aracı (v5.0)
Külliyat içi arama, istatistik analizi, interaktif bilgi testi (quiz),
öğrenme kartları (flashcards), 16 federal eyalet atlası, terminal doküman okuyucu,
JSON API ve e-kitap derleyici.
"""

import os
import sys
import re
import argparse
import random
import json
from pathlib import Path

# Windows console encoding fix
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

ROOT_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT_DIR / "docs"

QUIZ_QUESTIONS = [
    {
        "question": "M.S. 9 yılında Roma'nın 3 lejyonunu imha ederek Elbe sınırını kalıcı kılan Cherusci lideri kimdir?",
        "options": ["A) Alaric", "B) Arminius (Hermann)", "C) Theodoric", "D) Odoacer"],
        "answer": "B",
        "explanation": "Arminius, Teutoburg Ormanı Muharebesi'nde Roma generali Varus'u mağlup ederek Germania'nın Latinleşmesini engellemiştir."
    },
    {
        "question": "Martin Luther'in 1517'de 95 Tezi astığı ve Reformasyon'u başlattığı kilise nerededir?",
        "options": ["A) Köln Katedrali", "B) Berlin Katedrali", "C) Wittenberg Saray Kilisesi", "D) Frankfurt Paulskirche"],
        "answer": "C",
        "explanation": "Luther, 31 Ekim 1517'de Wittenberg Saray Kilisesi kapısına 95 Tez'i asmıştır."
    },
    {
        "question": "'Siyaset mümkün olanın sanatıdır' ve 'Demir ve Kan' sözleriyle tanınan II. Reich'ın Demir Şansölyesi kimdir?",
        "options": ["A) Helmuth von Moltke", "B) Otto von Bismarck", "C) Friedrich Ebert", "D) Wilhelm I"],
        "answer": "B",
        "explanation": "Otto von Bismarck, 1871'de Alman birliğini kuran Demir Şansölye'dir."
    },
    {
        "question": "Prusya ve Alman askeri doktrininde sahadaki subaya inisiyatif ve esneklik tanıyan 'Görev Odaklı Komuta' prensibinin adı nedir?",
        "options": ["A) Blitzkrieg", "B) Schwerpunkttaktik", "C) Auftragstaktik", "D) Vernichtungsgedanke"],
        "answer": "C",
        "explanation": "Auftragstaktik, komutanın hedefi verip yöntemi alt kademedeki subayın inisiyatifine bıraktığı doktrindir."
    },
    {
        "question": "1949 Grundgesetz Anayasası'nın değiştirilemez 1. Maddesi neyi güvence altına alır?",
        "options": ["A) Piyasa serbestisini", "B) İnsan onurunun dokunulmazlığını", "C) Eyaletlerin bağımsızlığını", "D) Ordu komutasını"],
        "answer": "B",
        "explanation": "Madde 1: 'Die Würde des Menschen ist unantastbar' (İnsan onuru dokunulmazdır)."
    },
    {
        "question": "Walter Eucken ve Freiburg Okulu tarafından geliştirilen, Almanya'nın ekonomik mucizesini doğuran iktisat teorisi nedir?",
        "options": ["A) Keynesyenizm", "B) Ordoliberalizm (Sosyal Piyasa Ekonomisi)", "C) Merkantilizm", "D) Klasik Laissez-Faire"],
        "answer": "B",
        "explanation": "Ordoliberalizm, devletin rekabeti kartellere karşı koruduğu Sosyal Piyasa Ekonomisi'nin temelidir."
    },
    {
        "question": "Richard Wagner'in opera sanatını tüm sanat dallarıyla birleştirdiği 'Bütünsel Sanat Eseri' kavramı nedir?",
        "options": ["A) Leitmotif", "B) Verfremdungseffekt", "C) Gesamtkunstwerk", "D) Weltanschauung"],
        "answer": "C",
        "explanation": "Gesamtkunstwerk; müzik, dram, şiir ve sahne sanatlarının tek eserde kaynaşmasıdır."
    },
    {
        "question": "7 Aralık 1970'te Varşova Gettosu Anıtı önünde diz çökerek af dileyen ve Ostpolitik'i başlatan Şansölye kimdir?",
        "options": ["A) Konrad Adenauer", "B) Helmut Schmidt", "C) Willy Brandt", "D) Helmut Kohl"],
        "answer": "C",
        "explanation": "Willy Brandt'ın Kniefall von Warschau eylemi 1971 Nobel Barış Ödülü'nü getirmiştir."
    },
    {
        "question": "Max Horkheimer ve Theodor W. Adorno'nun Aydınlanma'nın araçsal akla dönüşerek tahakküm kurduğunu savundukları 1947 tarihli ortak başyapıtı nedir?",
        "options": ["A) Minima Moralia", "B) Dialektik der Aufklärung", "C) Zur Kritik der Gewalt", "D) Sein und Zeit"],
        "answer": "B",
        "explanation": "Dialektik der Aufklärung (Aydınlanmanın Diyalektiği), Eleştirel Teori'nin kurucu metnidir."
    },
    {
        "question": "Bertolt Brecht'in tiyatroda seyircinin illüzyona kapılmasını engelleyip eleştirel düşünmesini sağlayan yabancılaştırma yönteminin adı nedir?",
        "options": ["A) Katarsis", "B) Verfremdungseffekt (V-Effekt)", "C) Mimesis", "D) Leitmotif"],
        "answer": "B",
        "explanation": "Verfremdungseffekt, Epik Tiyatro'da seyirciyi gözlemci kılıp rasyonel analize sevk eden yöntemdir."
    },
    {
        "question": "1942'de Peenemünde'de uzay sınırını aşan tarihin ilk sıvı yakıtlı balistik füzesi hangisidir?",
        "options": ["A) V-1", "B) A-4 / V-2", "C) Me 262", "D) He 178"],
        "answer": "B",
        "explanation": "Wernher von Braun yönetiminde geliştirilen V-2 füzesi uzay sınırını aşan ilk insan yapımı nesnedir."
    },
    {
        "question": "Federal Ordu'nun (Bundeswehr) askerleri 'Üniformalı Yurttaş' olarak tanımlayan ve insan onuruna aykırı emirleri reddetme hakkı tanıyan anayasal liderlik felsefesi nedir?",
        "options": ["A) Innere Führung", "B) Befehl ist Befehl", "C) Blitzkrieg", "D) Gleichschaltung"],
        "answer": "A",
        "explanation": "Innere Führung (İçsel Liderlik), Bundeswehr'in vicdani ve anayasal liderlik doktrinidir."
    },
    {
        "question": "Almanya'da zengin eyaletlerin daha düşük gelirli eyaletlere gelir transferi yaparak yaşam şartlarını eşitlemesini sağlayan anayasal sistem nedir?",
        "options": ["A) Solidaritätszuschlag", "B) Länderfinanzausgleich", "C) Marshall Planı", "D) Schuldenbremse"],
        "answer": "B",
        "explanation": "Länderfinanzausgleich, federal eyaletler arasındaki mali dengeleme mekanizmasıdır."
    },
    {
        "question": "Hanse Birliği'nin Kuzey ve Baltık Denizi ticaretinde serbest şehir özerkliğini başlatan ve 'Hansa'nın Kraliçesi' sayılan başkenti neresidir?",
        "options": ["A) Hamburg", "B) Lübeck", "C) Bremen", "D) Danzig"],
        "answer": "B",
        "explanation": "Lübeck, 1159'da kurulan ve Lübeck Hukuku ile 100'den fazla ticaret kentine önderlik eden Hansa başkentidir."
    },
    {
        "question": "1866 Avusturya-Prusya Savaşı'nda (Bruderkrieg) Prusya'nın zafer kazanarak Avusturya'yı Almanya dışına ittiği belirleyici meydan savaşı hangisidir?",
        "options": ["A) Sedan", "B) Leipzig", "C) Königgrätz (Sadowa)", "D) Jena"],
        "answer": "C",
        "explanation": "Helmuth von Moltke'nin sevk ettiği Prusya ordusu 3 Temmuz 1866'da Königgrätz'da Avusturya'yı mağlup etmiştir."
    },
    {
        "question": "1946'da nasyonal sosyalizmin adaletsiz kurallarının yasa sayılamayacağını ve adaletsiz yasanın geçersizliğini formüle eden ünlü hukuk düşünürü kimdir?",
        "options": ["A) Carl Schmitt", "B) Gustav Radbruch", "C) Hans Kelsen", "D) Friedrich Carl von Savigny"],
        "answer": "B",
        "explanation": "Radbruch Formülü, pozitif yasa ile adalet arasındaki çelişki dayanılmaz boyuta ulaştığında yasanın adaletsizliğe boyun eğmesi kuralıdır."
    },
    {
        "question": "Modern sosyolojide Protestan Ahlakı, Rasyonelleşme ve Bürokrasi teorilerini kuran, dünyayı 'büyüsü bozulmuş' (Entzauberung) olarak tanımlayan Alman düşünür kimdir?",
        "options": ["A) Max Weber", "B) Karl Marx", "C) Ferdinand Tönnies", "D) Georg Simmel"],
        "answer": "A",
        "explanation": "Max Weber, İdeal Tipler, Anlamacı Sosyoloji ve meşru egemenlik tipleriyle modern toplum biliminin kurucu babasıdır."
    },
    {
        "question": "1962 Oberhausen Manifestosu ile 'Babaların Sineması Öldü' sloganıyla başlayıp Herzog, Fassbinder ve Wenders'i dünya sahnesine çıkaran sinema akımı nedir?",
        "options": ["A) Weimar Dışavurumculuğu", "B) Yeni Alman Sineması (Neuer Deutscher Film)", "C) Kammerspielfilm", "D) Heimatfilm"],
        "answer": "B",
        "explanation": "Yeni Alman Sineması, 1960'lar ve 70'lerde geçmişle hesaplaşma (Vergangenheitsbewältigung) ve auteur yönetmen sinemasını yaratmıştır."
    },
    {
        "question": "Almanya'nın 2000'de EEG yasasıyla başlattığı, 2011 Fukuşima sonrası hızlandırıp 2023'te tüm nükleer santralleri kapatarak tamamladığı ekolojik dönüşümün adı nedir?",
        "options": ["A) Wirtschaftswunder", "B) Energiewende", "C) Zeitenwende", "D) Gleichschaltung"],
        "answer": "B",
        "explanation": "Energiewende (Enerji Dönüşümü), Almanya'nın nükleerden çıkıp elektriğini rüzgar, güneş ve yenilenebilir kaynaklardan sağlama stratejisidir."
    },
    {
        "question": "Tarihçinin geçmişi ahlaken yargılamak yerine orijinal arşiv belgeleriyle 'gerçekte nasıl olmuşsa öyle' (wie es eigentlich gewesen) aktarması gerektiğini savunan bilimsel tarihyazımının kurucusu kimdir?",
        "options": ["A) Theodor Mommsen", "B) Leopold von Ranke", "C) Oswald Spengler", "D) Johann Gottfried von Herder"],
        "answer": "B",
        "explanation": "Leopold von Ranke, birincil arşiv belgelerine ve Quellenkritik (kaynak tenkidi) ilkelerine dayanan bilimsel tarihyazımının öncüsüdür."
    },
    {
        "question": "Alman Romantizmi'nde Novalis'in eserinde beliren, sonsuz aşkın, bilginin ve metafizik sırların ulaşılamaz sembolü nedir?",
        "options": ["A) Altın Elma", "B) Mavi Çiçek (Blaue Blume)", "C) Kutsal Kâse", "D) Demir Haç"],
        "answer": "B",
        "explanation": "Mavi Çiçek (Blaue Blume), Novalis'in Heinrich von Ofterdingen eserinde geçen ve romantik sonsuzluk arayışını simgeleyen metafizik motiftir."
    },
    {
        "question": "1806 Jena hezimetinden sonra Prusya'da serfliğin kaldırılması, şehir özerkliği ve ticaret serbestisini getiren sivil reform hareketinin önderleri kimlerdir?",
        "options": ["A) Bismarck ve Roon", "B) Stein ve Hardenberg", "C) Schill ve Lützow", "D) Metternich ve Gentz"],
        "answer": "B",
        "explanation": "Stein ve Hardenberg, Ekim Fermanı (1807) ve Şehirler Kanunu (1808) ile modern Prusya yurttaş devletini kurmuşlardır."
    },
    {
        "question": "1880'lerde işçi hareketinin yükselişine karşı dünyada ilk kez zorunlu sağlık, iş kazası ve yaşlılık/emeklilik sigortalarını kuran devlet adamı kimdir?",
        "options": ["A) Otto von Bismarck", "B) Wilhelm I", "C) Friedrich Ebert", "D) Ludwig Erhard"],
        "answer": "A",
        "explanation": "Şansölye Otto von Bismarck, 1883-1889 yılları arasında tarihin ilk modern sosyal güvenlik ve refah devleti yasalarını çıkarmıştır."
    },
    {
        "question": "İktisatta genç milli sanayilerin yabancı tekellere karşı yetişene dek gümrük duvarlarıyla korunması gerektiğini savunan 'Bebek Sanayi' (Erziehungszoll) teorisyeni kimdir?",
        "options": ["A) Karl Marx", "B) Friedrich List", "C) Max Weber", "D) Walter Eucken"],
        "answer": "B",
        "explanation": "Friedrich List, 'Milli Ekonomi Sistemi' (1841) kitabında Bebek Sanayi Korumacılığı ve Zollverein vizyonunu geliştirmiştir."
    },
    {
        "question": "19. yüzyıl başında Berlin'i 'Spree Nehri Üzerindeki Atina' kılan, Altes Museum ve Demir Haç nişanını tasarlayan neoklasik Alman mimarı kimdir?",
        "options": ["A) Walter Gropius", "B) Balthasar Neumann", "C) Karl Friedrich Schinkel", "D) Peter Behrens"],
        "answer": "C",
        "explanation": "Karl Friedrich Schinkel, Prusya'nın baş mimarı olarak Altes Museum, Schauspielhaus ve Demir Haç'ın tasarımcısıdır."
    }
]

FLASHCARDS = [
    {"term": "Auftragstaktik", "ipa": "[ˈaʊ̯fˌtʁaːks.takˌtiːk]", "tr": "Görev Odaklı Komuta", "desc": "Hedefin üst komutanca belirlendiği, yöntemin ise sahadaki subayın inisiyatifine bırakıldığı Prusya harp doktrini."},
    {"term": "Streitbare Demokratie", "ipa": "[ˈʃtʁaɪ̯tbaːʁə demo.kʁaˈtiː]", "tr": "Savunan / Militan Demokrasi", "desc": "Demokrasiyi ortadan kaldırmak isteyen totaliter odaklara karşı özgürlük tanımayan Grundgesetz ilkesi."},
    {"term": "Soziale Marktwirtschaft", "ipa": "[zoˈtsi̯aːlə ˈmaʁktˌvɪʁtʃaft]", "tr": "Sosyal Piyasa Ekonomisi", "desc": "Piyasa rekabeti ile sosyal adaleti dengeleyen Ordoliberalizm kökenli Alman ekonomi modeli."},
    {"term": "Gesamtkunstwerk", "ipa": "[ɡəˈzamtˌkʊnstvɛʁk]", "tr": "Bütünsel Sanat Eseri", "desc": "Wagner'in müziği, şiiri, dramı ve sahne sanatlarını birleştiren opera kuramı."},
    {"term": "Sonderweg", "ipa": "[ˈzɔndɐˌveːk]", "tr": "Özel Yol Tezi", "desc": "Almanya'nın burjuva devrimi olmaksızın feodal aristokrasi vesayetinde modernleştiği tezi."},
    {"term": "Mittelstand", "ipa": "[ˈmɪtl̩ˌʃtant]", "tr": "Gizli Şampiyonlar (KOBİ)", "desc": "Alman sanayisinin omurgası olan, küresel niş pazarlarda dünya lideri aile KOBİ'leri."},
    {"term": "Ostpolitik", "ipa": "[ˈɔstpoliˌtiːk]", "tr": "Yeni Doğu Politikası", "desc": "Willy Brandt'ın Soğuk Savaş'ta Doğu Bloku ile diyaloğu başlatan 'Yakınlaşma Yoluyla Değişim' doktrini."},
    {"term": "Mauer im Kopf", "ipa": "[ˈmaʊ̯ɐ ɪm kɔp͡f]", "tr": "Kafalardaki Duvar", "desc": "1990 birleşmesi sonrasında Doğu ve Batı Almanlar arasındaki süregelen zihinsel bariyer."},
    {"term": "Kulturindustrie", "ipa": "[kʊlˈtuːɐ̯.ɪndʊsˌtʁiː]", "tr": "Kültür Endüstrisi", "desc": "Adorno ve Horkheimer'ın kitleleri pasif tüketicilere dönüştüren meta odaklı popüler kültürü tanımlama kavramı."},
    {"term": "Innere Führung", "ipa": "[ˈɪnəʁə ˈfyːʁʊŋ]", "tr": "İçsel Liderlik", "desc": "Bundeswehr'in askeri körü körüne itaat eden biri değil, anayasa bilincine sahip 'üniformalı yurttaş' gören doktrini."},
    {"term": "Verfremdungseffekt", "ipa": "[fɛɐ̯ˈfʁɛmdʊŋs.ʔɛˌfɛkt]", "tr": "Yabancılaştırma Efekti", "desc": "Bertolt Brecht'in Epik Tiyatro'da seyircinin eleştirel mesafesini korumasını sağlayan dramatik teknik."},
    {"term": "Zeitenwende", "ipa": "[ˈtsaɪ̯tn̩ˌvɛndə]", "tr": "Dönüm Noktası", "desc": "2022 sonrası Almanya'nın güvenlik, enerji ve savunma doktrininde ilan ettiği tarihi stratejik makas değişimi."},
    {"term": "Radbruchsche Formel", "ipa": "[ˈʁat.bʁʊx.ʃə ˈfɔʁ.ml̩]", "tr": "Radbruch Adalet Formülü", "desc": "Pozitif yasa ile adalet arasındaki çelişki dayanılmaz dereceye vardığında yasanın adaletsizliğe boyun eğmesi ve geçersiz olması kuralı."},
    {"term": "Energiewende", "ipa": "[ʔenɛʁˈɡiːˌvɛndə]", "tr": "Enerji Dönüşümü", "desc": "Almanya'nın nükleer ve fosil yakıtlardan çıkıp yenilenebilir ve yeşil hidrojen enerjisine geçişini sağlayan ulusal strateji."},
    {"term": "Deutscher Dualismus", "ipa": "[ˈdɔɪ̯t͡ʃɐ duaˈlɪsmʊs]", "tr": "Alman İkiliği", "desc": "1740–1866 arasında Almanca konuşan dünyanın liderliği için Protestan Prusya ile Katolik Avusturya arasında süren tarihi rekabet."},
    {"term": "Atomausstieg", "ipa": "[aˈtoːmˌʔaʊ̯s.ʃtiːk]", "tr": "Nükleerden Kesin Çıkış", "desc": "15 Nisan 2023 gecesi son üç reaktörün kapatılmasıyla Almanya'nın nükleer enerjiyi tamamen sonlandırması kararı."},
    {"term": "Lübisches Recht", "ipa": "[ˈlyːbɪʃəs ʁɛçt]", "tr": "Lübeck Şehir Hukuku", "desc": "Hanse Birliği'nin tüccar özerkliği ve deniz ticaret ilkelerini düzenleyen, 100'den fazla Baltık kentine yayılan tarihi hukuk düzeni."},
    {"term": "Gemeinschaft und Gesellschaft", "ipa": "[ɡəˈmaɪ̯n.ʃaft ʊnt ɡəˈzɛl.ʃaft]", "tr": "Cemaat ve Cemiyet", "desc": "Ferdinand Tönnies'in organik duygusal bağlara dayalı 'Cemaat' ile modern sözleşmeli anonim 'Cemiyet' ayrımı."},
    {"term": "Allgemeiner Teil", "ipa": "[ʔalɡəˈmaɪ̯nɐ taɪ̯l]", "tr": "Genel Kısım (BGB)", "desc": "Alman Medeni Kanunu'nun başında yer alan ve tüm özel hukuka uygulanan kuralları toplayan devrimci soyutlama mimarisi."},
    {"term": "Wie es eigentlich gewesen", "ipa": "[viː ɛs ˈaɪ̯ɡŋ̩tlɪç ɡəˈveːzn̩]", "tr": "Gerçekte Nasıl Cereyan Ettiği", "desc": "Leopold von Ranke'nin bilimsel tarihyazımında ahlak dersi vermek yerine olayları belgelerle olduğu gibi aktarma ilkesi."},
    {"term": "Sehnsucht", "ipa": "[ˈzeːnˌzʊxt]", "tr": "Varoluşsal Özlem / Hasret", "desc": "Alman Romantizmi'nde asla ulaşılamayacak sonsuz bir hedefe, manevi vatana veya aşka duyulan derin melankolik arzu."},
    {"term": "Naturphilosophie", "ipa": "[naˈtuːɐ̯.filozoˌfiː]", "tr": "Doğa Felsefesi", "desc": "Schelling'in doğayı mekanik bir saat düzeneği değil, kademe kademe kendini bilinçlendiren organik ve yaşayan kozmik bir bütün gören felsefesi."},
    {"term": "Befreiungskriege", "ipa": "[bəˈfaɪ̯ʊŋsˌkʁiːɡə]", "tr": "Kurtuluş Savaşları (1813)", "desc": "Prusya ve müttefiklerinin Napolyon boyunduruğuna son verdiği, modern Alman bayrağının renklerini doğuran milli seferberlik dönemi."},
    {"term": "Erziehungszoll", "ipa": "[ʔɛɐ̯ˈtsiːʊŋsˌtsɔl]", "tr": "Bebek Sanayi Korumacılığı", "desc": "Friedrich List'in genç milli sanayilerin olgunlaşıp rekabet gücü kazanana dek gümrük duvarlarıyla korunması doktrini."},
    {"term": "Deutscher Werkbund", "ipa": "[ˈdɔɪ̯t͡ʃɐ ˈvɛʁkˌbʊnt]", "tr": "Alman İş Birliği (1907)", "desc": "Sanat, zanaat ve sanayiyi birleştirerek Peter Behrens, AEG ve Bauhaus öncülüğünde modern endüstriyel tasarımı başlatan birlik."}
]

FEDERAL_STATES = [
    {"name": "Baden-Württemberg", "capital": "Stuttgart", "pop": "11.3M", "gdp": "570 Milyar €", "profile": "Otomotiv ve inovasyon kalbi (Mercedes, Porsche, Bosch, SAP), Kara Ormanlar."},
    {"name": "Bayern (Bavyera)", "capital": "München", "pop": "13.4M", "gdp": "710 Milyar €", "profile": "Almanya'nın en büyük eyaleti; BMW, Siemens, Allianz, yüksek teknoloji ve Bavyera Alpleri."},
    {"name": "Berlin", "capital": "Berlin", "pop": "3.8M", "gdp": "180 Milyar €", "profile": "Federal başkent, startup ve yaratıcı sanat merkezi, Soğuk Savaş tarihi ve Brandenburg Kapısı."},
    {"name": "Brandenburg", "capital": "Potsdam", "pop": "2.6M", "gdp": "88 Milyar €", "profile": "Başkenti çevreleyen göller bölgesi; Sanssouci Sarayı, Tesla Gigafactory Berlin-Brandenburg."},
    {"name": "Bremen", "capital": "Bremen", "pop": "0.7M", "gdp": "38 Milyar €", "profile": "İki şehirli kadim Hansa eyaleti (Bremen & Bremerhaven), denizcilik, havacılık ve liman sanayisi."},
    {"name": "Hamburg", "capital": "Hamburg", "pop": "1.9M", "gdp": "145 Milyar €", "profile": "Avrupa'nın 3. büyük limanı, medya ve Airbus havacılık üssü, Elbphilharmonie."},
    {"name": "Hessen", "capital": "Wiesbaden", "pop": "6.4M", "gdp": "325 Milyar €", "profile": "Kıta Avrupası'nın finans başkenti Frankfurt (EZB / ECB), devasa havalimanı ve kimya sanayisi."},
    {"name": "Mecklenburg-Vorpommern", "capital": "Schwerin", "pop": "1.6M", "gdp": "53 Milyar €", "profile": "Baltık kıyıları, Rügen Adası, Hansa şehirleri (Rostock) ve tatil/turizm cenneti."},
    {"name": "Niedersachsen", "capital": "Hannover", "pop": "8.1M", "gdp": "340 Milyar €", "profile": "Volkswagen merkezi (Wolfsburg), rüzgâr enerjisi, tarım ve Kuzey Denizi kıyıları."},
    {"name": "Nordrhein-Westfalen (NRW)", "capital": "Düsseldorf", "pop": "18.1M", "gdp": "795 Milyar €", "profile": "En kalabalık eyalet ve ekonomik dev; Ruhr Havzası, Köln Katedrali, kimya ve çelik devleri."},
    {"name": "Rheinland-Pfalz", "capital": "Mainz", "pop": "4.2M", "gdp": "165 Milyar €", "profile": "Gutenberg matbaası, Ren şarap bağları, Ludwigshafen kimya merkezi (BASF)."},
    {"name": "Saarland", "capital": "Saarbrücken", "pop": "1.0M", "gdp": "38 Milyar €", "profile": "Fransa sınırında kömür ve çelik mirası, Völklinger Hütte UNESCO sanayi anıtı."},
    {"name": "Sachsen", "capital": "Dresden", "pop": "4.1M", "gdp": "145 Milyar €", "profile": "'Silicon Saxony' mikroçip üssü, Leipzig kültür merkezi, Barok Dresden mimarisi."},
    {"name": "Sachsen-Anhalt", "capital": "Magdeburg", "pop": "2.2M", "gdp": "70 Milyar €", "profile": "Martin Luther ve Reformasyon beşiği (Wittenberg), Bauhaus Dessau, kimya üçgeni."},
    {"name": "Schleswig-Holstein", "capital": "Kiel", "pop": "3.0M", "gdp": "115 Milyar €", "profile": "Kuzey ve Baltık Denizi arası köprü; rüzgâr enerjisi lideri, Hansa kraliçesi Lübeck."},
    {"name": "Thüringen", "capital": "Erfurt", "pop": "2.1M", "gdp": "71 Milyar €", "profile": "Almanya'nın yeşil kalbi; Weimar Klasiği (Goethe & Schiller), Wartburg Kalesi, optik sanayisi (Zeiss)."}
]

def search_corpus(query: str):
    print(f"\n[ARAMA] Külliyat İçi Arama: '{query}'")
    print("=" * 70)
    
    matches_count = 0
    pattern = re.compile(re.escape(query), re.IGNORECASE)
    
    for md_file in sorted(ROOT_DIR.glob("**/*.md")):
        if ".git" in md_file.parts or md_file.name == "alman_kulliyati_tum_metinler.md":
            continue
        try:
            with open(md_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
        except Exception:
            continue
            
        file_matches = []
        for idx, line in enumerate(lines, 1):
            if pattern.search(line):
                file_matches.append((idx, line.strip()))
                
        if file_matches:
            rel_path = md_file.relative_to(ROOT_DIR)
            print(f"\n[DOSYA] {rel_path} ({len(file_matches)} eşleşme):")
            for line_no, content in file_matches[:5]:
                print(f"   [Satır {line_no:4d}]: {content}")
            if len(file_matches) > 5:
                print(f"   ... ve {len(file_matches) - 5} satır daha.")
            matches_count += len(file_matches)
            
    print("\n" + "=" * 70)
    print(f"Toplam {matches_count} eşleşme bulundu.\n")

def show_stats():
    print("\n[İSTATİSTİK] ALMAN KÜLLİYATI HACİM VE ANALİZ RAPORU (v5.0)")
    print("=" * 75)
    
    total_words = 0
    total_chars = 0
    total_lines = 0
    doc_data = []
    
    for md_file in sorted(ROOT_DIR.glob("**/*.md")):
        if ".git" in md_file.parts or md_file.name == "alman_kulliyati_tum_metinler.md":
            continue
        try:
            with open(md_file, "r", encoding="utf-8") as f:
                text = f.read()
        except Exception:
            continue
            
        lines = text.splitlines()
        words = len(re.findall(r'\b\w+\b', text))
        chars = len(text)
        reading_time_min = max(1, round(words / 200))
        
        total_words += words
        total_chars += chars
        total_lines += len(lines)
        
        doc_data.append((md_file.relative_to(ROOT_DIR), len(lines), words, reading_time_min))
        
    print(f"{'DOKÜMAN':<55} | {'SATIR':>6} | {'KELİME':>7} | {'OKUMA SÜRESİ':>12}")
    print("-" * 85)
    for path, lines, words, rtime in doc_data:
        print(f"{str(path):<55} | {lines:>6} | {words:>7} | ~{rtime:>2} dakika")
        
    print("=" * 85)
    print(f"Toplam Doküman Sayısı : {len(doc_data)} dosya")
    print(f"Toplam Satır Sayısı    : {total_lines:,} satır")
    print(f"Toplam Kelime Sayısı   : {total_words:,} kelime")
    print(f"Toplam Karakter Sayısı : {total_chars:,} karakter")
    print(f"Tahmini Külliyat Okuma : ~{round(total_words / 200)} dakika (~{round(total_words / 200 / 60, 1)} saat)")
    print("=" * 85 + "\n")

def show_states():
    print("\n[FEDERAL YAPI] ALMANYA'NIN 16 FEDERAL EYALETİ (LÄNDER ATLASI)")
    print("=" * 85)
    print(f"{'EYALET':<24} | {'BAŞKENT':<12} | {'NÜFUS':<6} | {'GSYİH':<14} | {'EKONOMİK PROFİL'}")
    print("-" * 85)
    for s in FEDERAL_STATES:
        print(f"{s['name']:<24} | {s['capital']:<12} | {s['pop']:<6} | {s['gdp']:<14} | {s['profile'][:40]}...")
    print("=" * 85 + "\n")

def run_quiz():
    print("\n[QUIZ] ALMAN KÜLLİYATI - İNTERAKTİF BİLGİ YARIŞMASI (v5.0 - 25 SORU)")
    print("=" * 70)
    print("Germen tarihi, felsefesi, askeri doktrinleri, sinema, bilim, hukuk, sosyoloji ve Energiewende testi.")
    print("Çıkmak için 'q' yazabilirsiniz.\n")
    
    questions = list(QUIZ_QUESTIONS)
    random.shuffle(questions)
    score = 0
    
    for i, q in enumerate(questions, 1):
        print(f"Soru {i}/{len(questions)}: {q['question']}\n")
        for opt in q['options']:
            print(f"  {opt}")
        print()
        
        user_ans = input("Cevabınız (A/B/C/D): ").strip().upper()
        if user_ans == "Q":
            print("\nTest sonlandırıldı.")
            break
            
        if user_ans == q["answer"]:
            print("[DOĞRU] Tebrikler!")
            score += 1
        else:
            print(f"[YANLIŞ] Doğru cevap: {q['answer']}")
            
        print(f"[BİLGİ] Açıklama: {q['explanation']}\n")
        print("-" * 70)
        
    print(f"\nTest Tamamlandı! Skorunuz: {score} / {len(questions)} (%{int(score/len(questions)*100)})")
    if score == len(questions):
        print("Mükemmel! Tam bir Alman Külliyatı Uzmanı!")
    elif score >= len(questions) * 0.7:
        print("Harika bir bilgi düzeyi!")
    else:
        print("Külliyat dokümanlarını inceleyerek bilginizi pekiştirebilirsiniz.\n")

def run_flashcards():
    print("\n[FLASHCARDS] ALMAN KÜLLİYATI ÖĞRENME KARTLARI (25 KART)")
    print("=" * 70)
    print("Kartın arka yüzünü görmek için Enter'a basın. Sonraki karta geçmek için tekrar Enter'a basın.")
    print("Çıkmak için 'q' yazabilirsiniz.\n")
    
    cards = list(FLASHCARDS)
    random.shuffle(cards)
    
    for i, card in enumerate(cards, 1):
        print(f"--- KART {i}/{len(cards)} ---")
        print(f"Almanca Terim : {card['term']}")
        print(f"Telaffuz (IPA): {card['ipa']}")
        cmd = input("\n[Anlamı görmek için Enter]").strip().lower()
        if cmd == 'q':
            break
        print(f"Türkçe Karşılık : {card['tr']}")
        print(f"Açıklama        : {card['desc']}")
        print("-" * 70)
        cmd2 = input("[Sonraki kart için Enter]").strip().lower()
        if cmd2 == 'q':
            break
        print()

def read_document(query: str):
    matched_file = None
    for md_file in ROOT_DIR.glob("**/*.md"):
        if ".git" in md_file.parts or md_file.name == "alman_kulliyati_tum_metinler.md":
            continue
        if query.lower() in md_file.stem.lower():
            matched_file = md_file
            break
            
    if not matched_file:
        print(f"❌ '{query}' ile eşleşen bir monografi bulunamadı.")
        return
        
    print(f"\n📖 [OKUYUCU] {matched_file.name}\n" + "=" * 70 + "\n")
    try:
        with open(matched_file, "r", encoding="utf-8") as f:
            print(f.read())
    except Exception as e:
        print(f"Okuma hatası: {e}")
    print("\n" + "=" * 70 + "\n")

def interactive_reader():
    print("\n" + "=" * 70)
    print("📚 ALMAN KÜLLİYATI - İNTERAKTİF TERMİNAL KÜTÜPHANESİ")
    print("=" * 70)
    
    md_files = [
        f for f in sorted(DOCS_DIR.glob("**/*.md"))
        if f.name != "alman_kulliyati_tum_metinler.md"
    ]
    
    for idx, f in enumerate(md_files, 1):
        rel = f.relative_to(DOCS_DIR)
        print(f"[{idx:2d}] {str(rel)}")
        
    print("\nOkumak istediğiniz doküman numarasını girin (Çıkış: q):")
    choice = input("Seçiminiz: ").strip()
    if choice.lower() == 'q':
        return
    try:
        c_idx = int(choice) - 1
        if 0 <= c_idx < len(md_files):
            read_document(md_files[c_idx].stem)
        else:
            print("Geçersiz numara.")
    except ValueError:
        print("Geçersiz giriş.")

def export_json(output_path: Path):
    print(f"\n[JSON DIŞA AKTARIM] Külliyat JSON API formatına derleniyor...")
    corpus_data = {
        "title": "Alman Külliyatı",
        "description": "Germen kabilelerinden modern sanayi, hukuk, felsefe, mitoloji, mimarlık, iktisat, jeopolitik, sinema, sosyoloji ve ekolojik dönüşüme kapsamlı açık kaynaklı dijital ansiklopedi",
        "version": "5.0",
        "documents": []
    }
    
    for md_file in sorted(DOCS_DIR.glob("**/*.md")):
        if md_file.name == "alman_kulliyati_tum_metinler.md":
            continue
        try:
            with open(md_file, "r", encoding="utf-8") as f:
                content = f.read()
            first_line = content.splitlines()[0].replace("#", "").strip() if content else md_file.stem
            words = len(re.findall(r'\b\w+\b', content))
            reading_time_min = max(1, round(words / 200))
            
            corpus_data["documents"].append({
                "path": str(md_file.relative_to(ROOT_DIR)).replace("\\", "/"),
                "filename": md_file.name,
                "title": first_line,
                "category": md_file.parent.name,
                "words": words,
                "reading_time_minutes": reading_time_min,
                "content": content
            })
        except Exception as e:
            print(f"Okuma hatası {md_file}: {e}")
            
    with open(output_path, "w", encoding="utf-8") as out:
        json.dump(corpus_data, out, ensure_ascii=False, indent=2)
        
    print(f"[BAŞARILI] JSON API dosyası oluşturuldu: {output_path} ({len(corpus_data['documents'])} doküman)\n")

def sanitize_links_for_dossier(content: str) -> str:
    content = re.sub(r'\[([^\]]+)\]\((?:\.\.\/|[a-zA-Z0-9_\-\/]+\/)?([a-zA-Z0-9_\-]+)\.md(?:#[^)]*)?\)', r'**\1**', content)
    content = re.sub(r'<p align="center">[\s\S]*?<\/p>', '', content)
    return content

def export_dossier(output_path: Path):
    print(f"\n[DERLEME] Külliyat Tek Parça Dosya Olarak Derleniyor...")
    
    modules = [
        ("Antik ve Orta Çağ", DOCS_DIR / "01_antik_ve_orta_cag"),
        ("Prusya ve İmparatorluk", DOCS_DIR / "02_prusya_ve_imparatorluk"),
        ("20. Yüzyıl ve Harp Tarihi", DOCS_DIR / "03_yirminci_yuzyil_ve_harp_tarihi"),
        ("Germen Halkları ve Dil", DOCS_DIR / "04_germen_halklari_ve_dil"),
        ("Felsefe, Sanat ve Sanayi", DOCS_DIR / "05_felsefe_sanat_ve_sanayi"),
        ("Kültür, Müzik ve Edebiyat", DOCS_DIR / "06_kultur_ve_sanat"),
        ("Bilim, Teknoloji ve Ağır Sanayi", DOCS_DIR / "07_bilim_teknoloji_ve_sanayi"),
        ("Hukuk, Devlet ve Ekonomi", DOCS_DIR / "08_hukuk_devlet_ve_ekonomi"),
        ("Jeopolitik ve Dış Politika", DOCS_DIR / "09_jeopolitik_ve_dis_politika"),
        ("Mitoloji ve Folklor", DOCS_DIR / "10_mitoloji_ve_folklor"),
        ("Sosyoloji ve Toplum Yapısı", DOCS_DIR / "11_sosyoloji_ve_zihniyet_analizi"),
        ("Coğrafya, Eyaletler ve Federalizm", DOCS_DIR / "12_cografya_ve_federal_yapi"),
    ]
    
    dossier_content = []
    dossier_content.append("# Alman Külliyatı: Bütünleşik Külliyat Metni (v5.0)\n\n")
    dossier_content.append("> *Germen Kabilelerinden Modern Sanayi, Hukuk, Felsefe, Mitoloji, Mimarlık, İktisat, Jeopolitik, Havacılık, Sinema, Sosyoloji ve Energiewende'ye Kapsamlı Başvuru Eseri*\n\n")
    dossier_content.append("---\n\n## İçindekiler\n\n")
    
    collected_files = []
    for mod_title, mod_dir in modules:
        if mod_dir.exists():
            for f in sorted(mod_dir.glob("*.md")):
                collected_files.append((mod_title, f))
                
    for mod_title, f in collected_files:
        doc_name = f.stem.replace("_", " ").title()
        anchor = f.stem.replace("_", "-")
        dossier_content.append(f"- **{mod_title}:** [{doc_name}](#{anchor})\n")
        
    dossier_content.append("\n---\n\n")
    
    for mod_title, f in collected_files:
        try:
            with open(f, "r", encoding="utf-8") as doc_file:
                content = doc_file.read()
                content = sanitize_links_for_dossier(content)
                dossier_content.append(f"\n\n<!-- MODÜL: {mod_title} -->\n<a id=\"{f.stem.replace('_', '-')}\"></a>\n\n" + content + "\n\n---\n")
        except Exception as e:
            print(f"Hata ({f}): {e}")
            
    for extra in [DOCS_DIR / "sozluk_ve_kavramlar.md", DOCS_DIR / "kaynakca_ve_okuma_rehberi.md"]:
        if extra.exists():
            try:
                with open(extra, "r", encoding="utf-8") as doc_file:
                    content = doc_file.read()
                    content = sanitize_links_for_dossier(content)
                    dossier_content.append(f"\n\n<a id=\"{extra.stem.replace('_', '-')}\"></a>\n\n" + content + "\n\n---\n")
            except Exception as e:
                print(f"Hata ({extra}): {e}")
                
    with open(output_path, "w", encoding="utf-8") as out:
        out.write("".join(dossier_content))
        
    print(f"[BAŞARILI] Dosya oluşturuldu: {output_path} ({len(''.join(dossier_content))} karakter)\n")

def main():
    parser = argparse.ArgumentParser(description="Alman Külliyatı CLI ve Yönetim Aracı (v5.0)")
    parser.add_argument("-s", "--search", type=str, help="Külliyat içerisinde tam metin arama yap")
    parser.add_argument("--stats", action="store_true", help="Külliyat hacim ve istatistik analizi")
    parser.add_argument("--states", "--eyaletler", action="store_true", help="16 Federal Eyalet atlasını ve ekonomik profilini göster")
    parser.add_argument("-q", "--quiz", action="store_true", help="İnteraktif bilgi yarışmasını başlat")
    parser.add_argument("-f", "--flashcards", action="store_true", help="Terminal öğrenme kartları (flashcards) modunu başlat")
    parser.add_argument("-r", "--read", type=str, help="Belirtilen monografiyi terminalde oku")
    parser.add_argument("-i", "--interactive", action="store_true", help="İnteraktif terminal kütüphane menüsünü aç")
    parser.add_argument("-e", "--export", nargs="?", const=str(DOCS_DIR / "alman_kulliyati_tum_metinler.md"), help="Tüm külliyatı tek bir Markdown dosyasına derle")
    parser.add_argument("--json-export", nargs="?", const=str(ROOT_DIR / "kulliyat.json"), help="Tüm külliyatı JSON formatında dışa aktar")
    
    args = parser.parse_args()
    
    if args.search:
        search_corpus(args.search)
    elif args.stats:
        show_stats()
    elif args.states:
        show_states()
    elif args.quiz:
        run_quiz()
    elif args.flashcards:
        run_flashcards()
    elif args.read:
        read_document(args.read)
    elif args.interactive:
        interactive_reader()
    elif args.export:
        export_dossier(Path(args.export))
    elif args.json_export:
        export_json(Path(args.json_export))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
