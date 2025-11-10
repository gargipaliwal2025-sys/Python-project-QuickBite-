n=5
for i in range(1,11):
    print(n,"X",i,"=",n*i)
num = 456789
count = 0
while num != 0:
    num = num//10
    count = count + 1
    print("Total digits are", count)
n = 5
k = 5
for i in range(0,n+1):
    for j in range(k-i,0,-1):
        print(j,end=" ")
    print()
l= ["Hello","Namaste","Hola","Sawasadee"]
size = len(l)-1
for i in range(size,-1,-1):
    print((l[i]),end=" ")
n=4
for i in range(0,n+1):
    print(i)
else:
    print("Done")
num = 10

if num > 1:
    for i in range(2,int(num**0.5)+1):
        if num % i == 0:
           break
else:
    print(num)
start = 25 
end = 50 
print("Prime numbers between", start, "and", end, "are:") 
for num in range(start, end + 1): 
    # all prime numbers are greater than 1 
    # if number is less than or equal to 1, it is not prime 
    if num > 1: 
        for i in range(2, num): 
            # check for factors 
            if (num % i) == 0: 
                # not a prime number so break inner loop and 
                # look for next number 
                break 
        else: 
            print(num) 
n = 10
a = 0
b = 1
next = b
count = 1
while count<=n:
    print(next, end=" ")
    count += 1
    a,b = b, next
    next = a+b
print()
num = 34567
rev = 0
while num > 0:
    remainder = num%10
    rev = rev*10 + remainder
    num = num//10
print("Reversed number:",rev)
list = [2,4,6,8,10,12]
for i in list[1::2]:
    print(i,end=" ")

n = 7
for i in range(1,n+1):
    cube = i**3
    print(cube)

terms = 5 
# first number of sequence 
num = 2 
sum_seq = 0 
# run loop n times 
for i in range(0, terms): 
    print(num, end="+") 
    sum_seq += num 
    # calculate the next term 
    num = num * 10 + 2 
print("Sum of above series is:", sum_seq) 