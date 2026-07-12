name=input("enter name")
age=int(input("enter age"))
print(f"Hello {name}, you are {age} years old.")

n1=int(input("enter n1:"))
n2=int(input("enter n2:"))
print(f"sum:{n1+n2}, diff:{n1-n2}, product:{n1*n2}, quotient:{n1/n2}")

int1=int(input("enter first integer val:"))
int2=int(input("enter second integer val:"))
flt1=float(input("enter float val:"))
print("the average is:", (float(int1)+float(int2)+flt1)/3)

numerical_string=input("enter a number")
int1= int(numerical_string)
flt2= float(numerical_string)
print(int1,type(int1))
print(flt2, type(flt2))
print(numerical_string, type(numerical_string))

x =10+3*2**2
print(x)

a1=int(input("first no. :"))
a2=int(input("second no. :"))
a1=a2
print("now a1 is:", a1)
print("now a2 is:", a2)

celcius=int(input("enter the celcius:"))
flt_celcius=float(celcius)
farhn=(flt_celcius*(9/5))+32
print("temp in Fahrenheit is: ",farhn)

r=float(input("enter the radius"))
area=3.14*r*r
print(f"area: {area}")