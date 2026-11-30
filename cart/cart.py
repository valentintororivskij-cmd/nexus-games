
from .models import Cart as DatabaseCart, CartItem


class Cart:
    def __init__(self, request):
        self.session = request.session
        self.user = request.user
        self.is_authenticated = self.user.is_authenticated

        if self.is_authenticated:
            self.db_cart, created = DatabaseCart.objects.get_or_create(
                user=self.user
            )
            self.cart = {}

            for item in self.db_cart.items.select_related("product"):
                self.cart[str(item.product.id)] = {
                    "quantity": item.quantity
                }
        else:
            self.cart = self.session.get("cart", {})

            if "cart" not in self.session:
                self.session["cart"] = self.cart

    def add(self, product, quantity=1):
        product_id = str(product.id)

        if self.is_authenticated:
            item, created = CartItem.objects.get_or_create(
                cart=self.db_cart,
                product=product,
                defaults={"quantity": 0}
            )
            item.quantity += quantity
            item.save()
        else:
            if product_id not in self.cart:
                self.cart[product_id] = {"quantity": 0}

            self.cart[product_id]["quantity"] += quantity
            self.save()

    def remove(self, product):
        product_id = str(product.id)

        if self.is_authenticated:
            CartItem.objects.filter(
                cart=self.db_cart,
                product=product
            ).delete()
        else:
            self.cart.pop(product_id, None)
            self.save()

    def save(self):
        self.session.modified = True

    def clear(self):
        if self.is_authenticated:
            self.db_cart.items.all().delete()
        else:
            self.session["cart"] = {}
            self.cart = self.session["cart"]
            self.save()


def merge_session_cart(request, user):
    session_cart = request.session.get("cart", {})

    if not session_cart:
        return

    db_cart, created = DatabaseCart.objects.get_or_create(user=user)

    for product_id, item in session_cart.items():
        try:
            cart_item, created = CartItem.objects.get_or_create(
                cart=db_cart,
                product_id=int(product_id),
                defaults={"quantity": item["quantity"]}
            )

            if not created:
                cart_item.quantity += item["quantity"]
                cart_item.save()

        except Exception:
            continue

    request.session.pop("cart", None)
