from django.shortcuts import render


def home(request):
    return render(request,'home/home.html')

def school_home(request):
    return render(request,'school/school_home.html')