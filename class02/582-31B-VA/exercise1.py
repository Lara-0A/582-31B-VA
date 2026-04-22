class Friend:
    def __init__(self, name, last_name, age, hobby):
        self.name = name
        self.last_name = last_name
        self.age = age
        self.hobby = hobby
    # create a function that shows their information
    def print_info(self):
        print(self.name, self.age, self.hobby)
    def greet(self):
        print("Hello!", self.name)

# create 3 instances
friend1 = Friend("emma", "Smith", 37, "running")
friend2 = Friend("samantha", "robert", 30, "gaming")
friend3 = Friend("mark", "login", 27, "reading")

friend1.greet()
friend2.greet()
friend3.greet()

friend1.print_info()