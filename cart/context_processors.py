from .cart import Cart


def cart_context(request):
    cart = Cart(request)

    cart_count = sum(
        item["quantity"]
        for item in cart.cart.values()
    )

    return {
        "cart": cart,
        "cart_count": cart_count,
    }