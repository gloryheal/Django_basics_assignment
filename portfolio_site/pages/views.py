from django.shortcuts import render

# Create your views here.
# the home page which contains a bio with the name, short intro about self and current focus
def index_view(request):
    context={
        "name": "Racheal Gloria Apok",
        "self_intro": "I am a passionate about web development and creating interactive, user-friendly applications that simplify life for everyone",
        "current_focus": [
            "Learning Django",
            "Practicing Python",
            "Building practical projects with django and python",
            "Improving my portfolio"
        ]
    }
    return render(request, 'index.html', context)
#for the education page
def education_view(request):
    education_view=[]
    #creates an empty list where all levels of education will be stored
    most_recent={
        "school_name": "Refactory Academy",
        "graduation_year": 2025,
        "degree": "Certificate in Computer Science with Python",
        "achievements": "Building my portfolio using the django MVT "
    }
    second={
        "school_name": "GIZ Bootcamp",
        "graduation_year": 2025,
        "degree": "Certificate in AI and Data Science with python",
        "achievements": "Built a model that predicts customer churn for a telco and provides solutions on how to retain customers"
    }
    third={
        "school_name": "Code Queen",
        "graduation_year": 2025,
        "degree": "Certificate in Web and App development",
        "achievements": "Built a safemove app for Kavyber hackathon to help solve the transport fragmentation in public transport in Uganda and improve safety by including as SOS, real-time tracking tracking features to the app" 
    }
    #adding all the different forms of education to the education_view list that was created above
    education_view.append(most_recent)
    education_view.append(second)
    education_view.append(third)

#creating the contextlist
    context={
        "education_view": education_view,
    }
        
    
        
    return render(request, 'education.html', context)

