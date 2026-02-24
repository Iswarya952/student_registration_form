from django import forms
from datetime import date
from .models import Student

class StudentForm(forms.ModelForm):

    skills = forms.MultipleChoiceField(
        choices=Student.SKILL_CHOICES,
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Student
        fields = '__all__'
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'gender': forms.RadioSelect,
            'learning_mode': forms.RadioSelect,
            'address': forms.Textarea(attrs={'rows': 3}),
            'about': forms.Textarea(attrs={'rows': 3}),
        }

    # -------- VALIDATIONS --------
    def clean_full_name(self):
        name = self.cleaned_data['full_name']
        if len(name) < 3:
            raise forms.ValidationError("Full name must be at least 3 characters")
        return name

    def clean_mobile(self):
        mobile = self.cleaned_data['mobile']
        if len(mobile) != 10 or not mobile.isdigit():
            raise forms.ValidationError("Mobile number must be exactly 10 digits")
        return mobile

    def clean_dob(self):
        dob = self.cleaned_data['dob']
        if dob > date.today():
            raise forms.ValidationError("Date of birth cannot be a future date")
        return dob

    def clean_resume(self):
        resume = self.cleaned_data['resume']
        if not resume.name.endswith(('.pdf', '.doc', '.docx')):
            raise forms.ValidationError("Only PDF or DOC files allowed")
        return resume

    def clean_agree(self):
        agree = self.cleaned_data['agree']
        if not agree:
            raise forms.ValidationError("You must agree to the terms")
        return agree
