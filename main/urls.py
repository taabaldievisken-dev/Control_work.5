
from django.contrib import admin
from django.urls import path, include
from users import views
from . import swagger

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/register/', views.RegistrationAPIView.as_view()),
    path('api/v1/users/', include('users.urls')),
]
urlpatterns += swagger.urlpatterns