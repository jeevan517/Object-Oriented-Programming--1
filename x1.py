class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age



        student1 = Student("Messi", 37)
        student2 = Student("Ronaldo", 41)

        print("the name of the student1: " , student1.name)
        print("the age of the student1: " , student1.age)
        print("the name of the student2: " , student2.name)
        print("the age of the student2: " , student2.age)