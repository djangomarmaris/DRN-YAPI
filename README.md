# 🏗️ YapıTek İnşaat - Web Sitesi

**Django + HTML/CSS/JS** ile geliştirilmiş profesyonel inşaat firması web sitesi.

## ✨ Özellikler

- **Ana Sayfa**: Hero section, istatistikler, hizmetler, projeler, müşteri yorumları, CTA
- **Hakkımızda**: Firma bilgileri, misyon/vizyon, ekip kadrosu
- **Hizmetler**: Hizmet listesi ve detay sayfaları
- **Projeler**: Filtrelenebilir proje portfolyosu ve detay sayfaları
- **İletişim**: AJAX form gönderimi, harita, iletişim bilgileri
- **Admin Panel**: Django admin ile tüm içerik yönetimi
- **Responsive**: Mobil uyumlu tasarım
- **WhatsApp**: Canlı destek butonu
- **Animasyonlar**: AOS scroll animasyonları, sayaç animasyonları, slider

## 🚀 Kurulum

### 1. Gereksinimleri yükleyin
```bash
pip install -r requirements.txt
```

### 2. Veritabanını oluşturun
```bash
python manage.py migrate
```

### 3. Örnek verileri ekleyin
```bash
python manage.py seed_data
```

### 4. Admin kullanıcı oluşturun
```bash
python manage.py createsuperuser
```

### 5. Sunucuyu başlatın
```bash
python manage.py runserver
```

## 📁 Proje Yapısı

```
construction_site/
├── construction_site/    # Django proje ayarları
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/                 # Ana uygulama
│   ├── models.py         # Veri modelleri
│   ├── views.py          # Görünümler
│   ├── urls.py           # URL yapılandırması
│   ├── admin.py          # Admin panel yapılandırması
│   └── management/       # Yönetim komutları
├── templates/            # HTML şablonları
│   ├── base.html         # Ana şablon
│   ├── home.html         # Ana sayfa
│   ├── about.html        # Hakkımızda
│   ├── services.html     # Hizmetler
│   ├── service_detail.html
│   ├── projects.html     # Projeler
│   ├── project_detail.html
│   └── contact.html      # İletişim
├── static/
│   ├── css/style.css     # Ana stil dosyası
│   └── js/main.js        # JavaScript
├── manage.py
└── requirements.txt
```

## 🔑 Admin Panel

- URL: `http://localhost:8000/admin/`
- Varsayılan kullanıcı: `admin` / `admin123`

Admin panelinden yönetebileceğiniz içerikler:
- **Firma Bilgileri**: İletişim, sosyal medya, istatistikler
- **Hizmetler**: Hizmet ekleme/düzenleme
- **Projeler**: Proje portfolyosu ve görseller
- **Ekip**: Ekip üyeleri
- **Müşteri Yorumları**: Referanslar
- **İletişim Mesajları**: Gelen mesajlar

## 🎨 Tasarım

- **Estetik**: Industrial luxury - koyu tema, altın vurgular
- **Font**: Bebas Neue (başlıklar) + DM Sans (metin)
- **Renk Paleti**: Siyah (#0A0A0A) + Altın (#D4A853)
- **Animasyonlar**: AOS, CSS transitions, counter animation
- **Responsive**: Mobile-first yaklaşım

## 🔧 Production İçin

1. `settings.py`'da `DEBUG = False` yapın
2. `SECRET_KEY`'i güvenli bir değerle değiştirin
3. `ALLOWED_HOSTS`'u ayarlayın
4. `collectstatic` çalıştırın
5. Gunicorn/Nginx kullanın
6. PostgreSQL veritabanına geçin
