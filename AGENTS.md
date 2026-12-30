# Verra — Çalışma Kuralları ve Güncel Durum

## Proje Özeti
- Proje adı: Verra
- Amaç: Liquid Glass tasarımlı, koskocaman VERRA butonuna tıklandıkça yukarıdan aşağı `verra` kelimeleri düşüren sade web sitesi.
- Ana dosyalar: `index.html` (tek dosyalık arayüz), `baslat.py` (`/verra` uzantısını sunan yerel Python 3 HTTP sunucusu)
- Yerel erişim: `http://localhost:8080/verra` (`/` adresi `/verra` uzantısına yönlendirilir)
- Güncel durum: Premium Liquid Glass sürümü (mikro-ızgara zemin, 3 derinlik katmanlı `verra` yağmuru, `Tıklama`/`Ekranda` metrikleri ve `Temizle` butonu) uygulandı; HTML etiket dengesi, JS `node --check` ve canlı `/verra` 200 OK testi geçti (gerçek tarayıcıda test edilmedi).

## Kalıcı Çalışma Kuralları
- Her kod değişikliğinden önce ilgili dosyanın güncel hâlini diskten oku.
- Açıklamaları kısa, net ve Türkçe yaz; arayüz metinlerini Türkçe tut.
- Ağır paket kurulumu (Node, Playwright, Chromium vb.) veya ikili motor indirme komutlarını kullanıcıdan onay almadan çalıştırma.
- Arayüzde tablet yatay ve telefon dikey uyumu, yüksek kontrast, rahat dokunma alanı ve safe-area boşluklarını koru.
- `hareket-kurallari.md` havuzundaki ekstra animasyonları kullanıcıya sormadan ekleme; yalnızca onaylanan Liquid Glass stilini ve istenen düşen `verra` kelimelerini kullan, `prefers-reduced-motion: reduce` desteğini koru.
- Sade kodlama (Ponytail): harici bağımlılık, gereksiz soyutlama veya istenmeyen özellik ekleme.
- API anahtarı, `.env`, `.agent/`, `.opencode/` ve kişisel veri içeren dosyaları asla Git kaydına veya koda ekleme.
- Değişiklik bittiğinde sözdizimi ve kapatılmamış etiket kontrolü yap; gerçek tarayıcıda test edilemediyse 1 satırla belirt.
- Anlamlı her değişiklikten sonra Güncel durum satırını 1-2 satırla güncelle.
