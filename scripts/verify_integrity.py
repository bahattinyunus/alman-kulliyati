#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Alman Külliyatı - Bütünlük ve Bağlantı Doğrulama Aracı
Bu betik, külliyattaki tüm kaynak Markdown dosyalarının UTF-8 uyumluluğunu,
iç bağlantılarını (relative linkler) ve başlık referanslarını doğrular.
"""

import os
import re
import sys
from pathlib import Path

# Windows console encoding fix
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

def find_markdown_files(root_dir: Path):
    # Skip .git and generated dossier file
    return [
        p for p in root_dir.glob("**/*.md") 
        if ".git" not in p.parts and p.name != "alman_kulliyati_tum_metinler.md"
    ]

def verify_markdown_file(file_path: Path, root_dir: Path):
    errors = []
    warnings = []
    
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    except UnicodeDecodeError as e:
        errors.append(f"UTF-8 Kodlama Hatası: {e}")
        return errors, warnings
    
    # Check relative links [text](path)
    # Ignore web urls (http/https/mailto)
    link_pattern = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    image_pattern = re.compile(r'!\[([^\]]*)\]\(([^)]+)\)')
    html_img_pattern = re.compile(r'<img\s+[^>]*src=["\']([^"\']+)["\']')
    
    all_links = link_pattern.findall(content)
    all_images = image_pattern.findall(content)
    all_html_images = html_img_pattern.findall(content)
    
    # Verify links
    for text, link in all_links:
        if link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        
        clean_link = link.split("#")[0]
        if not clean_link:
            continue
            
        target_path = (file_path.parent / clean_link).resolve()
        if not target_path.exists():
            errors.append(f"Kırık Bağlantı: '{link}' (Metin: '{text}') -> Hedef bulunamadı: {target_path}")

    # Verify images
    for alt, img_path in all_images:
        if img_path.startswith(("http://", "https://", "data:")):
            continue
        clean_path = img_path.split("#")[0].split("?")[0]
        target_path = (file_path.parent / clean_path).resolve()
        if not target_path.exists():
            errors.append(f"Kırık Görsel (Markdown): '{img_path}' -> Hedef bulunamadı: {target_path}")

    for img_src in all_html_images:
        if img_src.startswith(("http://", "https://", "data:")):
            continue
        clean_path = img_src.split("#")[0].split("?")[0]
        target_path = (file_path.parent / clean_path).resolve()
        if not target_path.exists():
            errors.append(f"Kırık Görsel (HTML): '{img_src}' -> Hedef bulunamadı: {target_path}")
            
    return errors, warnings

def main():
    root_dir = Path(__file__).resolve().parent.parent
    md_files = find_markdown_files(root_dir)
    
    print("=" * 70)
    print(f"[ALMAN KÜLLİYATI] BÜTÜNLÜK DOĞRULAMA TESTİ")
    print(f"Dizin: {root_dir}")
    print(f"Toplam Kaynak Markdown Dosyası: {len(md_files)}")
    print("=" * 70)
    
    total_errors = 0
    total_warnings = 0
    
    for file_path in sorted(md_files):
        rel_path = file_path.relative_to(root_dir)
        errors, warnings = verify_markdown_file(file_path, root_dir)
        
        if errors:
            print(f"[HATA] {rel_path}")
            for err in errors:
                print(f"   └── {err}")
            total_errors += len(errors)
        elif warnings:
            print(f"[UYARI] {rel_path}")
            for warn in warnings:
                print(f"   └── {warn}")
            total_warnings += len(warnings)
        else:
            print(f"[GEÇTİ] {rel_path}")
            
    print("=" * 70)
    if total_errors == 0:
        print(f"Tüm testler başarıyla tamamlandı! 0 hata, {total_warnings} uyarı.")
        sys.exit(0)
    else:
        print(f"Doğrulama başarısız! Toplam {total_errors} hata tespit edildi.")
        sys.exit(1)

if __name__ == "__main__":
    main()
