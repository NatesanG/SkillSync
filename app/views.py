from django.shortcuts import render,redirect
from .models import JobSeeker,Recruiter,JobPosting

def home(request):
    return render(request,'index.html')
def job(request):
    jobs=JobPosting.objects.all().order_by('-Id')
    return render(request,'jobs.html',{'jobs':jobs})
def post(request):
    return render(request,'post.html')
def course(request):
    return render(request,'course.html')
def login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('pass')
        try:
            user = JobSeeker.objects.get(Email=email, Password=password)
            request.session['user_email'] = user.Email
            return redirect('job')

        except JobSeeker.DoesNotExist:
            return redirect('job_acc')
    return render(request,'login.html')

def rec(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('pass')
        try:
            user = Recruiter.objects.get(Organization_Email=email, Password=password)
            request.session['user_email'] = user.Organization_Email
            return redirect('post')

        except Recruiter.DoesNotExist:
            return redirect('rec_acc')
    return render(request,'recruit.html')
def job_acc(request):
    return render(request,'account.html')
def rec_acc(request):
    return render(request,'rec_account.html')

def job_acc(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("pass")
        confirm_password = request.POST.get("cpass")

        JobSeeker.objects.create(
            Name=name,
            Email=email,
            Password=password,
            Confirm_Password=confirm_password
        )
        return redirect('login')
    return render(request,'account.html')

def rec_acc(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("pass")
        confirm_password = request.POST.get("cpass")

        Recruiter.objects.create(
            Organization_Name=name,
            Organization_Email=email,
            Password=password,
            Confirm_Password=confirm_password
        )
        return redirect('recruit')
    return render(request,'rec_account.html')

def job_post(request):
    if request.method == "POST":
        name = request.POST.get("name")
        role = request.POST.get("role")
        desc = request.POST.get("desc")
        location = request.POST.get("location")
        jobtype = request.POST.get("jobtype")
        exp = request.POST.get("exp")
        quali = request.POST.get("quali")
        skill = request.POST.get("skill")
        vacancy = request.POST.get("vacancy")
        deadline = request.POST.get("deadline")
        salary = request.POST.get("salary")
        email = request.POST.get("email")

        JobPosting.objects.create(
            Organization_Name=name,
            Role=role,
            Job_Desc=desc,
            Location=location,
            Job_type=jobtype,
            Experience=exp,
            Qualification=quali,
            Skills=skill,
            Vacancy=vacancy,
            Deadline=deadline,
            Salary=salary,
            Contact=email
        )
        return redirect('job')

    return render(request,'post.html')
