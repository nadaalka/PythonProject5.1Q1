def quadraticFurmula1(a,b,c):
    delta = b**2 - 4*a*c
    x=(-b+ delta**0.5)/(2*a)
    return x

def quadraticFurmula2(a,b,c):
    delta = b**2 - 4*a*c
    x=(-b - delta**0.5)/(2*a)
    return x
a= float (input("non-zero a:"))
b= float (input("b:"))
c= float (input("c:"))

x1= quadraticFurmula1(a,b,c)
x2= quadraticFurmula2(a,b,c)

print(f"the first root is {x1} and the second root is {x2}")