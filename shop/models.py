from django.db import models

# Create your models here.
from django.utils.text import slugify
from django.core.validators import (
    MinValueValidator,
    FileExtensionValidator,
)
from decimal import Decimal
from django.conf import settings

class Category(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True)
    description = models.TextField(blank=True)

    parent = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="children",
    )

    class Meta:
        verbose_name = "Категорія"
        verbose_name_plural = "Категорії"
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_children(self):
        return self.children.all()

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name, allow_unicode=True) or "category"
            slug = base_slug
            counter = 1

            while Category.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)


class Product(models.Model):

    class Platform(models.TextChoices):
        PS4 = "PS4", "PlayStation 4"
        PS5 = "PS5", "PlayStation 5"

    class AgeRating(models.TextChoices):
        PEGI_3 = "3", "PEGI 3"
        PEGI_7 = "7", "PEGI 7"
        PEGI_12 = "12", "PEGI 12"
        PEGI_16 = "16", "PEGI 16"
        PEGI_18 = "18", "PEGI 18"

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products",
    )

    name = models.CharField(max_length=200)
    slug = models.SlugField(
    max_length=170,
    unique=True,
    allow_unicode=True
)
    platform = models.CharField(
        max_length=3,
        choices=Platform.choices,
    )

    publisher = models.CharField(max_length=150, blank=True)

    release_date = models.DateField(
        null=True,
        blank=True,
    )

    age_rating = models.CharField(
        max_length=2,
        choices=AgeRating.choices,
        blank=True,
    )

    edition = models.CharField(
        max_length=100,
        default="Standard Edition",
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )

    stock = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Гра"
        verbose_name_plural = "Ігри"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.platform})"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name, allow_unicode=True) or "game"
            slug = base_slug
            counter = 1

            while Product.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images",
    )

    image = models.ImageField(
        upload_to="games/%Y/%m/%d/",
        validators=[
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "webp"]
            )
        ],
    )

    alt_text = models.CharField(max_length=200, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Фото гри"
        verbose_name_plural = "Фотографії ігор"
        ordering = ["sort_order"]

    def __str__(self):
        return f"Фото: {self.product.name}"




class Review(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MinValueValidator(1),
        ]
    )

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Відгук"
        verbose_name_plural = "Відгуки"
        ordering = ["-created_at"]
        unique_together = ("product", "user")

    def __str__(self):
        return f"{self.user} — {self.product.name}"
