from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from django.conf import settings
import json

from .models import (
    Service, Project, TeamMember,
    Testimonial, ContactMessage, CompanyInfo
)


def get_company():
    """Helper: firma bilgilerini getir"""
    return CompanyInfo.load()


def home(request):
    """Ana sayfa"""
    context = {
        'company': get_company(),
        'services': Service.objects.filter(is_active=True)[:6],
        'featured_projects': Project.objects.filter(is_active=True, is_featured=True)[:6],
        'testimonials': Testimonial.objects.filter(is_active=True)[:6],
        'team_members': TeamMember.objects.filter(is_active=True)[:4],
    }
    return render(request, 'home.html', context)


def about(request):
    """Hakkımızda sayfası"""
    context = {
        'company': get_company(),
        'team_members': TeamMember.objects.filter(is_active=True),
    }
    return render(request, 'about.html', context)


def services(request):
    """Hizmetler sayfası"""
    context = {
        'company': get_company(),
        'services': Service.objects.filter(is_active=True),
    }
    return render(request, 'services.html', context)


def service_detail(request, slug):
    """Hizmet detay sayfası"""
    service = get_object_or_404(Service, slug=slug, is_active=True)
    context = {
        'company': get_company(),
        'service': service,
        'related_projects': Project.objects.filter(is_active=True)[:3],
    }
    return render(request, 'service_detail.html', context)


def projects(request):
    """Projeler sayfası"""
    category = request.GET.get('category', '')
    project_list = Project.objects.filter(is_active=True)
    if category:
        project_list = project_list.filter(category=category)

    categories = Project.CATEGORY_CHOICES
    context = {
        'company': get_company(),
        'projects': project_list,
        'categories': categories,
        'current_category': category,
    }
    return render(request, 'projects.html', context)


def project_detail(request, slug):
    """Proje detay sayfası"""
    project = get_object_or_404(Project, slug=slug, is_active=True)
    context = {
        'company': get_company(),
        'project': project,
        'gallery': project.images.all(),
        'related_projects': Project.objects.filter(
            is_active=True, category=project.category
        ).exclude(pk=project.pk)[:3],
    }
    return render(request, 'project_detail.html', context)


def contact(request):
    """İletişim sayfası"""
    context = {
        'company': get_company(),
        'services': Service.objects.filter(is_active=True),
    }
    return render(request, 'contact.html', context)


@csrf_exempt
@require_POST
def contact_submit(request):
    """İletişim formu gönderimi (AJAX)"""
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        phone = data.get('phone', '').strip()
        subject = data.get('subject', '').strip()
        message = data.get('message', '').strip()
        service_id = data.get('service')

        if not all([name, email, subject, message]):
            return JsonResponse({
                'success': False,
                'error': 'Lütfen tüm zorunlu alanları doldurun.'
            }, status=400)

        contact_msg = ContactMessage(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message,
        )
        if service_id:
            try:
                contact_msg.service = Service.objects.get(pk=service_id)
            except Service.DoesNotExist:
                pass

        contact_msg.save()

        try:
            from django.core.mail import send_mail
            send_mail(
                subject=f'DRN YAPI - Yeni Mesaj: {subject}',
                message=f'Ad Soyad: {name} - Email: {email} - Telefon: {phone} - Konu: {subject} - Mesaj: {message}',
                from_email='webservice@centralwebagency.com',
                recipient_list=['murat@drnyapi.net'],
                fail_silently=True,
            )
        except Exception:
            pass

        return JsonResponse({
            'success': True,
            'message': 'Mesajınız başarıyla gönderildi. En kısa sürede size dönüş yapacağız.'
        })

    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Geçersiz veri formatı.'
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': 'Bir hata oluştu, lütfen tekrar deneyin.'
        }, status=500)
