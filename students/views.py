from django.shortcuts import render

def student_list(request):
    students = [
        {"name": "Alice", "grade": 85, "passed": True},
        {"name": "Bob", "grade": 62, "passed": False},
        {"name": "Charlie", "grade": 91, "passed": True},
    ]

    return render(request, "students.html", {"students": students})
