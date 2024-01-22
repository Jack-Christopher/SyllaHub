import os
from django.shortcuts import render, redirect
from django.http import HttpResponse, Http404
from .models import Syllabus, Course
from django.conf import settings


def index(request):
    syllabuses = Syllabus.objects.all()
    array = [str(i) for i in range(1, len(syllabuses)+1)]
    items = ', '.join(array)
    return render(request, "syllabus/index.html", {"syllabuses": syllabuses, "items": items})


def add(request):
    if request.method == "POST":
        course = Course.objects.get(pk=request.POST["course"])
        teacher = request.POST["teacher"]
        academic_period = request.POST["academic_period"]
        file = request.FILES["file"]
        file_type = file.content_type
        file_size = file.size
        author = request.user.id

        syllabus = Syllabus(course=course, teacher=teacher, academic_period=academic_period, file=file, file_type=file_type, file_size=file_size, author_id=author)
        syllabus.save()
        
        # redirect to same page with a 201 Created HTTP response
        return render(request, "syllabus/add.html", {"success": "Silabo agregado exitosamente."})

    else:
        courses = Course.objects.all()
        return render(request, "syllabus/add.html", {"courses": courses})
    

def edit(request, syllabus_id):
    syllabus = Syllabus.objects.get(pk=syllabus_id)
    courses = Course.objects.all()

    if request.method == "POST":
        syllabus.course = Course.objects.get(pk=request.POST["course"])
        syllabus.teacher = request.POST["teacher"]
        syllabus.academic_period = request.POST["academic_period"]
        if "file" in request.FILES:
            file = request.FILES["file"]
            syllabus.file = file
            syllabus.file_type = file.content_type
            syllabus.file_size = file.size
        syllabus.save()

        return render(request, "syllabus/edit.html", {"success": "Silabo editado exitosamente.", "syllabus": syllabus, "courses": courses})

    else:
        return render(request, "syllabus/edit.html", {"syllabus": syllabus, "courses": courses})


def delete(request, syllabus_id):
    syllabus = Syllabus.objects.get(pk=syllabus_id)
    syllabus.delete()

    return redirect('syllabus-my-files', permanent=True)
    

def my_files(request):
    syllabuses = Syllabus.objects.filter(author=request.user)

    return render(request, "syllabus/my-files.html", {"syllabuses": syllabuses})


def download_file(request, syllabus_id):
    file_name = Syllabus.objects.get(pk=syllabus_id).file
    file_path = os.path.join(settings.MEDIA_ROOT, file_name.name)
    if os.path.exists(file_path):
        with open(file_path, 'rb') as fh:
            response = HttpResponse(fh.read(), content_type="application/force-download")
            response['Content-Disposition'] = 'inline; filename=' + os.path.basename(file_path)
            return response
    raise Http404


def view(request, syllabus_id):
    syllabus = Syllabus.objects.get(pk=syllabus_id)
    return render(request, "syllabus/view.html", {"syllabus": syllabus})


def view_by_course(request):
    courses = Course.objects.all()
    return render(request, "syllabus/view-by.html", {"courses": courses})    
    
def view_by_year(request):
    syllabuses = Syllabus.objects.all()

    temp = {}
    for syllabus in syllabuses:
        if syllabus.academic_period not in temp:
            temp[syllabus.academic_period] = [syllabus]
        else:
            temp[syllabus.academic_period].append(syllabus)

    syllabuses = dict(sorted(temp.items(), key=lambda x: x[0]))

    return render(request, "syllabus/view-by.html", {"syllabuses": syllabuses})