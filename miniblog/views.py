from django.shortcuts import render ,HttpResponseRedirect
# from django.contrib.auth.forms import UserCreationForm
from .forms import SignUpform,LoginForm,Postform
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from .models import PostContent
from django.contrib.auth.models import Group

# Create your views here.

# Home function
def homeFunction(request):
    posts = PostContent.objects.all()
    return render(request,'miniblog/home.html',{'posts':posts})

# About Function 
def aboutFunction(request):
    return render(request,'miniblog/about.html')

# Contact Function
def contactFunction(request):
    return render(request,'miniblog/contact.html')

# Dashboard Function 
def dashboardFunction(request): 
    if request.user.is_authenticated:
        posts = PostContent.objects.all()
        user = request.user
        full_name = user.get_full_name()
        gps = user.groups.all()
        return render(request,'miniblog/dashboard.html',{'posts':posts,'fullname':full_name,'groups':gps})
    else:
        return HttpResponseRedirect('/login/')
    
# Login Function
def loginFunction(request): 
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = LoginForm(request=request, data=request.POST)
            if form.is_valid():
                uname = form.cleaned_data['username']
                upas = form.cleaned_data['password']
                user = authenticate(username=uname,password=upas)
                if user is not None:
                    login(request,user)
                    messages.success(request,'Sucessfully Login ...')
                    return HttpResponseRedirect('/dashboard/')
        else:
            form = LoginForm()
        return render(request,'miniblog/login.html',{'form':form})
    else:
        return HttpResponseRedirect('/dashboard/')
       


# SignUp Function 
def signupFunction(request):  
    if request.method == 'POST':
        form = SignUpform(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request,'Congratulations ! You have become an Author')
            group = Group.objects.get(name='Author')
            user.groups.add(group)
    else:
        form = SignUpform()
    return render(request,'miniblog/signup.html',{'form':form})

# Logout Function
def logoutFunction(request):
    logout(request)
    return HttpResponseRedirect('/')


# Adding posts
def add_post(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = Postform(request.POST)
            if form.is_valid():
                title = form.cleaned_data['title']
                des = form.cleaned_data['des']
                post = PostContent(title=title,des=des)
                post.save()
                form = Postform()
        else:
            form = Postform()
        return render(request,'miniblog/addpost.html',{'form':form})
    else:
        return HttpResponseRedirect('/login/')

# Updating posts
def update_post(request,id):
    if request.user.is_authenticated:
        if request.method == 'POST':
            pi = PostContent.objects.get(pk=id)
            form = Postform(request.POST,instance=pi)
            if form.is_valid():
                form.save()
        else:
            pi =  PostContent.objects.get(pk=id)
            form = Postform(instance=pi)
        return render(request,'miniblog/updatepost.html',{'form':form})
    else:
        return HttpResponseRedirect('/login/')

# Delete posts
def delete_post(request,id):
    if request.user.is_authenticated:
        if request.method == 'POST':
            pi = PostContent.objects.get(pk=id)
            pi.delete()
            return HttpResponseRedirect('/dashboard/')
    else:
        return HttpResponseRedirect('/login/')

