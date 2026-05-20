# cnt digits in a number
def count(num):
    cnt=0
    while num>0:
        digits=num%10
        cnt+=1
        num=num//10
    return cnt
num=int(input())
print(count(num))
# # reverse of a number
def reverse(num):
    revnum=0
    while num>0:
        digits=num%10
        num=num//10
        revnum=(revnum*10)+digits
    return revnum
num=int(input())
print(reverse(num))
# #palindrome of number
def palindrome(num):
    dup=num
    revnum=0
    while num>0:
        digits=num%10
        num=num//10
        revnum=(revnum*10)+digits
    if revnum==dup:
        return True
    return False
num=int(input())
print(palindrome(num))
# #amstrong number
def isamstrong(num):
    dup=num
    sum=0
    power=len(str(num))
    while num>0:
        digits=num%10
        sum=sum+(digits**power)
        num=num//10
    if sum==dup:
        return True
    return False
num=int(input())
print(isamstrong(num))
# # print divisors
def divisors(num):
    digits=[]
    for i in range(1,num+1):
        if num%i==0:
            digits.append(i)
    return digits
num=int(input())
print(divisors(num))
# # factors of a number
import math
def factors(num):
    for i in range(1,int(math.sqrt(num))+1): 
        if num%i==0:
            print(i) 
            if (num/i)!=i:
                print(num/i)
num=int(input())
factors(num)
#prime number
def primeornot(num):
    cnt=0
    for i in range(1,num+1):
        if num%i==0:
            cnt+=1
    if cnt==2:
        return True
    else:
        return False
num=int(input())
print(primeornot(num))                   
            