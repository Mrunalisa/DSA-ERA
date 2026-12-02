print("1.fibo")

n=int(input())
def fibo(n):
    if (n<=1):
        return n
    else:
        return fibo(n-1)+fibo(n-2)

res=fibo(n)
for i in range(n+1):
    print(fibo(i),end=" ")
print()
print(f"{n} = {res}")

print("=======================================================================")

print("2.amstrong")

a = int(input("enter armstrong no : "))
no = a
count = 0
while a > 0:
    count += 1
    a = a // 10
a = no
total = 0
while a > 0:
    rem = a % 10
    total += rem ** count
    a = a // 10

if no == total:
    print(f"{no} is armstrong")
else:
    print(f"{no} is not armstrong")

print("=======================================================================")

print("3.prime no")

n=int(input("enter prime no : "))
for i in range(2,n):
    if n%i==0:
        print(f"{n} is not prime")
        break
else:
    print(f"{n} is prime")

print("=======================================================================")

print("4. Factorial no")

n=int(input())
fact=1
for i in range(1,n+1):
    fact*=i

print(f"{n} factorial is {fact}")

print("=======================================================================")

print("5. string anagram")
s1=input()
s2=input()
if(sorted(s1)==sorted(s2)):
    print(f"{s1} and {s2} are anagram")
else:
    print(f"{s1} and {s2} are not anagram")

print("=======================================================================")

print("6. int anagram")
s1=int(input())
s2=int(input())
if sorted(str(s1))==sorted(str(s2)):
    print(f"{s1} and {s2} are anagram")
else:
    print(f"{s1} and {s2} are not anagram")

print("=======================================================================")

print("7. palindrome")
s=input()
s=s.replace(" ","").lower()
if s==s[::-1]:
    print(f"{s} is palindrome")
else:
    print(f"{s} is not palindrome")

print("=======================================================================")

print("8. reverse no")
n=int(input())
sum=0
while n>0:
    rem=n%10
    sum=sum*10+rem
    n=n//10
print(f"reverse of the no is {sum}")

s1=input("reverse str: ")
print(s1[::-1])

print('[palindrome checker]')
s1=input("reverse str: ")
if s1==s1[::-1]:
    print(f"{s1} is palindrome")
else:
    print(f"{s1} is not palindrome")
