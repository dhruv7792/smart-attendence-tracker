from django.db import models

class Student(models.Model):
    roll_no = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    semester = models.IntegerField()

    def __str__(self):
        return f"{self.roll_no} - {self.name}"


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    total_classes = models.IntegerField(default=0)
    attended_classes = models.IntegerField(default=0)

    def attendance_percentage(self):
        if self.total_classes == 0:
            return 0
        return (self.attended_classes / self.total_classes) * 100


class Performance(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    marks = models.FloatField()

    def remark(self):
        if self.marks >= 75:
            return "Good"
        elif self.marks >= 50:
            return "Average"
        else:
            return "Needs Improvement"

