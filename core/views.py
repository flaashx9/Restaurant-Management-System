from django.shortcuts import render
from core.models import MenuItem, Order, OrderItem
import json
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST

def home_view(request):
    return render(request, 'core/home.html')


def menu_view(request, table_id):
    menu_items = MenuItem.objects.all()

    request.session["table_id"] = table_id


    return render(request, 'core/hotel-menu.html', {
        'menu_items':menu_items,
        'table_id':table_id
    })


def cart_view(request):

    table_id = request.session["table_id"] 
    
    return render(request, 'core/cart.html', {
        "table_id" : table_id
    })



def order_view(request):
    if request.method == "POST":
        cart = json.loads(request.POST.get('cart'))

        table_id = request.POST.get('table_id')
        

        order = Order.objects.create(
            table_id=table_id, 
            total=0
            )

        # {"id":"1","name":"Mo Mo","price":"160.00","quantity":2}
        order_total = 0
        for item in cart:
            
            item_id = item.get("id")
            menu_item = MenuItem.objects.get(id=item_id)
            item_total = item.get("quantity") * menu_item.price
            order_item = OrderItem.objects.create(
                menuitem = menu_item,
                quantity = item.get("quantity"),
                total = item_total,
                order = order
            )
            order_total += order_item.total

        order.total = order_total
        order.save()

        order_ids = request.session.get('order_ids', [])
        order_ids.append(order.id)

        request.session['order_ids'] = order_ids
        
        return JsonResponse({
            'order_id':order.id
        })

        
    else:
        table_id = request.session["table_id"]
        order_ids = request.session.get('order_ids', [])

        orders = Order.objects.filter(
            id__in=order_ids,
            table_id=table_id
        ).prefetch_related('orderitem_set__menuitem')

        return render(request, 'core/order-list.html', {
            "table_id": table_id,
            "orders": orders
        })


def order_status_view(request, order_id):
    order = Order.objects.get(id = order_id)

    return JsonResponse({
        'order_id': order.id,
        'status': order.status,
        'status_display': order.get_status_display()
    })