def add(a,b):
    sum=a + b
    print(sum)
def sub(a,b):
    sub=a - b
    print(sub)
def div(a,b):
    div=a / b
    print(div)
def multi(a,b):
    multi=a * b
    print(multi)
def modulas(a,b):
    modulas=a % b
    print(modulas)

a=int(input("Enter your fist number:="))
b=int(input("Enter second number:="))
c=float(input("press any resuit:,1add,2sub,3div,4multiply,5modulas:="))
if c==1:
    add(a,b)
elif c==2:
    sub(a,b)
elif c==3:
    div(a,b)
elif c==4:
    multi(a,b)
elif c==5:
    modulas(a,b)
