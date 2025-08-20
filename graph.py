class point:
    def __init__(self,x=0,y=0):
        self.x=x 
        self.y=y
    def __str__(self):
        return "({0},{1})".format(self.x, self.y)
    def __gt__(self,other):
        if self.x>other.x and self.y>other.y:
            return "first object is greater than the second object"
        else:
            return "second object is greater than the first object"
ob1=point(5,8)
ob2=point(2,6)
print(ob1)
print(ob2)
print(ob1>ob2)


        