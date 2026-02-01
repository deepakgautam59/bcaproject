from django.contrib import admin
from .models import Faculty, AcademicYear, Student

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = ('year', 'faculty', 'status', 'created_at')
    list_filter = ('faculty', 'status')
    search_fields = ('year',)
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'academic_year', 
                    'semester', 'status', 'created_at')
    list_filter = ('academic_year', 'semester', 'status')
    search_fields = ('first_name', 'last_name', 'email')
