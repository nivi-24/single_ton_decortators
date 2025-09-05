def booking(args):
    d={}
    def inner():
        if len(d)==0:
            ob=args()
            d['a']=ob
        return d['a']
    return inner
@booking
class Movie1():
    def __init__(self):
        self.maxtickets=200
    def booktickets(self):
        print(f"welcome ,the maximum tickets available are {self.maxtickets}....!!")
        seats=int(input("enter the  no. of seats you needed:"))
        if 1<=seats<=self.maxtickets:
            self.maxtickets-=seats
            print("your seats booked successfully")
            print("enjoyy......!")
        else:
            print("please enter the valid number..!")
def bookmyshow():
        print("1.movie1")
        obj=Movie1()
        obj.booktickets()
user1=bookmyshow()
print('--------------------------------------------------------')
user2=bookmyshow()
print('--------------------------------------------------------')
        
