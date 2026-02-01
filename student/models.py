from django.db import models
class Faculty(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
class AcademicYear(models.Model):
    year = models.CharField(max_length=9) 
    faculty=models.ForeignKey(Faculty, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=True)
    
    class Meta:
        unique_together = ('year', 'faculty')

    def __str__(self):
        return f"{self.faculty} - {self.year}"
    
class Student(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=True)
    SEMESTER_CHOICES = [
        ('1', 'First Semester'),
        ('2', 'Second Semester'),
        ('3', 'Third Semester'),
        ('4', 'Fourth Semester'),
        ('5', 'Fifth Semester'),
        ('6', 'Sixth Semester'),
        ('7', 'Seventh Semester'),
        ('8', 'Eighth Semester'),   
    ]
    semester = models.CharField(max_length=50, choices=SEMESTER_CHOICES, default='1')
    phone= models.CharField(max_length=10,unique=True,default='9876543210')
    image=models.ImageField(upload_to='student_images/', null=True, blank=True)
    

    def __str__(self):
        return f"{self.first_name} {self.last_name}"