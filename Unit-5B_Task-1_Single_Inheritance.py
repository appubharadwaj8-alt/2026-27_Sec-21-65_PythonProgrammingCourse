class person:
    def __init__(self, name):
        self.name = name
        
        def show(self):
            print(f"Name: {self.name}")
            
            class student(person):
                def __init__(self, name, course):
                    super().__init__(name)
                    self.course = course

                def show_course(self):
                    print(f"Name: {self.name}, Course: {self.course }")
                    
s=student("hanif", "Computer Science")
s.show()
s.show_course()