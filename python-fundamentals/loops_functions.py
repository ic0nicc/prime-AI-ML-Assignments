salary=int(input("salary:"))
if salary<30000:
  print("5%")
elif salary>=30000 & salary<70000:
  print("15%")
elif salary>=70000:
  print("25%")
  
def fun1(a,b):
  for i in range(a,b+1):
    if i%2==0:
      print(i)

def fun2(n):
  while n>0:
    ld=n%10
    print(ld)
    n=n/10

def fun3(n):
  cnt=0
  while n>0:
    cnt=cnt+1
    n=n/10
  return cnt
    
def fun4(n):
  sumDigits=0
  while(n>0):
    ld=n%10
    sumDigits=sumDigits+ld
    n=n/10
  return sumDigits

for i in range(1,100):
  if i%3==0 & i%5==0:
    print(i)

def calculator(a,b,operation):
  if operation=='+':
    res=a+b
  elif operation=='-':
    res=a-b
  elif operation=='*':
    res=a*b
  elif operation=='/':
    res=a/b
  return res
  
def is_prime(n):
  if n<=1:
    return False
  elif n==2:
    return True
  for i in range(2,n):
    if(n%i ==0):
      return False
  return True

