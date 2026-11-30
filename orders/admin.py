
from django.contrib import admin
from .models import Order, OrderItem, ShippingAddress, OrderStatusHistory


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


class ShippingAddressInline(admin.StackedInline):
    model = ShippingAddress
    extra = 0
    max_num = 1


class OrderStatusHistoryInline(admin.TabularInline):
    model = OrderStatusHistory
    extra = 0
    readonly_fields = ("created_at",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "status",
        "total_price",
        "created_at",
    )

    list_filter = ("status", "created_at")
    search_fields = ("id", "user__username")
    readonly_fields = ("created_at",)

    inlines = [
        OrderItemInline,
        ShippingAddressInline,
        OrderStatusHistoryInline,
    ]
