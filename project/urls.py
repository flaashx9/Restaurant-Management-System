
from django.contrib import admin
from django.urls import path, include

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
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
