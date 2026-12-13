from django.contrib import admin
from .models import Category, Transaction
# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "transaction_type", "user")
    list_filter = ("transaction_type", "user")
    search_fields = ("name",)

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("date", "transaction_type", "category", "amount", "description", "user")
    list_filter = ("transaction_type", "category", "date", "user")
    search_fields = ("description", "category__name")
    date_hierarchy = "date"