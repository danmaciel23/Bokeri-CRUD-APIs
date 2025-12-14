from django.urls import path, include
from login.views import *
from django.conf.urls.static import static  

urlpatterns = [
    path('', login_view.as_view(), name='login'),
    path('livros/', include('livro.urls')),
    path('logout/', logout_view, name='logout'),
    path('register/', register_view, name='register'),
    path('autenticacao-api/', LoginAPI.as_view()),    
]