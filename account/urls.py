from django.urls import path
from .views import signup_view,profile_view,test_protected,logout_view,login_view

urlpatterns = [
    path('signup/', signup_view, name='signup'),
    path('profile/',profile_view,name='profile'),
    path('test/', test_protected, name='test_protected'),
    path('logout/', logout_view, name='logout'),
    path('login/', login_view, name='login'),]