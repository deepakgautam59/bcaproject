
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', views.index, name='index'),
    path('faculty/', views.faculty, name='faculty'),
    path('academic/<int:faculty_id>/', views.academic, name='academics'),
    path('student_data/<int:id>/', views.student_data, name='student_data'),
    # path('delete_students/<int:student_id>/', views.delete_students, name='delete_students'),
    path('manage_faculty/', views.manage_faculty, name='manage_faculty'),
    path('add_faculty/', views.add_faculty, name='add_faculty'),
    path('delete_faculty/<int:faculty_id>/', views.delete_faculty, name='delete_faculty'),
    path('update_faculty/<int:faculty_id>/', views.update_faculty, name='update_faculty'),
    path('all_students/', views.student_list, name='all_students'),
    path('add_student/', views.add_student, name='add_student'),
    path('delete_student/<int:student_id>/', views.delete_student, name='delete_student'),
    path('academic_years/', views.academic_years, name='academic_years'),
    
    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
