
from django.shortcuts import render, get_object_or_404
from django.core.cache import cache
from .models import Product
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .models import Review
from .forms import ReviewForm


def product_list(request):
    query = request.GET.get("q", "").strip()

    if query:
        products = list(
            Product.objects.filter(name__icontains=query)
            .select_related("category")
            .prefetch_related("images")
        )
    else:
        products = cache.get("product_list")

        if products is None:
            products = list(
                Product.objects.select_related("category")
                .prefetch_related("images")
            )
            cache.set("product_list", products, 300)

    return render(request, "shop/product_list.html", {
        "products": products,
        "query": query,
    })



def product_detail(request, product_id):
    product = get_object_or_404(
        Product.objects.select_related("category").prefetch_related(
            "images", "reviews__user"
        ),
        id=product_id
    )

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")

        form = ReviewForm(request.POST)

        if form.is_valid():
            Review.objects.update_or_create(
                product=product,
                user=request.user,
                defaults={
                    "rating": form.cleaned_data["rating"],
                    "comment": form.cleaned_data["comment"],
                }
            )
            return redirect("product_detail", product_id=product.id)
    else:
        form = ReviewForm()

    return render(request, "shop/product_detail.html", {
        "product": product,
        "reviews": product.reviews.all(),
        "form": form,
    })