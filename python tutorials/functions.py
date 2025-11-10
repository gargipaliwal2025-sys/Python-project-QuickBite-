'''count = 0
while count < 10:
    count += 1
    print("G")
i = 0
while i< 100:
    i += 1
    print(i)
i = 101
while i > 1:
    i -= 1
    print(i)
n = int(input("Enter the no."))
i =1
while i < 10 :
    i += 1
    print(n*i)
num = (1,2,3,45,67,89,40,56,67)
x = 67
i = 0
while i < len(num):
    if num[i] == x:
        print("FOUND",i)
    else:
        print("finding..")
    i+=1'''
i = 1
while i <= 10:
    if (i%2!=0):
        i+=1
        continue
    print(i)
    i+=1
str  = "Gogagilapinoza"
for char in str:
    if char == "g":
        print("g found")
        break
    print(char)
else:
    print("End")
l = [1,4,9,16,25,36,49,64,81,100]
for i in range(0,len(l)):
    print(l[i])
for x in l:
    if x == 36:
        print("Found")
print(l)
for i in range(1,100,4):
    print(i)
n= int(input("Enter the no."))
sum = 0
for i in range(n+1):
    sum += i
    print(sum)
n = 6
fact = 1
i = 1
while i<=n:
    fact  *= i
    print(fact)
    i+=1