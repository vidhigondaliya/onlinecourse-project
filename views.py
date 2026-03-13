from django.shortcuts import render

def student_registration(request):
    context = {}

    if request.method == "POST":
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        dob = request.POST.get('dob')
        course = request.POST.get('course')
        gender = request.POST.get('gender')
        terms = request.POST.get('terms')

        context = {
            'success': True,
            'full_name': full_name,
            'email': email,
            'dob': dob,
            'course': course,
            'gender': gender,
            'terms': terms,
        }

    return render(request, 'student_form.html', context)
