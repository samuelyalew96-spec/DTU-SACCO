
from django.contrib import admin
from .models import SavingAccount, SavingTransaction

@admin.register(SavingAccount)
class SavingAccountAdmin(admin.ModelAdmin):
    list_display = ('member', 'regular_balance', 'share_balance', 'voluntary_balance', 'total_balance')
    search_fields = ('member__full_name', 'member__employee_id')

@admin.register(SavingTransaction)
class SavingTransactionAdmin(admin.ModelAdmin):
    list_display = ('reference_no', 'account', 'transaction_type', 'amount', 'transaction_date', 'processed_by')
    list_filter = ('transaction_type', 'transaction_date')
    search_fields = ('reference_no', 'account__member__full_name')
