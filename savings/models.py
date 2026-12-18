import uuid
from decimal import Decimal
from django.db import models
from accounts.models import Member, User

class SavingAccount(models.Model):
    account_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    member = models.OneToOneField(Member, on_delete=models.CASCADE, related_name='saving_account')
    regular_balance = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal('0.00'))
    share_balance = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal('0.00'))
    voluntary_balance = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal('0.00'))
    last_interest_date = models.DateField(null=True, blank=True)

    @property
    def total_compulsory_balance(self):
        return self.regular_balance + self.share_balance

    @property
    def total_balance(self):
        return self.regular_balance + self.share_balance + self.voluntary_balance

    def __str__(self):
        return f"{self.member.full_name} - Total: {self.total_balance} ETB"

class SavingTransaction(models.Model):
    TRANSACTION_TYPES = (
        ('PAYROLL_COMPULSORY', 'Payroll Compulsory (70/30 Split)'),
        ('VOLUNTARY_DEPOSIT', 'Voluntary Deposit'),
        ('VOLUNTARY_WITHDRAWAL', 'Voluntary Withdrawal'),
        ('INTEREST_CREDIT', 'Periodic Interest Credit'),
    )

    transaction_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    account = models.ForeignKey(SavingAccount, on_delete=models.CASCADE, related_name='transactions')
    transaction_type = models.CharField(max_length=25, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    regular_part = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    share_part = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    transaction_date = models.DateTimeField(auto_now_add=True)
    processed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    reference_no = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.account.member.full_name} - {self.get_transaction_type_display()} ({self.amount} ETB)"

