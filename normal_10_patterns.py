print("1st:  square pattern")
n=int(input())
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print() 

print("=====================================================")

print("2nd:  reactangle pattern")
l=int(input())
b=int(input())
for i in range(b):
    for j in range(l):
        print("*",end=" ")
    print()

print("=====================================================")

print("3rd:  left right angle pattern")

n=int(input())
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()

print("=====================================================")

print("4th:  inverted left right angle pattern")  
n=int(input()) 
for i in range(n):
    for j in range(n-i):
        print("*",end=" ")
    print()

print("=====================================================")

print("5th:  rightside right angle pattern") 

n=int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    print()

print("=====================================================")

print("6th:  inverted rightside right angle pattern") 

n=int(input())
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(n-i):
        print("*",end=" ")
    print()

print("=====================================================")

print("7th:  trangle pattern") 

n=int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    for j in range(i):
        print("*",end=" ")
    print()

print("=====================================================")

print("8th:  interverted trangle pattern") 
n=int(input())
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(n-i):
        print("*",end=" ")
    for j in range(n-i-1):
        print("*",end=" ")
    print()

print("=====================================================")

print("9th:  hourglass pattern")
n=int(input())
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(n-i):
        print("*",end=" ")
    for j in range(n-i-1):
        print("*",end=" ")
    print()
for i in range(n-1):
    for j in range(n-i-1):
        print(" ",end=" ")
    for j in range(i+2):
        print("*",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    print()

print("10th:  diamond pattern")
n=int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    for j in range(i):
        print("*",end=" ")
    print()
for i in range(n-1):
    for j in range(i+2):
        print(" ",end=" ")
    for j in range(n-i-1):
        print("*",end=" ")
    for j in range(n-i-2):
        print("*",end=" ")
    print()
