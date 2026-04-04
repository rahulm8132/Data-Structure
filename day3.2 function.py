# def msg():
#     print("Hello World")

# msg()
# msg()




# def arithmatic():
#     a = int(input("Enter the first number: "))
#     b = int(input("Enter the second number: "))
#     c=a+b
#     d=a-b
#     e=a*b
#     f=a//b
    
#     return c,d,e,f

# print(arithmatic())



#positional argument

# def login(username, password):
#     if username == password:
#         print("Login successful")
#     else :
#         print("Login failed")  
# pass
# username = input("Enter your username: ")
# password = input("Enter your password: ")
# login(username, password)



# keyword argument

# def login(username, password):
#     if username == password:
#         print("Login successful")
#     else :
#         print("Login failed")  
# pass
# username = input("Enter your username: ")
# password = input("Enter your password: ")
# login(username='admin', password='admin')

# default argument

# def cityName(city="Goa"):
#  print(city)
    
# cityName("Delhi")
# cityName("Nagpur")
# cityName()


# variable length argument /variable number of argument
# def nameofcity(*city):
#     print("City Name =",city)

# nameofcity("Goa","Delhi","Nagpur",)

# ------------------------------------------------------------------------
import sys
def add():
    val1=int(input("Enter the first value"))
    val2=int(input("Enter the next value"))
    
    print("Add=",val1+val2)

def sub():
    val1=int(input("Enter the first value"))
    val2=int(input("Enter the next value"))
    
    print("Sub=",val1-val2)
    
    
def mul() :
    val1=int(input("Enter the first value"))
    val2=int(input("Enter the next value"))
    
    print("Mul=",val1*val2)




def div():
     val1=int(input("Enter the first value"))
     val2=int(input("Enter the next value"))
    
     print("Div=",val1/val2)
    
    
while True:
    print("1.Addition ")
    print("2.Substraction ")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exit")
    choice = int(input("Enter your choice"))
    
    if choice == 1:
       add()
    elif choice == 2:
        sub()
    elif choice == 3:
        mul()
    elif choice ==4  :
        div()
    elif choice== 5:
        sys.exit()
    else :
        continue    

