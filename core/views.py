from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Job, CandidateProfile, Application
from django.core.paginator import Paginator

from .models import Job

# Create your views here.
def home(request):
    return render(request,'home.html')

def jobs(request):
    query = request.GET.get('q', '')
    job_type = request.GET.get('job_type', '')
    category = request.GET.get('category', '')

    job_list = Job.objects.all().order_by('-posted_date')

    if query:
        job_list = job_list.filter(
            title__icontains=query
        ) | job_list.filter(
            company__icontains=query
        ) | job_list.filter(
            skills__icontains=query
        )

    if job_type:
        job_list = job_list.filter(job_type=job_type)

    if category:
        job_list = job_list.filter(category__icontains=category)

    paginator = Paginator(job_list, 6)

    page_number = request.GET.get('page')
    jobs_page = paginator.get_page(page_number)

    return render(request, 'jobs.html', {
        'jobs': jobs_page,
        'query': query,
        'job_type': job_type,
        'category': category
    })
def job_detail(request, job_id):
    job = Job.objects.get(id=job_id)
    return render(request, 'job_detail.html', {'job': job})

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'Username already exists.'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect('home')

    return render(request, 'register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid username or password.'
        })

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

@login_required
def profile(request):
    profile, created = CandidateProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        profile.full_name = request.POST['full_name']
        profile.phone = request.POST['phone']
        profile.education = request.POST['education']
        profile.skills = request.POST['skills']

        if request.FILES.get('resume'):
            profile.resume = request.FILES['resume']
            profile.save()
        return redirect('profile')
    return render(request, 'profile.html', {'profile': profile})

@login_required
def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)
    application, created = Application.objects.get_or_create(
        user=request.user,
        job=job
    )
    return redirect('applications')

@login_required
def applications(request):
    application_list = Application.objects.filter(user=request.user).select_related('job')
    return render(request, 'applications.html', {'applications': application_list})