# Write a program to overload the less than (<) and equal to (==) operators. For example, create objects - ob1 and ob2 with values 3 and 4 to compare values, respectively. You can additionally create more objects to try different values.

class Operator():
    def __init__(self,x,y):
        self.x=x
        self.y=y   
ob1=Operator(3,4)        
ob2= Operator(4,5)
# print(ob1<ob2)
# print(ob1==ob2)

print(ob1.x==ob2.x)
print(ob1.x<ob2.x)