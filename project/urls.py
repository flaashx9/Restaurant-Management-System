
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views


from django.urls import re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
   openapi.Info(
      title="Snippets API",
      default_version='v1',
      description="Test description",
      terms_of_service="https://www.google.com/policies/terms/",
      contact=openapi.Contact(email="contact@snippets.local"),
      license=openapi.License(name="BSD License"),
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

from core.views import (home_view, 
                        menu_view, 
                        cart_view,
                        order_view,
                        order_status_view,
                        payment_view,
                        payment_confirm_view
                        )
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import routers
from apis.views import MenuItemModelViewset


router = routers.DefaultRouter()

router.register(r"menuitems", MenuItemModelViewset,
basename = "menuitem")




urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')),
    
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('menu/tables/<table_id>', menu_view, name='menu_view'),
    path('cart/', cart_view, name='cart'),
    path('order/', order_view, name='order'),
    path('order/status/<order_id>', order_status_view, name='order-status-api'),
    path("payments/", payment_view, name='payment'),
    path("payments/confirm", payment_confirm_view, name='payment-confirm'),

    path("accounts/", include("accounts.urls")),

    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='accounts/password_reset_form.html',
            email_template_name='accounts/password_reset_email.html',
            html_email_template_name='accounts/password_reset_email.html',
            subject_template_name='accounts/password_reset_subject.txt',
        ),
        name='password_reset'
    ),

    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='accounts/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='accounts/password_reset_confirm.html'
        ),
        name='password_reset_confirm'
    ),

    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='accounts/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),


    #rest framework urls

    path('apis/', include(router.urls)),

    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),




]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
