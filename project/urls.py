
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views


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

urlpatterns = [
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

    path('i18n/', include('django.conf.urls.i18n')),

]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
