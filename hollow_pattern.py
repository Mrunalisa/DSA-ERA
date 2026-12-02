print("1st: hollow square pattern")
n=int(input())
for i in range(n):
    for j in range(n):
        if j==0 or j==n-1 :
            print("*",end=" ")
        elif(i==0 or i==n-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print() 

print("=====================================================")

print("2nd: hollow reactangle pattern")
l=int(input())
b=int(input())
for i in range(b):
    for j in range(l):
        if j==0 or j==l-1 :
            print("*",end=" ")
        elif(i==0 or i==b-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

print("=====================================================")

print("3rd: hollow left right angle pattern")

n=int(input())
for i in range(n):
    for j in range(i+1):
        if(j==0 or j==i or i==n-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

print("=====================================================")

print("4th: hollow inverted left right angle pattern")  
n=int(input()) 
for i in range(n):
    for j in range(n-i):
        if j==0 or i==0 or j==n-i-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

print("=====================================================")

print("5th: hollow rightside right angle pattern") 

n=int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(i+1):
        if j==0 or i==n-1 or j==i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

print("=====================================================")

print("6th: hollow inverted rightside right angle pattern") 

n=int(input())
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(n-i):
        if j==0 or i==0 or j==n-i-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

print("=====================================================")

print("7th: hollow trangle pattern") 

n=int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end=" ") 
    for j in range(i+1):
        if j==0 or i==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for j in range(i):
        if j==i-1 or i==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

print("=====================================================")

print("8th: hollow interverted trangle pattern") 
n=int(input())
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(n-i):
        if j==0 or i==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for j in range(n-i-1):
        if j==n-i-2 or i==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

print("=====================================================")

print("9th: hollow hourglass pattern")
n=int(input())
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(n-i):
        if j==0 or i==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for j in range(n-i-1):
        if j==n-i-2 or i==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(n-1):
    for j in range(n-i-1):
        print(" ",end=" ")
    for j in range(i+2):
        if j==0 or i==n-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for j in range(i+1):
        if j==i or i==n-2:
            print("*",end=" ")  
        else:
            print(" ",end=" ")
    print()

print("=====================================================")

print("10th: hollow diamond pattern")
n=int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(i+1):
        if j==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for j in range(i):
        if j==i-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(n-1):
    for j in range(i+2):
        print(" ",end=" ")
    for j in range(n-i-1):
        if j==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for j in range(n-i-2):
        if j==n-i-3:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
        
