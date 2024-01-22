from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name='syllabus-index'),
    path("add/", views.add, name='syllabus-add'),
    path("my-files/", views.my_files, name='syllabus-my-files'),
    path("view/<int:syllabus_id>/", views.view, name='syllabus-view'),
    path("view/by-course", views.view_by_course, name='syllabus-view-by-course'),
    path("view/by-year", views.view_by_year, name='syllabus-view-by-year'),
    path("edit/<int:syllabus_id>/", views.edit, name='syllabus-edit'),
    path("download/<int:syllabus_id>/", views.download_file, name="syllabus-download"),
    path("delete/<int:syllabus_id>/", views.delete, name='syllabus-delete'),
]