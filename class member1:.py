class member1:
    def __init__(self,eyecolour,height_cm):
        self.eyecolour = eyecolour
        self.height_cm = height_cm
    
    def traits(self):
        print("eye colour is ",self.eyecolour)
        print("height in cm is ",self.height_cm)

class two(member1):
    def __init__(self,name,age,eyecolour,height):
        self.name = name
        self.age = age
        super().__init__(eyecolour,height)

    def traits_new(self):
        print("name is ",self.name)
        print("age is ",self.age)
        super().traits()
    
    def fav_hobby(self,hobby):
        print(self.name,"loves ",hobby)  

child = two("JOY",15,"brown",155)
child.traits_new()
child.fav_hobby("Cricket")