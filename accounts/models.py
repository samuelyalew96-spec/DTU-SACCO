
import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('MANAGER', 'Manager'),
        ('ACCOUNTANT', 'Accountant'),
        ('CASHIER', 'Cashier'),
        ('LOAN_COMMITTEE', 'Loan Committee'),
        ('MEMBER', 'Member'),
    )
    user_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='MEMBER')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

class Member(models.Model):
    MARITAL_STATUS_CHOICES = (
        ('SINGLE', 'Single'),
        ('MARRIED', 'Married'),
        ('DIVORCED', 'Divorced'),
        ('WIDOWED', 'Widowed'),
    )
    STATUS_CHOICES = (
        ('PENDING', 'Pending Approval'),
        ('ACTIVE', 'Active'),
        ('SUSPENDED', 'Suspended'),
        ('EXITED', 'Exited'),
    )

    member_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='member_profile')
    employee_id = models.CharField(max_length=50, unique=True)
    full_name = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=20)
    department = models.CharField(max_length=100)
    gross_salary = models.DecimalField(max_digits=12, decimal_places=2)
    marital_status = models.CharField(max_length=15, choices=MARITAL_STATUS_CHOICES)
    membership_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDING')

    def __str__(self):
        return f"{self.full_name} ({self.employee_id})"
