from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import Category, Product, ProductImage
from .models import Review

admin.site.register(Review)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "parent", "slug")
    search_fields = ("name",)
    list_filter = ("parent",)
    prepopulated_fields = {"slug": ("name",)}


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "platform",
        "category",
        "price",
        "stock",
        "is_active",
        "is_featured",
    )

    list_filter = (
        "platform",
        "category",
        "age_rating",
        "is_active",
        "is_featured",
    )

    search_fields = (
        "name",
        "publisher",
        "description",
    )

    list_editable = (
        "price",
        "stock",
        "is_active",
        "is_featured",
    )

    prepopulated_fields = {"slug": ("name",)}

    inlines = [ProductImageInline]
