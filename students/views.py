from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student

# Create your views here.

def student_list(request):
    students=Student.objects.all()
    return render(request, 'students/student_list.html', {'students':students})


def student_add(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form=StudentForm()
    return render(request, 'students/student_form.html', {'form': form})
    
def student_view(request, pk):
    student=get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student':student})

def student_edit(request, pk):
    student=get_object_or_404(Student, pk=pk)
    form=StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'form':form})

def student_delete(request, pk):
    student=get_object_or_404(Student, pk=pk)
    if request.method=='POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student':student})
    
