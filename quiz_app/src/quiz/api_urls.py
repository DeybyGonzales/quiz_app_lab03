from django.urls import path
from . import api_views

urlpatterns = [
    path('exams/', api_views.exams_list_create, name='api_exams'),
    path('exams/<int:exam_id>/', api_views.exam_detail, name='api_exam_detail'),
    path('exams/<int:exam_id>/questions/', api_views.questions_create, name='api_questions_create'),
]
