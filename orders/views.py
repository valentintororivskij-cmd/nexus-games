from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db import transaction

from cart.cart import Cart
from shop.models import Product
from .models import Order, OrderItem, ShippingAddress
from .forms import ShippingAddressForm

from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings


@login_required
def checkout_view(request):
    cart = Cart(request)

    if not cart.cart:
        return redirect("cart_detail")

    if request.method == "POST":
        form = ShippingAddressForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    order = Order.objects.create(
                        user=request.user,
                        total_price=0
                    )

                    total_price = 0

                    for product_id, item in cart.cart.items():
                        product = Product.objects.select_for_update().get(
                            id=product_id
                        )
                        quantity = item["quantity"]

                        if product.stock < quantity:
                            raise ValueError(
                                f"Недостатньо товару {product.name} на складі"
                            )

                        OrderItem.objects.create(
                            order=order,
                            product=product,
                            product_name=product.name,
                            price=product.price,
                            quantity=quantity
                        )

                        product.stock -= quantity
                        product.save(update_fields=["stock"])

                        total_price += product.price * quantity

                    order.total_price = total_price
                    order.save(update_fields=["total_price"])

                    address = form.save(commit=False)
                    address.order = order
                    address.save()

            except ValueError as error:
                form.add_error(None, str(error))

            else:
                cart.clear()

                subject = f"Підтвердження замовлення №{order.id}"

                html_content = render_to_string(
                    "orders/emails/order_confirmation.html",
                    {"order": order}
                )

                email = EmailMultiAlternatives(
                    subject=subject,
                    body=f"Ваше замовлення №{order.id} оформлено.",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[request.user.email],
                )

                email.attach_alternative(html_content, "text/html")
                email.send()

                return redirect("profile")

    else:
        form = ShippingAddressForm()

    return render(request, "orders/checkout.html", {"form": form})
