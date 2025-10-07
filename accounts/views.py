from django.urls import reverse_lazy
from django.views.generic.edit import FormView
from django.contrib import messages
from .forms import CombinedUserCreationForm


class UserRegisterView(FormView):
    template_name = 'register.html'       # Your registration template
    form_class = CombinedUserCreationForm
    success_url = reverse_lazy('register')   # Redirect after successful registration

    def form_valid(self, form):
        # Save the form (creates User + UserAccountModel + UserAddressModel)
        form.save()
        messages.success(self.request, "Your account has been created successfully!")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Please correct the errors below.")
        return super().form_invalid(form)

