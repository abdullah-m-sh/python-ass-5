from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'university_id', 'national_id', 'mobile', 'date_of_birth')
    search_fields = ('full_name', 'university_id', 'national_id', 'mobile')
