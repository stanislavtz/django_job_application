from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .forms import ApplicationForm
from .models import Applicant
from django.contrib import messages

from django.core.mail import send_mail
from django.conf import settings

OCCUPATIONS = [
    ('employed', 'Employed'),
    ('unemployed', 'Unemployed'),
    ('self employed', 'Self Employed'),
    ('student', 'Student'),
]


def send_email(name, email, status):
    message = ""
    if status == "create":
        message = f"{name}, you have submitted for a job!\nSoon you will receive our replay!"
    elif status == "update":
        message = f"{name}, your information was updated!"
    elif status == "delete":
        message = f"{name}, you was removed from the list"

    send_mail(
        subject="Job Applying",
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )


def home(request):
    applicants = Applicant.objects.all().order_by('-id')
    return render(request, 'home.html', {'applicants': applicants, 'occupations': OCCUPATIONS})


def about(request):
    return render(request, 'about.html')


def index(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            email = form.cleaned_data['email']
            date = form.cleaned_data['date']
            occupation = form.cleaned_data['occupation']

            Applicant.objects.create(first_name=first_name, last_name=last_name, email=email,
                                     date=date, occupation=occupation)

            send_email(first_name, email, status="create")

            messages.success(request, f'{first_name} has successfully submitted for a job!')
        return redirect('index')
    return render(request, 'index.html')


@require_POST
def edit_applicant(request, pk):
    applicant = get_object_or_404(Applicant, pk=pk)
    form = ApplicationForm(request.POST)
    if not form.is_valid():
        return JsonResponse({'ok': False, 'message': 'Please fill in all fields correctly.'}, status=400)

    for field, value in form.cleaned_data.items():
        setattr(applicant, field, value)
    applicant.save()
    send_email(applicant.first_name, applicant.email, status="update")
    return JsonResponse({'ok': True, 'message': 'Applicant updated successfully.'})


@require_POST
def delete_applicant(request, pk):
    applicant = get_object_or_404(Applicant, pk=pk)
    applicant.delete()
    send_email(applicant.first_name, applicant.email, status="delete")
    return JsonResponse({'ok': True, 'message': 'Applicant deleted successfully.'})
