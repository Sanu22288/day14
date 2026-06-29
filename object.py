# class student:
#     pass
# s1 = student()
# s1.name = "sanika"
# s1.age = 20
# print(f"the name of student is {s1.name},and age is {s1.age}")

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# s1, s2, s3, s4, s5 = Student("Sanika",20), Student("Aniket",21), Student("Rahul",19), Student("Sumit",22), Student("Samiksha",20)
# print(s1.name, s1.age)
# print(s2.name, s2.age)
# print(s3.name, s3.age)
# print(s4.name, s4.age)
# print(s5.name, s5.age)

class student:
    def __init__(self, name, age):
       self.name = name
       self.age = age
    def introduce(self):
        print("hello my name is",self.name)
s2=student("sanika",20)
print(s2.name)
s2.introduce()

