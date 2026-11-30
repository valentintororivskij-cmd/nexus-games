
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from shop.models import Product
from .cart import Cart


def cart_detail(request):
    cart = Cart(request)
    items = []

    for product_id, item in cart.cart.items():
        product = get_object_or_404(Product, id=product_id)

        items.append({
            "product": product,
            "quantity": item["quantity"],
            "total_price": product.price * item["quantity"],
        })

    total_price = sum(item["total_price"] for item in items)

    return render(request, "cart/cart_detail.html", {
        "items": items,
        "total_price": total_price,
    })


@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    cart.add(product)

    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse({
            "success": True,
            "cart_count": sum(
                item["quantity"] for item in cart.cart.values()
            )
        })

    return redirect("cart_detail")


@require_POST
def cart_remove(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    cart.remove(product)

    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse({
            "success": True,
            "cart_count": sum(
                item["quantity"] for item in cart.cart.values()
            )
        })

    return redirect("cart_detail")
