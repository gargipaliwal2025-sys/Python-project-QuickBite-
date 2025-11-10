'''a = 330000
b = 3303
print("A")if a > b else print("=") if a == b else print("B")
c = 9 if a>b else 0
print(c)


marks = [12, 56, 32, 98, 12, 45, 1, 4]
index =0
for mark in marks :
    print(mark)
    if (index == 3):
        print("Harry,awesome!")
    index += 1
for index, mark in enumerate(marks):
    print(mark)
    if (index == 3):
        print("Harry , awesome!")
fruits = ['apple', 'banana','mango']
for index, fruit in enumerate(fruits , start = 1):
    print(index,fruit)

from math import sqrt, pi
result = sqrt(9) * pi
print(result)

from math import pi, sqrt as s
result = s(9) * pi
print(result)

import math as m 
result = m.sqrt(9) * m.pi
print(result)

import math 
print(dir(math))

my_dict = {'a': 1, 'b': 2, 'c': 3}
my_dict['a'] = 4
print(my_dict)
my_dict = {'a': 1, 'b': 2, 'c': 3}
print(list(my_dict.keys()))
my_dict = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
result = {k: v**2 for k, v in my_dict.items() if v % 2 == 0}
print(result)
set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}
set3 = set1.isdisjoint(set2)
print(set3)
my_set = {10, 20, 30, 40}
my_set.discard(25)
my_set.add(15)
print(sorted(my_set))
my_set = {1, 3, 5, 7}
my_set.update([2, 6])
print(sorted(my_set))
my_dict = {'a': 1, 'b': 2, 'c': 3}
my_dict['d'] = my_dict.get('e', 5)
print(my_dict)
stack = []

def push():
    element = input("Enter element to push: ")
    stack.append(element)
    print(f"{element} pushed into stack")

def pop():
    if not stack:
        print("Stack is Empty")
    else:
        print("Popped element:", stack.pop())

def peek():
    if not stack:
        print("Stack is Empty")
    else:
        print("Top element:", stack[-1])

def display():
    print("Stack:", stack)'''

#def calc_sum(a, b):
 #   sum = a+b
  #  print(sum)
   # return sum
"""calc_sum(5,7)
def calc_Sum(a,b):
    return a+b
sum = calc_Sum(1,2)
print(sum)
def print_hello():
    print("hello")
print_hello()
def avg_number(a,b):
    sum = a+b
    avg = sum/2
    print(avg)
avg_number(3,5)
print("Gargi",end=" ")
print("Paliwal")"""
l=["Gargi","Shubha","Manasha","Rajshri","Pragun"]
heros = ["Thor","LOKI","IronMan","SpiderMan"]
def print_list(list):
    for item in list:
        print(item,end=" , ")
print_list(l)
print_list(heros)

n=5
def calc_fun(n):
    fact=1
    for i in range(1,n+1):
     fact *= i
    print(fact)
calc_fun(6)
def converter(usd_val):
   inr_val = usd_val*83
   print(usd_val, "USD = ", inr_val, "INR")
converter(73)
def even_odd(number):
    if number%2 == 0:
      number = "even"
      print("even")
    else:
       number = "odd"
       print("odd")
even_odd(4)
def show(n):
   if(n == 0):
      return
   print(n)
   show(n-1)
show(10)
name_passenger=map(str,input().split())
for i in name_passenger:
   print(i)
#write a code to program 

    

