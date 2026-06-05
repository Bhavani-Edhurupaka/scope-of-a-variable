#print vs return:print just shows the human user output in a console.
#return is used to terminate function and gives back a value from the function
'''def a(a,b):
    print(a+b)
a(2,3)'''
'''def cal(a,b):
    return a+b
print(cal(2,3))'''
'''def add(a,b):
    c=a-b
    d=a+b
    e=a*b
    print(c)
    print(d)
    print(e)
add(5,6)'''
'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    return(c)
    return(d)
    return(e)
print(add(2,3))'''

'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    return(c)
    #return(d)
    #return(e)
print(add(2,3))'''
'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    return(c,d,e)
    
print(add(2,3))'''
#key word and positional arguments
'''def de(id,name,phone):
    id=78
    name="sreshta"
    phone=6472676768
    print(id,name,phone)
de(id="id",name="name",phone="phone")'''
'''def de(id,name,phone):
    print(id,name,phone)
de(id="id",name="name",phone="phone")
de(id="40",name="sreshta",phone=6889754456)
de(id="67",name="uuhh",phone=6778898)
de(id="76", name="hhuhu",phone="7766766554\n")
de(45,"sreshta",667473487)
de(id=87,name="sreshta",phone=787873874)'''
#default arguments:
'''def grocery(item,price):
    print("item is%s" %item)
    print("price is %.2f"%price)
grocery("rice",3000)'''
'''def grocery(item="sugar",price=600):
    print("item is %s" %item)
    print("price is %.2f"%price)
grocery()'''
'''def grocery(item="sugar",price):
    print("item is %s" %item)
    print("price is %.2f"%price)
grocery(300)#error'''
'''def grocery(item,price=900):
    print("item is %s" %item)
    print("price is %.2f"%price)
grocery("paste")'''
'''def grocery(item="cake",price=600,qty=42):
    print("item is %s" %item)
    print("price is %.f"%price)
    print("qty is %.f"%qty)
grocery()'''
#* is used to unpack the elements
'''a=[1,2,3,4,5]
print(a)
print(*a)'''
'''a=(1,2,3,4,5)
print(a)
print(*a)'''
'''a={1,2,3,4,5}
print(a)
print(*a)'''
'''a="codegnan"

print(*a)'''
'''a={"name":"sreshta","year":2006}
print(*a)'''

'''a,b,c=1,2,3,4,5
print(a)
print(b)
print(c)'''#error
'''*a,b,c=1,2,3,4,5
print(*a)
print(b)
print(c)'''
'''*a,*b,*c=1,2,3,4,5
print(*a)
print(*b)
print(*c)#error'''
'''a,b,c="codegnan"
print(a)
print(b)
print(c)#error'''
'''a,b,c="cod"
print(a)
print(b)
print(c)'''

'''*a,b,c="codegnan"
print(*a)
print(b)
print(c)'''

'''def cal():
    a=int(input())
    b=int(input())
    op=input("sum,sub,mul")
    if op=="sum":
        print(a+b)
    elif op=="mul":
        print(a*b)
    elif op=="sub":
        print(a-b)
    else:
        print("Invalid option")
cal()'''
'''def add():
    print(a+b)
def sub():
    print(a-b)
def mul():
    print(a*b)
while 1:
    a=int(input())
    b=int(input())
    op=input("sub,sum,mul")
    if op=="sum":
        add()
    elif op=="sub":
        sub()
    elif op=="mul":
        mul()
    else:
        print("Invalid")
add()
mul()
sub()'''
'''def splitbill():
    members=int(input())
    ammount=int(input())
    c=ammount//members
    print(f"per head{c}")
splitbill()'''

'''def splitbill():
    members=int(input())
    ammount=int(input())
    c=ammount//members
    print("per head {}".format(c))
splitbill()'''
#variable length arguments are automatically stores in tuple and we use star arguments
'''def check(*s):
    print(s)
    print(type(s))
check()
check(2,3,4,5,6,7)
b=[5,6,7,8]
check(*b)
c={7,8,9,9}
check(*c)
d={"name":"srehta","city":"vij"}
check(*d)'''

'''def check1(*a):
    d=2#creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5)
check1(3,4,5,6,7)
check1(3,4,5,6.7,7.9,"pooja")'''
#max
'''print(max(1,2,3,4,45))
print(min(1,2,3,4,8))
#print(sum(3,4))error'''
'''a=2,3,5,6
print(sum(a))'''

'''a=2,3,5,6
b=5,6,7
print(sum(a))
print(sum(b))'''
#marks analysis report
'''a=int(input())

    
m=[]
for i in range(1,a+1):
    print("f student{i}")
    b=int(input("enter"))
    
   
    
    m.append(b)
for i in a:
    print(a)
print(".....MarksAnalysis Report.....")
print("Total Stundents",a)
print(max(m))
print(min(m))
print(sum(m))
print(sum(m)/a)'''

#kwargs(**)
'''def check(**a):
    print(a)
    print(type(a))
check()
details={"idnos":[10,3,4],"name":["ravali","sreshta","divya"],"status":["p","a","p"]}
check(**details)'''   
'''def check(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
check()
details={"idnos":[1,2,3],"names":{"sreshta","divya","pooja"}}
check()'''
#both *,** usage
'''def final(*a,**b):
    d=3
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        if type(i) in (float,int):
            d=d+i
            print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(2,3,4,4.5,"sreshta")
final(*data)
details={"idnos":[1,2,3],"names":{"sreshta","divya","pooja"}}
final(**details)
final(*data,**details)'''

'''def railwayticket():
    ticket=1000
    Gender=input("select your gender m or f")
    if Gender=="m":
        b=int(input())
        if b>=60:
            s=ticket-ticket*30/100
            print(s)
        else:
            print(ticket)
    if Gender=="f":
        c=int(input())
        
        if c>=60:
            f=ticket-ticket*50/100
            print(f)
        else:
            print(ticket)

railwayticket()'''
#scop of the variables("local and glaobal variables"):A variable is inside the function and out side the function is called local and global variables
#A variable is define above the function and is accessble to the entire global spaceis called global variable a variable is inside the function is called local variable
'''a=2
def cal():
    print("inside",a)
cal()
print("out side",a)'''
'''a=3
def fun():
    a=5
    a=a**2
    print("inside",a)
print("out side",a)
fun()'''
#third case of both local and global variables
'''a=8

def check3():
    a=9
    print("a value is",a)
    a=0
    print("a value is",a+4)
    b=9#local variable
    print("b value is",b)
    b+=a
    print(" b value is",b)
check3()
print(" a value is",a)
print("b value is ",b)#error'''
'''a=8
b=7

def check3():
    a=9
    print("a value is",a)
     a=0
    print("a value is",a+4)
    b=9#local variable
    print("b value is",b)
    b+=a
    print(" b value is",b)
check3()
print(" a value is",a)
print("b value is ",b)'''

#usage of global key word:when user want to access the global variable inside the function directly and carry forward the updated value even 
#the update value even outside the function then we use the global keyword
'''a=5
def final():
    global a,b
    print("inside",a)
    a=6
    print("updated ",a)

    b=9
    b+=a
    print("value ",b)
final()
print("a value",a)
print("b value",b)'''
#ASSCI
#order
'''a=chr(90)
print(a)'''
'''a=ord("a")
print(a)'''
#task
'''for i in range(65,123):
    print(chr(i),end=" ")'''
a=input()
for i in a:
    print(i,":)",ord(i))
    
