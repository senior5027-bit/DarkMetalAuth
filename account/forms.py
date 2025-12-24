from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['shomare']
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['shomare']
    
    def clean_shomare(self):
        shomare = self.cleaned_data.get('shomare', '').strip()
        if not shomare:
            raise forms.ValidationError("شماره تلفن الزامی است")
        if not shomare.isdigit():
            raise forms.ValidationError("شماره تلفن باید فقط عدد باشد")
        if len(shomare) != 11:
            raise forms.ValidationError("شماره تلفن باید ۱۱ رقم باشد")
        if not shomare.startswith('09'):
            raise forms.ValidationError("شماره با ۰۹ باید شروع شود")
        return shomare
