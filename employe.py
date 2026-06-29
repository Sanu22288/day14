class Employee:
    def __init__(self, name, age, address, email, mobile_no):
        self.name = name
        self.age = age
        self.address = address
        self.email = email
        self.mobile_no = mobile_no

    def introduce(self):
        print(f"Hello, my name is {self.name}.")
        print(f"Age: {self.age}")
        print(f"Address: {self.address}")
        print(f"Email: {self.email}")
        print(f"Mobile No: {self.mobile_no}")

e1 = Employee("Sanika", 20, "Kolhapur", "sanika@gmail.com", "9876543210")

e1.introduce()