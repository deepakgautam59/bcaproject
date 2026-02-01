# from django.http import HttpResponse

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .models import Faculty, Student, AcademicYear

# Create your views here.
def index(request):
    return render(request, 'dashboard.html')

def faculty(request):
    faculty = Faculty.objects.all()
    context={
        'facultys': faculty
    }
    return render(request, 'faculty.html', context)

def academic(request, faculty_id):
    academic_years = AcademicYear.objects.filter(faculty_id=faculty_id)
    context = {
        'academic_years': academic_years
    }
    return render(request, 'academic.html', context)
def student_data(request,id):
    students = Student.objects.filter(academic_year_id=id)
    semesters= Student.SEMESTER_CHOICES
    if request.method == "POST":
        selected_semester = request.POST.get('semester')
        student_ids = request.POST.getlist('student_ids')
        if selected_semester and student_ids:
            Student.objects.filter(id__in=student_ids,academic_year_id=id).update(semester=selected_semester)
            messages.success(request, 'Selected students updated successfully.')
            return redirect('student_data', id=id)
    query=request.GET.get('q')
    
    if query:
        students = students.filter(first_name__icontains=query) | students.filter(last_name__icontains=query) | students.filter(email__icontains=query) | students.filter(phone__icontains=query)
    context = {
        'students': students,
        'query': query,
        'academic_year_id': id,
        'semesters': semesters
    }
    return render(request, 'student_data.html', context)
# def delete_students(request, student_id):
#     student = get_object_or_404(Student, id=student_id)
#     academic_year_id = student.academic_year_id  

#     student.delete()
#     messages.success(request, 'Student deleted successfully')

#     return redirect('student_data', id=academic_year_id)

def manage_faculty(request):
    faculty = Faculty.objects.all()
    context={
        'facultys': faculty
    }
    return render(request, 'manage_faculty.html', context)  
def add_faculty(request):
    if request.method == "POST":
        faculty_name=request.POST.get('facultyName')
        if Faculty.objects.filter(name=faculty_name).exists():
            return render(request,'add_faculty.html',{'error':'Faculty already exists'})
        else:
            Faculty.objects.create(name=faculty_name)
            messages.success(request, 'Faculty added successfully')
            return redirect('manage_faculty')
    return render(request,'add_faculty.html')
            
def delete_faculty(request, faculty_id):
    faculty = Faculty.objects.filter(id=faculty_id)
    faculty.delete()
    messages.error(request, 'Faculty deleted successfully')
    return redirect('manage_faculty')

def update_faculty(request, faculty_id):
    faculty = get_object_or_404(Faculty, id=faculty_id)
    if request.method == "POST":
        faculty_name = request.POST.get('facultyName')
        if Faculty.objects.filter(name=faculty_name).exclude(id=faculty_id).exists():
            return render(request, 'update_faculty.html', {'faculty': faculty, 'error': 'Faculty name already exists'})
        else:
            faculty.name = faculty_name
            faculty.save()
            messages.success(request, 'Faculty updated successfully')
            return redirect('manage_faculty')
    return render(request, 'update_faculty.html', {'faculty': faculty})

def student_list(request):
    students = Student.objects.all()
    context = {
        'students': students
    }
    return render(request, 'allStudents.html', context)    

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student, AcademicYear

def add_student(request):
    semesters = Student.SEMESTER_CHOICES
    academic_years = AcademicYear.objects.all()

    if request.method == "POST":
        first_name = request.POST.get('fname')
        last_name = request.POST.get('lname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        academic_year_id = request.POST.get('academic_year')
        semester = request.POST.get('semester')
        image = request.FILES.get('image')
        status = True if request.POST.get('status') else False

        # validation
        if Student.objects.filter(email=email).exists():
            return render(request, 'add_student.html', {
                'error': 'Email already exists',
                'semesters': semesters,
                'academic_years': academic_years
            })

        if Student.objects.filter(phone=phone).exists():
            return render(request, 'add_student.html', {
                'errorp': 'Phone number already exists',
                'semesters': semesters,
                'academic_years': academic_years
            })

        academic_year = get_object_or_404(AcademicYear, id=academic_year_id)

        Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            academic_year=academic_year,
            semester=semester,
            image=image,
            status=status,
        )

        messages.success(request, 'Student added successfully')
        return redirect('all_students')

    return render(request, 'add_student.html', {
        'semesters': semesters,
        'academic_years': academic_years
    })
def delete_student(request, student_id):
    student = Student.objects.filter(id=student_id)
    student.delete()
    messages.error(request, 'Student deleted successfully')
    return redirect('all_students')

def academic_years(request):
    academic_years = AcademicYear.objects.all()
    context = {
        'academic_years': academic_years
    }
    return render(request, 'academic_years.html', context)

