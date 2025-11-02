from django.shortcuts import render

# Create your views here.
# the home page which contains a bio with the name, short intro about self and current focus
def index_view(request):
    context={
        "name": "Racheal Gloria Apok",
        "self_intro": "I am a passionate about web development and creating interactive, user-friendly applications",
        "current_focus": "Learning Django, Python, and building practical projects"
    }
    return render(request, 'pages/index.html', context)
#for the education page
    context={
        "school_name": "Refactory Academy",
        "graduation_year": 2025,
        "degree": "Certificate in Computer Science with Python",
    }
    return render(request, 'pages/education.html', context)

