from django.db import models

class Employee(models.Model):
    POSITION_CHOICES = [
        ('manager', 'Manager'),
        ('cashier', 'Cashier'),
        ('chef', 'Chef'),
        ('waiter', 'Waiter'),
        ('cleaner', 'Cleaner'),
    ]
    employee_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    position = models.CharField(max_length=20, choices=POSITION_CHOICES)
    joining_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee_id} - {self.name}"

    class Meta:
        ordering = ['-joining_date']
