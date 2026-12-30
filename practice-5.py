#Print numbers from 1 to 10 using a for loop and range().
range1 = range(1,11)
for el in range1:
    print("The number: ",el)


#Print numbers from 1 to 50.
range2 = range(51)
for el1 in range2:
    print(el1)


#Print all even numbers from 1 to 100.
range3 = range(1,101)
for el2 in range3:
    if(el2%2 == 0):
        print(el2)
print("The loop is end")


#Print all odd numbers from 1 to 100.
range4 = range(1,101)
for el4 in range4:
    if(el4%2 != 0):
        print(el4)

print("The loop is end")


#Print numbers from 20 to 1 in reverse order.
range5 = range(20,0,-1)
for el5 in range5:
    print(el5)


#Print numbers from 5 to 50 with a step of 5.
range6 = range(5,51,5)
for el6 in range6:
    print(el6)


#Print the multiplication table of a given number.
n = 9
range7 = range(1,11)
for el7 in range7:
    print(n*el7)


#Calculate the sum of numbers from 1 to 100.
range8 = range(1,101)
sum = 0
for el8 in range8:
    sum = sum+el8

print("The sum is: ",sum)


#Calculate the sum of all even numbers from 1 to 100.
range9 = range(1,101)
sum1 = 0
for el9 in range9:
    if(el9%2 == 0):
        sum1 = sum1+el9

print("The sum is: ",sum1)


#Calculate the factorial of a given number.
m = 5
fact = 1
range10 = range(1,m+1)
for el10 in range10:
    fact = fact*el10
print("The factiorial is: ",fact)


#Count the number of vowels in a given string.
#Print every second character of a given string using range().

str = "mynameisoishee"
range11 = range(0,len(str),2)
for i in range11:
    print(str[i])


#while loop questions
#Print numbers from 1 to 10.

i1 = 1
while i1<=10:
    print(i1)
    i1 = i1+1

#Print numbers from 10 to 1 in reverse order.
i2 = 10
while i2>=1:
    print(i2)
    i2 = i2-1


#Print all even numbers from 1 to 50.
i3 = 1
while(i3<=50):
    if(i3%2 == 0):
        print(i3)
    i3 = i3+1


#Calculate the sum of numbers from 1 to 100.

sum2 = 0
i4 = 0
while(i4<=100):
    sum2 = sum2+i4
    i4 = i4+1
print(sum2)


#Print numbers from 1 to 20, but stop at 10.
i5 = 1
while i5<=20:
    print(i5)
    if(i5 == 10):
        break
    i5 =i5+1

#Print numbers from 1 to 20, skipping 5 and 10.
i6 = 1
while i6<=20:
    if((i6 == 5) & (i6==10)):
        i6 = i6+1
        continue
    print(i6)
    i6 = i6+1