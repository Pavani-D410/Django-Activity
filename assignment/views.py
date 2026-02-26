from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def colleges(request):
    college_list = ["SVEW", "VIT", "BVRICE"]
    return render(request, "college.html", {
        "colleges": college_list
    })

def students(request):
    student_list = [
        {"sno": 1, "name": "Anu", "branch": "CSE", "age": 17},
        {"sno": 2, "name": "Ravi", "branch": "ECE", "age": 19},
        {"sno": 3, "name": "Sita", "branch": "IT", "age": 18},
    ]
    return render(request, "students.html", {
        "students": student_list
    })

def address(request):
    return render(request, "address.html")
