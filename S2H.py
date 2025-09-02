class Circle:

    def __init__(self,radius):
        self.radius = radius

    def area(self):
        print("The area is: ", 3.1415*self.radius**0.5)

    def circumfrence(self):
        print("The circumfrence is: ",2*3.1415*self.radius)

obj = Circle(5)
obj.area()
obj.circumfrence()