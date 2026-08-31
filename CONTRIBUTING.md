# Alman Külliyatı Katkı ve Rehber İlkeleri

Bu proje, Germen dünyasının tarihsel, felsefi, askeri, sosyolojik ve dilbilimsel birikimini nesnel, derinlemesine ve akademik bir hassasiyetle Türkçe literatüre kazandırmayı amaçlamaktadır.

Projeye katkıda bulunmak isteyen araştırmacı ve yazarların aşağıdaki ilkelere özen göstermesi beklenir:

---

## 1. Temel Yazım ve Metodoloji İlkeleri

1. **Akademik Tarafsızlık ve Nesnellik:**
   - Olaylar dönemin sosyo-politik şartları içinde, anakronizmden kaçınılarak ele alınmalıdır.
   - İdeolojik, hamasi veya indirgemeci yaklaşımlar yerine birincil ve güvenilir ikincil kaynaklara dayalı analizler tercih edilmelidir.
   - Hassas tarihsel dönemler (örneğin Weimar ve III. Reich dönemi) analiz edilirken askeri, lojistik, idari ve etik boyutlar bütüncül bir yaklaşımla ele alınmalıdır.

2. **Orijinal Terminoloji ve Dil Titizliği:**
   - Almanca ve Latince terimler ilk geçtikleri yerde italik ve parantez içi Türkçe karşılıklarıyla (*Auftragstaktik* - Görev Odaklı Komuta; *Kleinstaaterei* - Çok Parçalı Düzen vb.) verilmelidir.
   - Alıntılarda orijinal metin ve güvenilir Türkçe tercümesi birlikte yer almalıdır.

3. **Dokümantasyon Standartları:**
   - Tüm dosyalar **UTF-8 (BOM'suz)** formatında kaydedilmelidir.
   - Markdown başlık hiyerarşisi (`#`, `##`, `###`) tutarlı olmalıdır.
   - Her modülün sonunda yararlanılan kaynaklar (Bibliyografya) ve ilgili diğer külliyat belgelerine bağlantılar (Çapraz Referanslar) bulunmalıdır.

---

## 2. Dizin ve Dosya Düzeni

Yeni bir içerik eklerken belirlenen dizin şemasına riayet ediniz:

- `docs/01_antik_ve_orta_cag/`: Antik Germenler, Roma temasları, Kutsal Roma ve Reformasyon.
- `docs/02_prusya_ve_imparatorluk/`: Prusya askeri/idari geleneği, Bismarck dönemi ve 1871 Birleşmesi.
- `docs/03_yirminci_yuzyil_ve_harp_tarihi/`: Weimar Cumhuriyeti, II. Dünya Savaşı analitiği ve Soğuk Savaş/Birleşme.
- `docs/04_germen_halklari_ve_dil/`: Germen dil ağacı, fonetik kaymalar, İsviçre, Avusturya ve Felemenk bağlamı.
- `docs/05_felsefe_sanat_ve_sanayi/`: Alman felsefesi, edebiyat, Bauhaus, sanayi modeli (*Mittelstand*) ve mühendislik normları.

---

## 3. Katkı Süreci (Pull Request Adımları)

1. Depoyu forklayın (`Fork`).
2. Yeni bir özellik veya konu dalı oluşturun: `git checkout -b ozellik/yeni-konu-basligi`.
3. Değişikliklerinizi yapın ve dosyaların UTF-8 olduğunu kontrol edin.
4. Anlaşılır bir commit mesajı yazın: `git commit -m "docs: Martin Luther ve Reformasyon analizi eklendi"`.
5. Dalınızı GitHub'a gönderin: `git push origin ozellik/yeni-konu-basligi`.
6. Bir Pull Request açarak çalışmanızı incelemeye sunun.

---

> *"Sapere aude!"* *(Aklını kullanma cesaretini göster!)* — **Immanuel Kant**
