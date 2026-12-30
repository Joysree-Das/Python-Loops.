#loops in python

#while loop
count = 1
while count<=5:
    print("hello")
    count = count+1

print(count)
print("the loop is end")


i = 1
while i<=10:
    print("world",i)
    i = i+1


i1 = 1
while i1<=5:
    print(i1)
    i1 = i1+1


i2 = 5
while i2>=1:
    print(i2)
    i2 = i2-1


#print number from 1 to 100
num1 = 1
while num1 <= 100:
    print(num1)
    num1 = num1+1

#print number from 100 to 1
num2 = 100
while num2 >= 1:
    print(num2)
    num2 = num2-1


#print the multiplication table of a number n
n = int(input("Enter the number: "))
j = 1
while j<=10:
    print("The table is: ",n*j)
    j=j+1

#print the element of the following list using loop
#[1,4,9,16,25,36,49,64,81,100]


list = [1,4,9,16,25,36,49,64,81,100]
k = 0
while k<=9:    #or k<len(list)
    print(list[k])
    k = k+1


#search for a number x in this tuple using loop
tuple = (1,4,9,16,25,36,49,64,81,100,49)
x = int(input("Enter x: "))
v = 0
while v<len(tuple):
    if(tuple[v] == x):
        print("exists")
    else:
        print("finding")
    v = v+1


#break statements
w = 1
while w<=5:
    print(w)
    if(w==3):
        break
    w = w+1


#continue statement
u = 1
while u<=5:
    if(u == 3):
        u = u+1
        continue   #skips one iteration
    print(u)
    u = u+1


#for loop in python
#it is used for traversing list,tuple,string

nums = [1,2,3,4,5,6]
for val in nums:
    print(val)

veg = ("potato","tomato","onion","garlic")
for item in veg:
    print(item)

str = "apnacollege"
for char in str:
    print(char)

#for loop with else
set = {1,2,3,4}
for num in set:
    print(num)
else:
    print("end loop")


#print the element of the following list using for loop
#[1,4,9,16,25,36,49,64,81,100]

list1 = [1,4,9,16,25,36,49,64,81,100]
for num1 in list1:
    print(num1)


#search for a number x in this tupkle using loop
#(1,4,9,16,25,36,49,64,81,100)

tup = (1,4,9,16,25,36,49,64,81,100)
y = int(input("Enter y: "))
for val1 in tup:
    if(val1 == y):
        print("y is found")
    else:
        print("finding")


#range
print(range(2))

seq1 = range(5)
print(seq1[0])
print(seq1[1])
print(seq1[2])
print(seq1[3])
print(seq1[4])


#loop in rage
seq2 = range(10)
for e in seq2:
    print(e)


#range(start?,stop,step?)


#using for and range print numbers from 1 to 100

seq4 = range(1,101)
for f in seq4:
    print(f)


#print numbers from 100 to 1
seq5 = range(100,1,-1)
for s in seq5:
    print(s)


#print the multiplication table of a number m
m = int(input("Enter m: "))
seq6 = range(11)
for ele in seq6:
    print(m*ele)



#write a program to find the sum of first n number using while loop
t = int(input("Enter t: "))
sum = 0
count10 = 0
while count10<=t:
    sum = sum+count10
    count10 = count10+1
print(sum)


#write a program to find the factorial of first n numbers using for loop 
ii = 5
count11 = 1
for elem in range(1,ii+1):
    count11 = count11*elem

print(count11)