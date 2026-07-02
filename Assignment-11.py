class Student:
    college_name = "Sanjay Ghodawat Institute"   # Common for all students

    def __init__(self, student_name):
        self.student_name = student_name

    def display(self):
        print("College Name:", Student.college_name)
        print("Student Name:", self.student_name)
        print()

s1 = Student("Samidha")
s2 = Student("Priya")
s3 = Student("Ritika")
s4 = Student("Sneha")
s5 = Student("Ritu")

s1.display()
s2.display()
s3.display()
s4.display()
s5.display()