#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Alman Külliyatı - CLI & Yönetim Aracı (v3.0)
Külliyat içi arama, istatistik analizi, interaktif bilgi testi (quiz),
öğrenme kartları (flashcards), terminal doküman okuyucu, JSON API ve e-kitap derleyici.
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
    {"term": "Zeitenwende", "ipa": "[ˈtsaɪ̯tn̩ˌvɛndə]", "tr": "Dönüm Noktası", "desc": "2022 sonrası Almanya'nın güvenlik, enerji ve savunma doktrininde ilan ettiği tarihi stratejik makas değişimi."}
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
    print("\n[İSTATİSTİK] ALMAN KÜLLİYATI HACİM VE ANALİZ RAPORU")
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

def run_quiz():
    print("\n[QUIZ] ALMAN KÜLLİYATI - İNTERAKTİF BİLGİ YARIŞMASI")
    print("=" * 70)
    print("Germen tarihi, felsefesi, askeri doktrinleri, sinema, bilim ve anayasa hukuku testi.")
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
    print("\n[FLASHCARDS] ALMAN KÜLLİYATI ÖĞRENME KARTLARI")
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
        "description": "Germen kabilelerinden modern çağa kapsamlı açık kaynaklı dijital ansiklopedi",
        "version": "3.0",
        "documents": []
    }
    
    for md_file in sorted(DOCS_DIR.glob("**/*.md")):
        if md_file.name == "alman_kulliyati_tum_metinler.md":
            continue
        try:
            with open(md_file, "r", encoding="utf-8") as f:
                content = f.read()
            first_line = content.splitlines()[0].replace("#", "").strip() if content else md_file.stem
            corpus_data["documents"].append({
                "path": str(md_file.relative_to(ROOT_DIR)).replace("\\", "/"),
                "filename": md_file.name,
                "title": first_line,
                "category": md_file.parent.name,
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
    dossier_content.append("# Alman Külliyatı: Bütünleşik Külliyat Metni (v3.0)\n\n")
    dossier_content.append("> *Germen Kabilelerinden Modern Sanayi, Hukuk, Felsefe, Mitoloji, Jeopolitik, Havacılık ve Federal Yapıya Kapsamlı Başvuru Eseri*\n\n")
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
    parser = argparse.ArgumentParser(description="Alman Külliyatı CLI ve Yönetim Aracı (v3.0)")
    parser.add_argument("-s", "--search", type=str, help="Külliyat içerisinde tam metin arama yap")
    parser.add_argument("--stats", action="store_true", help="Külliyat hacim ve istatistik analizi")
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
