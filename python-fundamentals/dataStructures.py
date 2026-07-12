def average_lst(lst):
  total=0
  for i in lst:
    total=total+i
  avg=total/len(lst)
  return avg
def mergeAndSort(lst1,lst2):
  lst3=[]
  for i in lst1:
    lst3.append(i)
  for i in lst2:
    lst3.append(i)
  lst3.sort()
  return lst3
def divideOddEven(tup1):
  tup_even=tuple([x for x in tup1 if x%2 == 0 ])
  tup_odd=tuple([x for x in tup1 if x%2 != 0])
  return tup_even, tup_odd

student={
  'Arya':90,
  'Dhruv':80,
  'Smriti':70
  }
optionID=input("Enter the optionID [A/B/C/D]")
if optionID=='A':
  name=input("Enter the name:")
  marks=int(input("Enter the marks:"))
  student[name]=marks
elif optionID=='B':
  name=input("Enter the name of the student:")
  marks=int(input("Enter the new marks:"))
  student[name]=marks
elif optionID=='C':
  name=input("Enter the name of student u wanna search:")
  print(f"marks of {name} is {student[name]}")
elif optionID=='D':
  for name,marks in student.items():
    print(f"name:{name}, marks:{marks}")

def word_len(lst):
  dct={}
  for i in lst:
    dct[i]=len(i)
  print(dct)

txt=input("enter a text")
count=0
for i in txt:
  if i==' ':
    count=count+1

def checkCommon(lst1,lst2):
  join=[]
  for i in lst1:
    join.append(i)
  for i in lst2:
    join.append(i)
    join_set=set(join)
  if len(join_set)==len(lst1)+len(lst2):
    return False
  else:
    return True

def printDuplicates(lst):
  seen=set()
  printed=set()
  for i in lst:
    if i in seen and i not in printed:
      print(i)
      printed.add(i)     
    else:
      seen.add(i)
      
def uniqueCharacters(str):
  hashMap={}
  for i in str:
    hashMap[i]=hashMap.get(i,0)+1
  for char,freq in hashMap.items():
    if freq==1:
      print(char)
    