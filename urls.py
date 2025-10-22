# ======================================================================================
# urls.py — Definición de rutas principales del proyecto
# ======================================================================================

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from interfaz.views import (
    login_view,
    UsuarioViewSet,
    CustomLoginView,
    mi_perfil,
    ChangePasswordView,                 # Cambio con JWT
    ChangePasswordWithCredentialsView,  # cambio directo sin JWT
    LoginRecordListView,                
    UserStatisticListView,         
    LogoutView,      
)

from rest_framework_simplejwt.views import (
    TokenRefreshView,
)

router = DefaultRouter()
router.register(r'usuarios', UsuarioViewSet, basename='usuarios')

urlpatterns = [
    path('admin/', admin.site.urls),

    # Autenticación
    path('api/login/', login_view),
    path('api/token/', CustomLoginView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/mi-perfil/', mi_perfil, name='mi_perfil'),
     path('api/logout/', LogoutView.as_view(), name='logout'),  

    # Cambio de contraseña (con JWT)
    path('api/auth/password/change/', ChangePasswordView.as_view(), name='password_change'),

    # Cambio de contraseña DIRECTO con credenciales (SIN JWT) — para el modal del login
    path('api/auth/password/change-direct/', ChangePasswordWithCredentialsView.as_view(), name='password_change_direct'),

    # CRUD usuarios
    path('api/', include(router.urls)),

    # Cámaras
    path('', include('camaras.urls')),

    path('api/logins/', LoginRecordListView.as_view(), name='login_records'),
    path('api/estadisticas/', UserStatisticListView.as_view(), name='user_statistics'),
]
