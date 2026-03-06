from course import Course
from student import Student

math = Course("Algebra I")
language = Course("Spanish I")
science = Course("Earth Science")
history = Course("U.S. History I")
phys_ed = Course("Physical Education I")

# TODO: Add two more courses of your choosing
Cook = Course("Cooking I")
Driving = Course("Learning The Road")

test_student = Student("Jill", "Jall")
test_student.add_course(math)
test_student.add_course(language)
test_student.add_course(science)
test_student.add_course(history)

test_student2 = Student("Bill", "Ball")
test_student2.add_course(math)
test_student2.add_course(phys_ed)
test_student2.add_course(science)
test_student2.add_course(history)

# TODO Add a third test student and assign them four classes
test_student3 = Student("Gill", "Gus")
test_student3.add_course(Driving)
test_student3.add_course(Cook)
test_student3.add_course(science)
test_student3.add_course(history)

# TODO Add all the test students to a list of your own creation
student_list = [test_student, test_student2, test_student3]
# TODO print student_list


# TODO iterate over each of the students in the list and print their names and course schedules.
for student in student_list:
  print(student)
