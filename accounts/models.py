from django.db import models
from django.contrib.auth.models import User
from .constants import GENDER_CHOICES, ACCOUNT_TYPE_CHOICES


class UserAccountModel(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='bank_account')

    account_number = models.CharField(max_length=20, unique=True, editable=False)
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPE_CHOICES, default='SAVINGS')
    branch_code = models.CharField(max_length=10)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    national_id_number = models.CharField(max_length=30, unique=True)
    passport_number = models.CharField(max_length=20, blank=True, null=True)
    occupation = models.CharField(max_length=100, blank=True, null=True)
    annual_income = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)

    phone_number = models.CharField(max_length=20)
    nominee_name = models.CharField(max_length=150, blank=True, null=True)
    nominee_relation = models.CharField(max_length=100, blank=True, null=True)

    balance = models.DecimalField(max_digits=15, decimal_places=2, default=0.00)
    date_opened = models.DateField(auto_now_add=True)

    # KYC Documents
    photo = models.ImageField(upload_to='account_photos/', blank=True, null=True)
    signature = models.ImageField(upload_to='signatures/', blank=True, null=True)
    id_document = models.FileField(upload_to='documents/id/', blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.account_number and self.user_id:
            # Map account type to prefix
            prefix_map = {
                'SAVINGS': '012',
                'CURRENT': '013',
                'FIXED': '014',
                'JOINT': '015'
            }
            prefix = prefix_map.get(self.account_type.upper(), '016')
            # Account number = prefix + (100000 + user.id)
            self.account_number = f"{prefix}-{100000 + self.user.id}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.account_number}"

    class Meta:
        verbose_name = "User Bank Account"
        verbose_name_plural = "User Bank Accounts"
        ordering = ['-date_opened']


class UserAddressModel(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='address')
    permanent_address = models.CharField(max_length=255)
    current_city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.user.username} - Address"

    class Meta:
        verbose_name = "User Address"
        verbose_name_plural = "User Addresses"
