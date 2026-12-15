from django.contrib import admin
from .models import Applicant


class ApplicantAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email')
    search_fields = ('first_name', 'last_name', 'email', 'date', 'occupation')
    list_filter = ('first_name', 'last_name', 'email', 'date', 'occupation')
    ordering = ('id', 'first_name', 'last_name', 'date')
    readonly_fields = ('date', 'occupation')

admin.site.register(Applicant, ApplicantAdmin)
