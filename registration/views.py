from django.shortcuts import render
from .forms import StudentForm
from .models import Student

def register(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            Student.objects.create(
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                mobile=form.cleaned_data['mobile'],
                dob=form.cleaned_data['dob'],
                gender=form.cleaned_data['gender'],
                department=form.cleaned_data['department'],
                year=form.cleaned_data['year'],
                roll_number=form.cleaned_data['roll_number'],
                address=form.cleaned_data['address'],
                state=form.cleaned_data['state'],
                pincode=form.cleaned_data['pincode'],
                skills=", ".join(form.cleaned_data['skills']),
                learning_mode=form.cleaned_data['learning_mode'],
                resume=form.cleaned_data['resume'],
                about=form.cleaned_data['about'],
                agree=form.cleaned_data['agree'],
            )
            return render(request, 'registration/success.html')
    else:
        form = StudentForm()

    return render(request, 'registration/register.html', {'form': form})
