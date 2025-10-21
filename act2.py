class st:
    grade = 10
    name = "Lumian"

    def intro(self):
        print("Hi, am student")
    def details(self):
        print("My name is",self.name)
        print("I study in Grade",self.grade)

ob=st()
ob.intro()
ob.details()