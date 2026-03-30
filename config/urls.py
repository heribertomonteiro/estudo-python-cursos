from django.contrib import admin
from django.urls import include, path
from cursos.urls import router
from user.views import LoginView, RefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/auth/register/", include("user.urls")),
    path("api/auth/login/", LoginView.as_view(), name="token_obtain_pair"),
    path("api/auth/refresh/", RefreshView.as_view(), name="token_refresh"),
    path('api/v1/', include('cursos.urls')),
    path('api/v2/', include(router.urls)),
]

