from django.contrib import admin
from .models import Resume

class ResumeAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'email', 'phone', 'linkedin', 'github')
    search_fields = ('name', 'email', 'user__username')
    list_filter = ('user',)

admin.site.register(Resume, ResumeAdmin)
