from django.core.management.base import BaseCommand
from core.models import Service, Project, TeamMember, Testimonial, CompanyInfo


class Command(BaseCommand):
    help = 'Örnek veriler ekler'

    def handle(self, *args, **options):
        # Company Info
        company = CompanyInfo.load()
        company.name = "YapıTek İnşaat"
        company.slogan = "Hayalinizdeki Yapıları İnşa Ediyoruz"
        company.about = "YapıTek İnşaat olarak 2009 yılından bu yana inşaat sektöründe faaliyet göstermekteyiz. Konut, ticari yapı, tadilat, restorasyon ve altyapı projelerinde edindiğimiz deneyim ile müşterilerimize en kaliteli hizmeti sunuyoruz."
        company.mission = "Müşterilerimizin hayallerini en yüksek kalite standartlarında, zamanında ve bütçe dahilinde gerçeğe dönüştürmek."
        company.vision = "Türkiye'nin en güvenilir ve yenilikçi inşaat firması olmak."
        company.phone = "+90 (212) 123 45 67"
        company.email = "info@yapitek.com"
        company.address = "Levent Mah. İnşaat Sk. No:42, Beşiktaş / İstanbul"
        company.working_hours = "Pzt-Cmt: 08:00 - 18:00"
        company.years_experience = 15
        company.projects_completed = 250
        company.happy_clients = 180
        company.team_size = 45
        company.save()
        self.stdout.write(self.style.SUCCESS('✓ Firma bilgileri oluşturuldu'))

        # Services
        services_data = [
            {"title": "Konut İnşaatı", "icon": "fas fa-building", "description": "Modern konut projeleri, villa yapımı, apartman ve site inşaatı. Mimari projeden teslimata kadar anahtar teslim çözümler sunuyoruz. Her bütçeye uygun, estetik ve dayanıklı yapılar inşa ediyoruz.", "order": 1},
            {"title": "Ticari Yapılar", "icon": "fas fa-city", "description": "Ofis binaları, iş merkezleri, mağazalar, restoranlar ve endüstriyel tesislerin inşaat ve teslimini gerçekleştiriyoruz. Fonksiyonel ve modern ticari mekanlar tasarlıyoruz.", "order": 2},
            {"title": "Tadilat & Dekorasyon", "icon": "fas fa-paint-roller", "description": "Ev, ofis ve mağaza tadilatı, iç ve dış cephe yenileme, boya badana, zemin kaplama, mutfak ve banyo renovasyonu. Mekanlarınızı yeniden tasarlıyoruz.", "order": 3},
            {"title": "Restorasyon", "icon": "fas fa-landmark", "description": "Tarihi yapıların restorasyonu, cephe yenileme ve koruma amaçlı onarım projeleri. Kültürel mirası koruyarak modern standartlara kavuşturuyoruz.", "order": 4},
            {"title": "Altyapı Projeleri", "icon": "fas fa-hard-hat", "description": "Yol yapımı, kanalizasyon, su şebekesi, elektrik altyapısı ve kentsel dönüşüm projelerinde anahtar teslim çözümler sunuyoruz.", "order": 5},
            {"title": "Proje & Danışmanlık", "icon": "fas fa-drafting-compass", "description": "Mimari proje çizimi, statik hesaplar, mühendislik danışmanlığı, yapı denetimi ve fizibilite çalışmaları. Projenizin her aşamasında yanınızdayız.", "order": 6},
        ]
        for s in services_data:
            Service.objects.get_or_create(title=s['title'], defaults=s)
        self.stdout.write(self.style.SUCCESS(f'✓ {len(services_data)} hizmet oluşturuldu'))

        # Projects
        projects_data = [
            {"title": "Ataşehir Residence", "category": "konut", "location": "İstanbul, Ataşehir", "description": "120 daireden oluşan modern konut projesi. Sosyal tesisleri, kapalı otoparkı ve peyzaj alanları ile yaşam kalitesini artıran bir proje.", "area": "15000", "duration": "18 ay", "is_featured": True},
            {"title": "Maslak Plaza", "category": "ticari", "location": "İstanbul, Maslak", "description": "25 katlı A+ ofis binası projesi. Akıllı bina teknolojileri, enerji verimliliği ve modern iç mekan tasarımı.", "area": "32000", "duration": "24 ay", "is_featured": True},
            {"title": "Villa Bosphorus", "category": "konut", "location": "İstanbul, Beykoz", "description": "Boğaz manzaralı lüks villa projesi. Özel havuz, peyzaj düzenlemesi ve iç mekan dekorasyonu dahil anahtar teslim.", "area": "800", "duration": "12 ay", "is_featured": True},
            {"title": "Kadıköy Butik Otel", "category": "tadilat", "location": "İstanbul, Kadıköy", "description": "Tarihi binanın butik otele dönüşüm projesi. İç mekan tasarımı, tesisat yenileme ve cephe restorasyonu.", "area": "2500", "duration": "8 ay", "is_featured": True},
            {"title": "Beyoğlu Han Restorasyonu", "category": "restorasyon", "location": "İstanbul, Beyoğlu", "description": "19. yüzyıl İstanbul hanının kapsamlı restorasyonu. Tarihi dokuyu koruyarak modern kullanıma uygun hale getirildi.", "area": "4000", "duration": "14 ay", "is_featured": True},
            {"title": "Tuzla Sanayi Tesisi", "category": "ticari", "location": "İstanbul, Tuzla", "description": "10.000 m² kapalı alana sahip modern üretim tesisi. Çelik konstrüksiyon, ofis alanları ve depolama bölümleri.", "area": "10000", "duration": "10 ay", "is_featured": True},
        ]
        for p in projects_data:
            Project.objects.get_or_create(title=p['title'], defaults=p)
        self.stdout.write(self.style.SUCCESS(f'✓ {len(projects_data)} proje oluşturuldu'))

        # Team
        team_data = [
            {"name": "Ali Yıldırım", "title": "Genel Müdür", "bio": "25 yıllık inşaat sektörü deneyimi.", "order": 1},
            {"name": "Zeynep Arslan", "title": "Proje Müdürü", "bio": "15 yıllık proje yönetimi tecrübesi.", "order": 2},
            {"name": "Murat Özkan", "title": "İnşaat Mühendisi", "bio": "Yapısal mühendislik ve saha yönetimi uzmanı.", "order": 3},
            {"name": "Ayşe Koç", "title": "Mimar", "bio": "Modern mimari tasarım ve iç mekan uzmanlığı.", "order": 4},
        ]
        for t in team_data:
            TeamMember.objects.get_or_create(name=t['name'], defaults=t)
        self.stdout.write(self.style.SUCCESS(f'✓ {len(team_data)} ekip üyesi oluşturuldu'))

        # Testimonials
        testimonials_data = [
            {"name": "Ahmet Yılmaz", "company": "Ev Sahibi", "content": "YapıTek ekibi, evimizin tadilatında gerçekten harika bir iş çıkardı. Zamanında, bütçe dahilinde ve beklentilerimizin üzerinde bir sonuç aldık. Kesinlikle tavsiye ediyoruz!", "rating": 5},
            {"name": "Elif Kaya", "company": "ABC Şirketi CEO", "content": "Ofisimizin komple renovasyonunu YapıTek'e emanet ettik. Profesyonel yaklaşımları ve kaliteli işçilikleri ile çok memnun kaldık.", "rating": 5},
            {"name": "Mehmet Demir", "company": "Yatırımcı", "content": "Yatırım amaçlı aldığımız arsanın inşaat sürecini YapıTek yönetti. Her aşamada bilgilendirilme ve şeffaflık konusunda örnek bir firma.", "rating": 4},
        ]
        for t in testimonials_data:
            Testimonial.objects.get_or_create(name=t['name'], defaults=t)
        self.stdout.write(self.style.SUCCESS(f'✓ {len(testimonials_data)} müşteri yorumu oluşturuldu'))

        self.stdout.write(self.style.SUCCESS('\n✅ Tüm örnek veriler başarıyla oluşturuldu!'))
