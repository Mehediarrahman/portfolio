from django.shortcuts import render,redirect,HttpResponse
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages
from Portfolio.models import *
from Portfolio.forms import *
from django.contrib.auth.decorators import login_required

def registerPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        
        user_exist = UserModel.objects.filter(username=username).exists()
        email_exist = UserModel.objects.filter(email=email).exists()
        
        if user_exist or email_exist:
            messages.warning(request,"User Already Exists")
            return redirect('register')
        else:
            if password == confirm_password:
                UserModel.objects.create_user(
                    username = username,
                    email = email,
                    password = password,
                )
                messages.warning(request,"Successfully Register")
                return redirect('login')
    return render(request,'auth/register.html')

def loginPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        
        user = authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            messages.warning(request,"Successfully Loged in")
            return redirect('dashboard')
    return render(request,'auth/login.html')


def logoutPage(request):
    logout(request)
    return redirect('login')
@login_required
def userDetailsPage(request):
    if request.method == "POST":
        form_data = UserDetailsForm(request.POST, request.FILES)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)
            saveData.user = request.user
            saveData.save()
            return redirect('dashboard')
    
    else:
        form_data = UserDetailsForm()
    context = {
        'form_data':form_data,
        'title':'Add User Details',
        'button':'Add Details',
    }
    
    return render(request,'form/form.html',context)
@login_required
def editProfile(request,id):
    get_user = UserDetailsModel.objects.get(id=id)
    if request.method == "POST":
        form_data = UserDetailsForm(request.POST, request.FILES,instance = get_user)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)
            saveData.user = request.user
            saveData.save()
            return redirect('dashboard')
    
    else:
        form_data = UserDetailsForm(instance = get_user)
    context = {
        'form_data':form_data,
        'title':'Edit User Details',
        'button':'Edit Details',
    }
    
    return render(request,'form/form.html',context)
@login_required
def addProjectPage(request):
    if request.method == "POST":
        project_name = request.POST.get('project_name')
        descriptions = request.POST.get('descriptions')
        completed_date = request.POST.get('completed_date')
        
        
        saveData = ProjectsModel(
            user = request.user,
            project_name=project_name,
            descriptions=descriptions,
            completed_date=completed_date,
        )
        saveData.save()
        return redirect('dashboard')
    return render(request,'project/addProject.html')
     
@login_required
def projectListPage(request):
    project_data = ProjectsModel.objects.filter(user = request.user)
    context = {
        'project_data':project_data,
    }
    return render(request,'project/projectList.html',context)

@login_required
def editProjectPage(request,id):
    get_id = ProjectsModel.objects.get(id=id)
    if request.method == "POST":
        project_name = request.POST.get('project_name')
        descriptions = request.POST.get('descriptions')
        completed_date = request.POST.get('completed_date')
        
        
        saveData = ProjectsModel(
            id=id,
            user = request.user,
            project_name=project_name,
            descriptions=descriptions,
            completed_date=completed_date,
        )
        saveData.save()
        return redirect('projectList')
    context = {
        'get_id': get_id,
    }
    return render(request,'project/editProject.html',context)
    
@login_required
def deleteProjectPage(request,id):
    ProjectsModel.objects.get(id=id).delete()
    return redirect('projectList')

@login_required
def workExperiencePage(request):
    if request.method == "POST":
        form_data = WorkexperienceForm(request.POST)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)
            saveData.user = request.user
            saveData.save()
            return redirect('dashboard')
    
    else:
        form_data = WorkexperienceForm()
    context = {
        'form_data':form_data,
        'title':'Add Work Experience',
        'button':'Add Experience',
    }
    
    return render(request,'form/form.html',context)


def EditworkExperiencePage(request):
    if request.method == "POST":
        form_data = WorkexperienceForm(request.POST,request.FILES)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)
            saveData.user = request.user
            saveData.save()
            return redirect('dashboard')
    
    else:
        form_data = WorkexperienceForm()
    context = {
        'form_data':form_data,
        'title':'Add Work Experience',
        'button':'Add Experience',
    }
    
    return render(request,'form/form.html',context)

@login_required
def educationalPage(request):
    if request.method == "POST":
        form_data = EducationalForm(request.POST,request.FILES)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)
            saveData.user = request.user
            saveData.save()
            return redirect('dashboard')
    
    else:
        form_data = EducationalForm()
    context = {
        'form_data':form_data,
        'title':'Add Educational Qualifications',
        'button':'Add Qualifications',
    }
    
    return render(request,'form/form.html',context)
@login_required
def editEducationalPage(request,id):
    get_id = EducationalModel.objects.filter(user = request.user.id)
    if request.method == "POST":
        form_data = EducationalForm(request.POST, instance=get_id)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)
            saveData.user = request.user
            saveData.save()
            return redirect('dashboard')
    
    else:
        form_data = EducationalForm()
    context = {
        'form_data':form_data,
        'title':'Edit Educational Qualifications',
        'button':'Edit Qualifications',
        
    }
    
    return render(request,'form/form.html',context)
@login_required
def deleteEducationalPage(request,id):
    EducationalModel.objects.get(id=id).delete()
    return redirect('educationList')
@login_required
def educationListPage(request):
    education_data = EducationalModel.objects.filter(user = request.user)
    context = {
        'education_data' : education_data,
    }
    return render(request,'education/educationList.html',context)

@login_required
def dashboardPage(request):
    get_user = UserModel.objects.all().last()
    get_userInfo = UserDetailsModel.objects.filter(user = request.user).last()
    get_projectInfo = ProjectsModel.objects.filter(user = request.user)
    get_workInfo = WorkexperienceModel.objects.filter(user = request.user)
    get_educationInfo = EducationalModel.objects.filter(user = request.user)
    
    context = {
        'get_user':get_user,
        'get_userInfo':get_userInfo,
        'get_projectInfo':get_projectInfo,
        'get_workInfo':get_workInfo,
        'get_educationInfo':get_educationInfo,
    }
    return render(request,'dashboard/dashboard.html',context)