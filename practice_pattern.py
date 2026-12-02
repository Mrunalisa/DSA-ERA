n=int(input())
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()

print("================================================================")

for i in range(n):
        for j in range(n):
            if i==0 or i==n-1:
                print("*",end=" ")
            elif j==0 or j==n-1:
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()

print("================================================================")

for i in range(n):
    for j in range(i+1):
         print("*",end=" ")
    print()

print("================================================================")

for i in range(n):
    for j in range(n-i):
         print("*",end=" ")
    print()

print("================================================================")

for i in range(n):
    for j in range(n-i):
         print(" ",end=" ")
    for j in range(i+1):
             print("*",end=" ")
    print()

print("================================================================")

for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(n-i):
         print("*",end=" ")
    print()

print("================================================================")

for i in range(n):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(i+1):
         print("*",end=" ")
    for j in range(i):
             print("*",end=" ")
    print()

print("================================================================")

for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(n-i):
         print("*",end=" ")
    for j in range(n-i-1):
             print("*",end=" ")
    print()

print("================================================================")

for i in range(n):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(i+1):
         print("*",end=" ")
    for j in range(i):
             print("*",end=" ")
    print()
for i in range(n):
    for j in range(i+2):
        print(" ",end=" ")
    for j in range(n-i-1):
         print("*",end=" ")
    for j in range(n-i-2):
             print("*",end=" ")
    print()

print("================================================================")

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
    for j in range(i+3):
         print("*",end=" ")
    for j in range(i):
             print("*",end=" ")
    print()

print("================================================================")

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
    for j in range(i+3):
         print("*",end=" ")
    for j in range(i):
             print("*",end=" ")
    print()

print("================================================================")

