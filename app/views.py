from django.shortcuts import render
from django.http import HttpResponse
from app.forms import *

def djangoforms(request):
    ECFO = contactForm()
    d = {'ECFO': ECFO}

    if request.method == 'POST':
        CFDO = contactForm(request.POST)

        if CFDO.is_valid():
            validated_data = CFDO.cleaned_data
            return HttpResponse(str(validated_data))
        else:
            return HttpResponse('invalid data')

    return render(request, 'djangoforms.html', d)