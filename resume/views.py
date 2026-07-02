from django.shortcuts import render, redirect, get_object_or_404
from .models import Resume
from django.http import HttpResponse
from django.template.loader import get_template
import xhtml2pdf.pisa as pisa
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def home(request):
    if request.user.is_authenticated:
        resumes = Resume.objects.filter(user=request.user)
    else:
        resumes = []
    return render(request, 'home.html', {'resumes': resumes})

def create_resume(request):
    if request.method == 'POST':
        profile_picture = request.FILES.get('profile_picture')
        linkedin = request.POST.get('linkedin')
        github = request.POST.get('github')

        resume = Resume.objects.create(
            user=request.user,
            name=request.POST['name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            education=request.POST['education'],
            experience=request.POST['experience'],
            skills=request.POST['skills'],
            profile_picture=profile_picture,
            linkedin=linkedin,
            github=github
        )
        return redirect('resume_preview', resume_id=resume.id)
    return render(request, 'create_resume.html')

def resume_pdf(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    template = get_template('resume_template1.html')
    html = template.render({'resume': resume})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'filename="resume_{resume.id}.pdf"'
    pisa.CreatePDF(html, dest=response)
    return response

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})
def resume_preview(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    return render(request, 'resume_preview.html', {'resume': resume})
