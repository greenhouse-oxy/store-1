"""为账户accounts应用定义URL模式"""
from django.urls import path, include

from . import views

app_name = 'accounts'
urlpatterns = [
    #包含Django默认的身份验证URL模式
    path('', include('django.contrib.auth.urls')), 
    #用于注册新用户的网页
    path('register/', views.register, name='register'),
]