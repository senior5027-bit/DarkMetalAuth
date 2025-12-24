from django.shortcuts import redirect
from .models import Profile

def shomare_required(view_func):
    def wrapper(request, *args, **kwargs):
        profile, _ = Profile.objects.get_or_create(user=request.user)

        if not profile.shomare:
            return redirect('/account/profile/')

        return view_func(request, *args, **kwargs)
    return wrapper
