def singleton(args):
    d={}
    def inner():
        if len(d)==0:
            ob=args()
            d['a']=ob
        return d['a']
    return inner
@singleton
class Movie1():
    def __init__(self):
        self.maxtickets=200
    def booktickets(self):
        print(f"welcome ,the maximum tickets available are {self.maxtickets}....!!")
        seats=int(input("enter the  no. of seats you needed:"))
        if self.maxtickets>0:
            if 1<=seats<=self.maxtickets:
                self.maxtickets-=seats
                print("your seats booked successfully")
                print("enjoyy......!")
            else:
                print("please enter the valid number..!")
        else:
            print("sorry!,tickets sold out..!")
@singleton
class Movie2():
    def __init__(self):
        self.maxtickets=300
    def booktickets(self):
        print(f"welcome ,the maximum tickets available are {self.maxtickets}....!!")
        seats=int(input("enter the  no. of seats you needed:"))
        if self.maxtickets>0:
            if 1<=seats<=self.maxtickets:
                self.maxtickets-=seats
                print("your seats booked successfully")
                print("enjoyy......!")
            else:
                print("please enter the valid number..!")
        else:
            print("sorry!,tickets sold out..!")
@singleton
class Movie3():
    def __init__(self):
        self.maxtickets=300
    def booktickets(self):
        print(f"welcome ,the maximum tickets available are {self.maxtickets}....!!")
        if self.maxtickets>0:
            seats=int(input("enter the  no. of seats you needed:"))
            if 1<=seats<=self.maxtickets:
                self.maxtickets-=seats
                print("your seats booked successfully")
                print("enjoyy......!")
            else:
                print("please enter the valid number..!")
        else:
            print("sorry!,tickets sold out...!")
def bookmyshow():
    print("welcome to bookmyshow..!!!")
    print("1.Movie1 /n 2.movie2 /n 3.movie3")
    movie=int(input("choose the movie you wanted to watch:"))
    if movie==1:
        obj=Movie1()
        obj.booktickets()
    elif movie==2:
        obj=Movie2()
        obj.booktickets()
    elif movie==3:
        obj=Movie3()
        obj.booktickets()
    else:
        print("no movie")
def paytm():
    print("welcome to paytm..!!!")
    print("1.Movie1/n 2.movie2 /n 3.movie3")
    movie=int (input("choose the movie you wanted to watch:"))
    if movie==1:
        obj=Movie1()
        obj.booktickets()
    elif movie==2:
        obj=Movie2()
        obj.booktickets()
    elif movie==3:
        obj=Movie3()
        obj.booktickets()
    else:
        print("no movie")
user1=paytm()
print("----------------------------------------------------------------")
user2=bookmyshow()
print("----------------------------------------------------------------")
user3=paytm()
print("----------------------------------------------------------------")
user4=paytm()
print("----------------------------------------------------------------")
      


        

            
