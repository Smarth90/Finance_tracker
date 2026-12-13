from django.db import models
from django.conf import settings

class TransactionType(models.TextChoices):
    INCOME = "INCOME", "Income"
    EXPENSE = "EXPENSE", "Expense"

class Category(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name= 'categories')
    name = models.CharField(max_length = 100)
    transaction_type = models.CharField(max_length = 7, choices = TransactionType.choices, default = TransactionType.EXPENSE)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]
    
    def __str__(self):
        return f"{self.name}({self.get_transaction_type_display()})"


class Transaction(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE,
        related_name = "transactions"
    )
    category = models.ForeignKey(
        Category,
        on_delete= models.SET_NULL,
        null = True,
        blank = True,
        related_name= 'transactions'
    )
    transaction_type = models.CharField(max_length = 7, choices = TransactionType.choices, default = TransactionType.EXPENSE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length = 100, blank = True)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ["-date", "-created_at"]
    def __str__(self):
            return f"{self.date} | {self.transaction_type} | {self.amount}" 
    