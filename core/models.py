from django.db import models
from django.utils.text import slugify


class Service(models.Model):
    """Firma hizmetleri"""
    title = models.CharField(max_length=200, verbose_name="Hizmet Adı")
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(verbose_name="Açıklama")
    icon = models.CharField(max_length=50, verbose_name="İkon Sınıfı", help_text="Font Awesome ikon sınıfı")
    image = models.ImageField(upload_to='services/', blank=True, null=True, verbose_name="Görsel")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")
    order = models.IntegerField(default=0, verbose_name="Sıralama")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']
        verbose_name = "Hizmet"
        verbose_name_plural = "Hizmetler"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Project(models.Model):
    """Tamamlanan projeler / portfolyo"""
    CATEGORY_CHOICES = [
        ('konut', 'Konut'),
        ('ticari', 'Ticari'),
        ('tadilat', 'Tadilat'),
        ('restorasyon', 'Restorasyon'),
        ('altyapi', 'Altyapı'),
    ]

    title = models.CharField(max_length=200, verbose_name="Proje Adı")
    slug = models.SlugField(unique=True, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name="Kategori")
    description = models.TextField(verbose_name="Açıklama")
    client = models.CharField(max_length=200, blank=True, verbose_name="Müşteri")
    location = models.CharField(max_length=200, verbose_name="Konum")
    area = models.CharField(max_length=100, blank=True, verbose_name="Alan (m²)")
    duration = models.CharField(max_length=100, blank=True, verbose_name="Süre")
    completion_date = models.DateField(blank=True, null=True, verbose_name="Tamamlanma Tarihi")
    image = models.ImageField(upload_to='projects/', blank=True, null=True, verbose_name="Ana Görsel")
    is_featured = models.BooleanField(default=False, verbose_name="Öne Çıkan")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-completion_date', '-created_at']
        verbose_name = "Proje"
        verbose_name_plural = "Projeler"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    """Proje görselleri"""
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='projects/gallery/', verbose_name="Görsel")
    caption = models.CharField(max_length=200, blank=True, verbose_name="Açıklama")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = "Proje Görseli"
        verbose_name_plural = "Proje Görselleri"


class TeamMember(models.Model):
    """Ekip üyeleri"""
    name = models.CharField(max_length=200, verbose_name="Ad Soyad")
    title = models.CharField(max_length=200, verbose_name="Unvan")
    bio = models.TextField(blank=True, verbose_name="Biyografi")
    photo = models.ImageField(upload_to='team/', blank=True, null=True, verbose_name="Fotoğraf")
    email = models.EmailField(blank=True, verbose_name="E-posta")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Telefon")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = "Ekip Üyesi"
        verbose_name_plural = "Ekip Üyeleri"

    def __str__(self):
        return self.name


class Testimonial(models.Model):
    """Müşteri yorumları"""
    name = models.CharField(max_length=200, verbose_name="Ad Soyad")
    company = models.CharField(max_length=200, blank=True, verbose_name="Şirket")
    content = models.TextField(verbose_name="Yorum")
    rating = models.IntegerField(default=5, verbose_name="Puan")
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="İlgili Proje")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Müşteri Yorumu"
        verbose_name_plural = "Müşteri Yorumları"

    def __str__(self):
        return f"{self.name} - {self.rating}★"


class ContactMessage(models.Model):
    """İletişim formu mesajları"""
    name = models.CharField(max_length=200, verbose_name="Ad Soyad")
    email = models.EmailField(verbose_name="E-posta")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Telefon")
    subject = models.CharField(max_length=300, verbose_name="Konu")
    message = models.TextField(verbose_name="Mesaj")
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="İlgili Hizmet")
    is_read = models.BooleanField(default=False, verbose_name="Okundu")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "İletişim Mesajı"
        verbose_name_plural = "İletişim Mesajları"

    def __str__(self):
        return f"{self.name} - {self.subject}"


class CompanyInfo(models.Model):
    """Firma bilgileri (singleton)"""
    name = models.CharField(max_length=200, default="YapıTek İnşaat", verbose_name="Firma Adı")
    slogan = models.CharField(max_length=300, blank=True, verbose_name="Slogan")
    about = models.TextField(blank=True, verbose_name="Hakkımızda")
    mission = models.TextField(blank=True, verbose_name="Misyon")
    vision = models.TextField(blank=True, verbose_name="Vizyon")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Telefon")
    email = models.EmailField(blank=True, verbose_name="E-posta")
    address = models.TextField(blank=True, verbose_name="Adres")
    working_hours = models.CharField(max_length=200, blank=True, verbose_name="Çalışma Saatleri")
    google_maps_embed = models.TextField(blank=True, verbose_name="Google Maps Embed Kodu")
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    logo = models.ImageField(upload_to='company/', blank=True, null=True, verbose_name="Logo")
    years_experience = models.IntegerField(default=15, verbose_name="Deneyim Yılı")
    projects_completed = models.IntegerField(default=250, verbose_name="Tamamlanan Proje")
    happy_clients = models.IntegerField(default=180, verbose_name="Mutlu Müşteri")
    team_size = models.IntegerField(default=45, verbose_name="Ekip Büyüklüğü")

    class Meta:
        verbose_name = "Firma Bilgisi"
        verbose_name_plural = "Firma Bilgileri"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        # Singleton pattern
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj
