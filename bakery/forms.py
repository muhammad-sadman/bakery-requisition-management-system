from django import forms
from django.contrib.auth.models import User
from django.forms import inlineformset_factory
from .models import Requisition, RequisitionItem
from django import forms
from .models import Requisition, RequisitionItem



# class RequisitionItemForm(forms.ModelForm):
#     class Meta:
#         model = RequisitionItem
#         fields = ['product', 'quantity']
#         widgets = {
#             'item': forms.Select(attrs={'class': 'form-control-custom'}),
#             'quantity': forms.NumberInput(attrs={'class': 'form-control-custom', 'placeholder': '50'}),
#         }

class RequisitionMainForm(forms.ModelForm):
    class Meta:
        model = Requisition

        fields = ['product', 'quantity', 'delivery_date', 'optional_note']
        
        widgets = {
            'product': forms.Select(attrs={
                'class': 'form-control-custom', 
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'form-control-custom', 
                'min': '1', 
                'placeholder': 'Enter Quantity'
            }),
            'delivery_date': forms.DateInput(attrs={
                'class': 'form-control-custom', 
                'type': 'date'
            }),
            'optional_note': forms.Textarea(attrs={
                'class': 'form-control-custom', 
                'rows': 3, 
                'placeholder': 'Any special instructions?'
            }),
        }

    def clean_quantity(self):
        """Ensures managers don't request 0 or negative units"""
        quantity = self.cleaned_data.get('quantity')
        if quantity is not None and quantity <= 0:
            raise forms.ValidationError("Quantity must be greater than zero.")
        return quantity


# --- Registration Forms ---

class ManagerRegistrationForm(forms.ModelForm):
    """Registration for Outlet Managers with secure verification."""
    outlet_location = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Gulshan Branch, Dhaka'}),
        label="Outlet Location"
    )
    verification_code = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter the code provided by your owner'}),
        label="6-Digit Owner Code"
    )
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    password_confirm = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        label="Confirm Password"
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']

    def clean_verification_code(self):
        code = self.cleaned_data.get('verification_code')
        # Secure Outlet Code Access Requirement For Each Outlet Manager 
        if code != "tal69#": 
            raise forms.ValidationError("Invalid verification code. Please contact the Owner.")
        return code

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password") != cleaned_data.get("password_confirm"):
            raise forms.ValidationError("Passwords do not match!")
        return cleaned_data

class AssistantRegistrationForm(forms.ModelForm):
    """Registration for Bakery Assistants."""
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': '••••••••'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': '••••••••'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Assistant ID'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password") != cleaned_data.get("confirm_password"):
            raise forms.ValidationError("Passwords do not match")
        return cleaned_data




















# from django import forms
# from .models import Requisition, RequisitionItem
# from django.contrib.auth.models import User, Group
# from django.contrib.auth.models import User
# from django.forms import inlineformset_factory
# from .models import Requisition, RequisitionItem

# # class RequisitionForm(forms.ModelForm):
# #     class Meta:
# #         model = Requisition
# #         fields = ['item', 'quantity', 'delivery_date']
# #         widgets = {
# #             # This forces the browser to show a calendar popup
# #             'delivery_date': forms.DateInput(attrs={'type': 'date'}),
# #         }

# class RequisitionForm(forms.ModelForm):
#     class Meta:
#         model = Requisition
#         fields = ['delivery_date', 'optional_note']
#         widgets = {
#             'delivery_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
#             'optional_note': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any special instructions?'}),
#         }

# # THIS IS THE MISSING PIECE
# RequisitionItemFormSet = inlineformset_factory(
#     Requisition, 
#     RequisitionItem, 
#     fields=['item', 'quantity'],
#     extra=1, # This ensures one blank row shows up initially
#     widgets={
#         'item': forms.Select(attrs={'class': 'form-select'}),
#         'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
#     }

# )

# def clean_quantity(self):
#         quantity = self.cleaned_data.get('quantity')
#         item = self.cleaned_data.get('item')
        
#         # Logic: If request > current stock
#         if quantity > item.current_stock:
#             raise forms.ValidationError(
#                 f"Only {item.current_stock} units of {item.name} available. Please reduce your order."
#             )
#         return quantity
    
# class AssistantRegistrationForm(forms.ModelForm):
#     password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': '••••••••'}))
#     confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': '••••••••'}))

#     class Meta:
#         model = User
#         fields = ['username', 'email', 'first_name', 'last_name']
#         widgets = {
#             'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Assistant ID'}),
#             'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
#             'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
#             'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
#         }

#     def clean(self):
#         cleaned_data = super().clean()
#         if cleaned_data.get("password") != cleaned_data.get("confirm_password"):
#             raise forms.ValidationError("Passwords do not match")
#         return cleaned_data
    


# # class RequisitionForm(forms.ModelForm):
# #     class Meta:
# #         model = Requisition
# #         fields = ['item', 'quantity', 'delivery_date']
# #         widgets = {
# #             'item': forms.Select(attrs={'class': 'form-select'}),
# #             'quantity': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter units'}),
# #             'delivery_date': forms.DateInput(attrs={
# #                 'class': 'form-control', 
# #                 'type': 'date' # This creates the calendar popup
# #             }),
# #         }

# # class RequisitionForm(forms.ModelForm):
# #     class Meta:
# #         model = Requisition
# #         # Only include fields that exist in the Requisition model
# #         fields = ['delivery_date', 'optional_note']
# #         widgets = {
# #             'delivery_date': forms.DateInput(attrs={
# #                 'class': 'form-control', 
# #                 'type': 'date'
# #             }),
# #             'optional_note': forms.Textarea(attrs={
# #                 'rows': 3, 
# #                 'class': 'form-control', 
# #                 'placeholder': 'Any special instructions?'
# #             }),
# #         }

# # class RequisitionItemForm(forms.ModelForm):
# #     class Meta:
# #         model = RequisitionItem
# #         # These fields belong to the individual items
# #         fields = ['item', 'quantity']
# #         widgets = {
# #             'item': forms.Select(attrs={'class': 'form-select'}),
# #             'quantity': forms.NumberInput(attrs={
# #                 'class': 'form-control', 
# #                 'placeholder': 'Enter units'
# #             }),
# #         }

# #     def clean_quantity(self):
# #         quantity = self.cleaned_data.get('quantity')
# #         item = self.cleaned_data.get('item')
        
# #         # Logic: If request > current stock
# #         if quantity > item.current_stock:
# #             raise forms.ValidationError(
# #                 f"Only {item.current_stock} units of {item.name} available. Please reduce your order."
# #             )
# #         return quantity
    
# class ManagerRegistrationForm(forms.ModelForm):
#     # Custom fields for Talukder Foods registration
#     outlet_location = forms.CharField(
#         widget=forms.TextInput(attrs={
#             'class': 'form-control', 
#             'placeholder': 'e.g. Gulshan Branch, Dhaka'
#         }),
#         label="Outlet Location"
#     )
#     verification_code = forms.CharField(
#         widget=forms.TextInput(attrs={
#             'class': 'form-control', 
#             'placeholder': 'Enter the code provided by your owner'
#         }),
#         label="6-Digit Owner Code"
#     )
#     password = forms.CharField(
#         widget=forms.PasswordInput(attrs={'class': 'form-control'})
#     )
#     password_confirm = forms.CharField(
#         widget=forms.PasswordInput(attrs={'class': 'form-control'}),
#         label="Confirm Password"
#     )

#     class Meta:
#         model = User  # <--- CRITICAL: This fixes the ValueError
#         fields = ['username', 'first_name', 'last_name', 'email', 'password']

#     def clean_verification_code(self):
#         code = self.cleaned_data.get('verification_code')
#         # This matches the "Secure outlet code access" requirement
#         if code != "tal69#": 
#             raise forms.ValidationError("Invalid verification code. Please contact the Owner.")
#         return code

#     def clean(self):
#         cleaned_data = super().clean()
#         if cleaned_data.get("password") != cleaned_data.get("password_confirm"):
#             raise forms.ValidationError("Passwords do not match!")
#         return cleaned_data


# # class ManagerRegistrationForm(forms.ModelForm):
# #     outlet_location = forms.CharField(max_length=100, label="Outlet Location")
# #     verification_code = forms.CharField(max_length=6, label="6-Digit Owner Code")
# #     password = forms.CharField(widget=forms.PasswordInput)
# #     password_confirm = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")

# #     class Meta:
# #         model = User
# #         fields = ['username', 'first_name', 'last_name', 'email', 'password']

# #     def clean_verification_code(self):
# #         code = self.cleaned_data.get('verification_code')
# #         # SET YOUR SECRET CODE HERE
# #         OWNER_SECRET = "123456" 
# #         if code != OWNER_SECRET:
# #             raise forms.ValidationError("Invalid verification code. Please contact the Owner.")
# #         return code

# #     def clean(self):
# #         cleaned_data = super().clean()
# #         if cleaned_data.get("password") != cleaned_data.get("password_confirm"):
# #             raise forms.ValidationError("Passwords do not match!")
# #         return cleaned_data