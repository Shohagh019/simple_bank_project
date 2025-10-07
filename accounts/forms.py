from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserAccountModel, UserAddressModel
from .constants import GENDER_CHOICES, ACCOUNT_TYPE_CHOICES


class CombinedUserCreationForm(UserCreationForm):
    account_type = forms.ChoiceField(choices=ACCOUNT_TYPE_CHOICES)
    branch_code = forms.CharField(max_length=10)
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    gender = forms.ChoiceField(choices=GENDER_CHOICES)
    national_id_number = forms.CharField(max_length=30)
    passport_number = forms.CharField(max_length=20, required=False)
    occupation = forms.CharField(max_length=100, required=False)
    annual_income = forms.DecimalField(max_digits=12, decimal_places=2, required=False)
    phone_number = forms.CharField(max_length=20)
    nominee_name = forms.CharField(max_length=150, required=False)
    nominee_relation = forms.CharField(max_length=100, required=False)
    balance = forms.DecimalField(max_digits=15, decimal_places=2, initial=0.00)
    photo = forms.ImageField(required=False)
    signature = forms.ImageField(required=False)
    id_document = forms.FileField(required=False)
    permanent_address = forms.CharField(max_length=255)
    current_city = forms.CharField(max_length=100)
    country = forms.CharField(max_length=100)
    postal_code = forms.CharField(max_length=20)

    class Meta:
        model = User
        fields = [
            'username', 'first_name', 'last_name', 'email', 'password1', 'password2',
            'account_type', 'branch_code', 'date_of_birth', 'gender',
            'national_id_number', 'passport_number', 'occupation', 'annual_income',
            'phone_number', 'nominee_name', 'nominee_relation', 'balance',
            'photo', 'signature', 'id_document',
            'permanent_address', 'current_city', 'country', 'postal_code'
        ]

    def save(self, commit=True):
        user = super().save(commit=commit)
        cleaned = self.cleaned_data

        # Create linked UserAccountModel (account_number auto-generated)
        UserAccountModel.objects.create(
            user=user,
            account_type=cleaned.get('account_type'),
            branch_code=cleaned.get('branch_code'),
            date_of_birth=cleaned.get('date_of_birth'),
            gender=cleaned.get('gender'),
            national_id_number=cleaned.get('national_id_number'),
            passport_number=cleaned.get('passport_number'),
            occupation=cleaned.get('occupation'),
            annual_income=cleaned.get('annual_income'),
            phone_number=cleaned.get('phone_number'),
            nominee_name=cleaned.get('nominee_name'),
            nominee_relation=cleaned.get('nominee_relation'),
            balance=cleaned.get('balance'),
            photo=cleaned.get('photo'),
            signature=cleaned.get('signature'),
            id_document=cleaned.get('id_document'),
        )

        # Create linked UserAddressModel
        UserAddressModel.objects.create(
            user=user,
            permanent_address=cleaned.get('permanent_address'),
            current_city=cleaned.get('current_city'),
            country=cleaned.get('country'),
            postal_code=cleaned.get('postal_code'),
        )

        return user
