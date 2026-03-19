#functions
'''a=10
b=20
print("the sum is:",a+b)
print("the difference os:",a-b)
print("the prodect is:",a*b)
a=100
b=200
print("the sum is:",a+b)
print("the difference os:",a-b)
print("the prodect is:",a*b)
a=1000
b=2000
print("the sum is:",a+b)
print("the difference os:",a-b)
print("the prodect is:",a*b)'''

#usin function
'''
def calculate(a,b):
   print("the sum is:",a+b)
   print("the difference is:",a-b)
   print("the prodect is:",a*b)
calculate(10,20)
calculate(100,200)
calculate(100,200)'''

'''def calculate(a,b):
   print("the power is:",a**b)
   print("the module is:",a%b)
   print("the devision is:",a//b)
calculate(1,2)
calculate(5,6)
calculate(1,5)'''

#using run time
'''def add(a,b):
   print(a+b)
add(6,8)

def add():
    a=input("a value")
    b=input("b value")
    print(a+b)
add()'''

'''
while True:
    def fullname():
        fname=input("first name is :")
        lname=input("last name is :")
        print((fname+" "+lname).title())
    fullname()
'''
#print vs return

'''def mul(a,b):
    print(a*b)
mul(2,3)'''

'''def mul(a,b):
    return a*b
print(mul(2,3))'''

'''def call(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
call(4,5)'''

'''def call(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c  #only one variable pass after terminate
    return d
    return e
print(call(3,4))'''

'''def call(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c,d,e
print(call(3,4))'''

#split bill
'''def range(a):
    b=30000/30
    return b
print(range(30))'''

'''
def splitbill():
    a=int(input("enter the total members:"))
    b=int(input("enter the amount:"))
    print( "perhead",b//a)
splitbill()'''



'''
def splitbill():
    a=int(input("enter the total members:"))
    b=int(input("enter the amount:"))
    print("bill is {}".format(b//a))
    print(f"bill is {b//a}")
splitbill()'''



'''def task(add,sub,mul):
    
    return (c,d,e)
if add == "a+b" and sub ==" a-b" and mul == "a*b":
    print("add",a+b)

    print("sub",a-b)

    print("mul",a*b)
print(task(a+b,a-b,a*b))'''

#add/sub/mul
'''while True:
    def task(a, b, choice):
        if choice == "add":
            return a + b
        elif choice == "sub":
            return a - b
        elif choice == "mul":
            return a * b
        else:
            return "Invalid choice"

    a = int(input("Enter a: "))
    b = int(input("Enter b: "))

    print("Choose option: add / sub / mul")
   
    choice = input("Enter choice:")
    result = task(a, b, choice)
    print("Result:", result)'''


'''
def task(num,choice):
    if choice =="even" :
        return a%2==0
    elif choice == "odd" :
        return a%2!=0
    elif 
        return "number  is negative" 

num=input("enter the number:")


print("choose option:even,odd,pos,neg")
choice=input("enter the choice:")
result=task(num,choice)                  #wrong
print("results",result)'''


# even/odd/pos/neg
'''def check(num, choice):
    if choice == "even":
        if num % 2 == 0:
            return "Even Number"
        else:                          #correct
            return "Not Even"
    
    elif choice == "odd":
        if num % 2 != 0:
            return "Odd Number"
        else:
            return "Not Odd"
    
    elif choice == "pos":
        if num > 0:
            return "Positive Number"
        else:
            return "Not Positive"
    
    elif choice == "neg":
        if num < 0:
            return "Negative Number"
        else:
            return "Not Negative"
    
    else:
        return "Invalid choice"


num = int(input("Enter number: "))
print("Choose: even / odd / pos / neg")
choice = input("Enter choice: ")

result = check(num, choice)
print("Result:", result)'''

#password checker
'''
def password(num,choice):
    if choice == "length of password":
        return len(num)
    if choice == "check digits":
        return num.index()

num=input("enter the mumber:")
print("choose option:length/digits")
choice=input("enter choice:")
result=password(num,choice)
print("resuli",result)

'''

'''
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

a = int(input("Enter a: "))
b = int(input("Enter b: "))

print("1.Add  2.Sub  3.Mul")
choice = int(input("Enter choice: "))

if choice == 1:
    print("Result:", add(a, b))
elif choice == 2:
    print("Result:", sub(a, b))
elif choice == 3:
    print("Result:", mul(a, b))
else:
    print("Invalid choice")'''
'''
while True:
    def even_odd(n):
        return "Even" if n % 2 == 0 else "Odd"

    def pos_neg(n):
        return "Positive" if n >= 0 else "Negative"

    num = int(input("Enter number: "))

    print("1.Even/Odd  2.Positive/Negative")
    choice = int(input("Enter choice: "))

    if choice == 1:
        print(even_odd(num))
    elif choice == 2:
        print(pos_neg(num))
    else:
        print("Invalid choice")'''

def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b if b != 0 else "Cannot divide by zero"
def mod(a, b): return a % b if b != 0 else "Cannot mod by zero"

while True:
    print("\n1.Add 2.Sub 3.Mul 4.Div 5.Mod 6.Exit")
    
    try:
        choice = int(input("Enter choice: "))
    except:
        print("Invalid input")
        continue

    if choice == 6:
        print("Program End")
        break

    if choice in [1,2,3,4,5]:
        try:
            a = int(input("Enter a: "))
            b = int(input("Enter b: "))
        except:
            print("Invalid numbers")
            continue

        if choice == 1:
            print("Result:", add(a, b))
        elif choice == 2:
            print("Result:", sub(a, b))
        elif choice == 3:
            print("Result:", mul(a, b))
        elif choice == 4:
            print("Result:", div(a, b))
        elif choice == 5:
            print("Result:", mod(a, b))
    else:
        print("Invalid choice")











































