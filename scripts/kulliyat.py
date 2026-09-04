#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Alman Külliyatı - CLI & Yönetim Aracı
Külliyat içi arama, istatistik analizi, interaktif bilgi testi (quiz)
ve tüm metinleri tek parça birleşik dokümana derleme desteği sunar.
"""

import os
import sys
import re
import argparse
import random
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
        "question": "Havadaki azottan sentetik amonyak üreterek hem tarım gübresi devrimini hem de harp kimyasını başlatan süreç kimlerin adını taşır?",
        "options": ["A) Planck-Heisenberg", "B) Haber-Bosch", "C) Liebig-Virchow", "D) Benz-Daimler"],
        "answer": "B",
        "explanation": "Fritz Haber ve Carl Bosch, amonyak sentezleyerek modern tarım ve kimya sanayisini kurmuştur."
    }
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
        
    print(f"{'DOKÜMAN':<48} | {'SATIR':>6} | {'KELİME':>7} | {'OKUMA SÜRESİ':>12}")
    print("-" * 75)
    for path, lines, words, rtime in doc_data:
        print(f"{str(path):<48} | {lines:>6} | {words:>7} | ~{rtime:>2} dakika")
        
    print("=" * 75)
    print(f"Toplam Doküman Sayısı : {len(doc_data)} dosya")
    print(f"Toplam Satır Sayısı    : {total_lines:,} satır")
    print(f"Toplam Kelime Sayısı   : {total_words:,} kelime")
    print(f"Toplam Karakter Sayısı : {total_chars:,} karakter")
    print(f"Tahmini Külliyat Okuma : ~{round(total_words / 200)} dakika (~{round(total_words / 200 / 60, 1)} saat)")
    print("=" * 75 + "\n")

def run_quiz():
    print("\n[QUIZ] ALMAN KÜLLİYATI - İNTERAKTİF BİLGİ YARIŞMASI")
    print("=" * 70)
    print("Germen tarihi, felsefesi, askeri doktrinleri ve anayasa hukuku testi.")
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

def sanitize_links_for_dossier(content: str) -> str:
    # Convert relative file markdown links to internal anchor links or keep text
    # e.g. [Teutoburg Ormanı](teutoburg_ormani.md) -> **Teutoburg Ormanı**
    content = re.sub(r'\[([^\]]+)\]\((?:\.\.\/|[a-zA-Z0-9_\-\/]+\/)?([a-zA-Z0-9_\-]+)\.md(?:#[^)]*)?\)', r'**\1**', content)
    # Remove HTML image tags that use relative paths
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
    ]
    
    dossier_content = []
    dossier_content.append("# Alman Külliyatı: Bütünleşik Külliyat Metni\n\n")
    dossier_content.append("> *Germen Kabilelerinden Modern Sanayi, Hukuk, Felsefe ve Askeri Doktrinlere Kapsamlı Başvuru Eseri*\n\n")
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
    parser = argparse.ArgumentParser(description="Alman Külliyatı CLI ve Yönetim Aracı")
    parser.add_argument("-s", "--search", type=str, help="Külliyat içerisinde tam metin arama yap")
    parser.add_argument("--stats", action="store_true", help="Külliyat hacim ve istatistik analizi")
    parser.add_argument("-q", "--quiz", action="store_true", help="İnteraktif bilgi yarışmasını başlat")
    parser.add_argument("-e", "--export", nargs="?", const=str(DOCS_DIR / "alman_kulliyati_tum_metinler.md"), help="Tüm külliyatı tek bir Markdown dosyasına derle")
    
    args = parser.parse_args()
    
    if args.search:
        search_corpus(args.search)
    elif args.stats:
        show_stats()
    elif args.quiz:
        run_quiz()
    elif args.export:
        export_dossier(Path(args.export))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
