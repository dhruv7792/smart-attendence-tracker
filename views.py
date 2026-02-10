from django.shortcuts import render, redirect
from .models import Student, Attendance, Performance

def dashboard(request):
    if request.method == "POST":
        roll_no = request.POST.get("roll_no")
        name = request.POST.get("name")
        semester = request.POST.get("semester")
        total_classes = request.POST.get("total_classes")
        attended_classes = request.POST.get("attended_classes")
        marks = request.POST.get("marks")

        # AI-assisted validation logic
        if not Student.objects.filter(roll_no=roll_no).exists():
            student = Student.objects.create(
                roll_no=roll_no,
                name=name,
                semester=semester
            )

            Attendance.objects.create(
                student=student,
                total_classes=total_classes,
                attended_classes=attended_classes
            )

            Performance.objects.create(
                student=student,
                marks=marks
            )

        return redirect("dashboard")

    students = Student.objects.all()
    data = []

    for student in students:
        attendance = Attendance.objects.filter(student=student).first()
        performance = Performance.objects.filter(student=student).first()

        attendance_percent = attendance.attendance_percentage() if attendance else 0

        data.append({
            'student': student,
            'attendance': attendance_percent,
            'marks': performance.marks if performance else "-",
            'remark': performance.remark() if performance else "Not Entered"
        })

    return render(request, "tracker/dashboard.html", {"data": data})
