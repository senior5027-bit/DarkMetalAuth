from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth.forms import AuthenticationForm
from .forms import ProfileForm
from .decorators import shomare_required
from .models import Profile



def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/account/profile/')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})


@login_required(login_url='/account/login/')
def profile_view(request):
    
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'profile.html', {
        'form': form
    })



@login_required(login_url='/account/login/')
@shomare_required
def test_protected(request):
    return HttpResponse("✅ دسترسی داری چون شماره ثبت شده")



from django.contrib import messages

def logout_view(request):
    logout(request)
    messages.success(request, 'با موفقیت از حساب کاربری خارج شدید.')
    return redirect('/account/login/')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('/account/profile/')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})
