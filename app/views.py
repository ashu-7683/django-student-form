from django.shortcuts import render

# Create your views here.
from app.forms import *
from django.http import HttpResponse    
def ins_student(request):
    ESMFO=StudentForm()
    d={'ESMFO':ESMFO}
    if request.method=='POST':
        ESMFD=StudentForm(request.POST)
        if ESMFD.is_valid():
            ESMFD.save()
            return HttpResponse('Data Inserted Successfully')
        else:
            return HttpResponse('invalid Data')
    return render(request,'ins_student.html',d)

