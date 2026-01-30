from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import student , Todo

# Create your views here.
def form(request):
    if request.method == "POST":
        name=request.POST.get('name')
        age=request.POST.get('age')
        dob=request.POST.get('dob')

        student.objects.create(name=name,age=age,dob=dob)
    return render(request,"form.html")

def stud_list(request):
    students=student.objects.all()
    return render(request,'stud_list.html',{"students": students})

def edit(request,pk):
    students=student.objects.get(id=pk)

    if request.method == "POST":
        students.name=request.POST.get('name')
        students.age=request.POST.get('age')
        students.dob=request.POST.get('dob')

        students.save()
        return redirect('stud_list')

    return render(request,'form.html',{"students": students})

def delete_stud(request,pk):
    students=student.objects.get(id=pk)
    students.delete()
    return redirect('stud_list')

def todo(request):
    if request.method=='POST':
        course=request.POST.get('course')
        description=request.POST.get('description')
        date=request.POST.get('date')

        Todo.objects.create(course=course,description=description,date=date)
        return redirect('todo')
    
    todoo=Todo.objects.all() 

    return render(request,"todo.html",{"todoo":todoo})



def completed(request,pk):
    todoo=Todo.objects.get(id=pk)
    todoo.delete()
    return redirect('todo')






