from django.contrib import admin
from .models import (
    Service, Project, ProjectImage, TeamMember,
    Testimonial, ContactMessage, CompanyInfo
)


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 3


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'location', 'is_featured', 'is_active']
    list_filter = ['category', 'is_featured', 'is_active']
    list_editable = ['is_featured', 'is_active']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProjectImageInline]


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'company', 'rating', 'is_active', 'created_at']
    list_filter = ['rating', 'is_active']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject', 'email', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    list_editable = ['is_read']
    readonly_fields = ['name', 'email', 'phone', 'subject', 'message', 'service', 'created_at']


@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Genel', {'fields': ('name', 'slogan', 'logo', 'about', 'mission', 'vision')}),
        ('İletişim', {'fields': ('phone', 'email', 'address', 'working_hours', 'google_maps_embed')}),
        ('Sosyal Medya', {'fields': ('facebook', 'instagram', 'twitter', 'linkedin', 'youtube')}),
        ('İstatistikler', {'fields': ('years_experience', 'projects_completed', 'happy_clients', 'team_size')}),
    )
