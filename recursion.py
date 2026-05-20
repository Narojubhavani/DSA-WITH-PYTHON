# print name n times
def print_name(i,n):
    if i>n:
        return

    print("Bhavani")
    print_name(i+1,n)


n = int(input())

print_name(1,n)
#print 1to n numbers
def print_num(i,n):
    if i>n:
        return
    print(i)
    print_num(i+1,n)

n=int(input())
print_num(1,n)
#print n to 1 numbers
def printnums(i,n):
    if i==0:
        return
    print(i)
    printnums(i-1,n)
n=int(input())
printnums(n,n)

#print 1 to n numbers using brute force
def brute1toN(i,n):
    if i<1:
        return
    brute1toN(i-1,n)
    print(i)
n=int(input())
brute1toN(n,n)

#print n to 1 numbers using brute force
def brute1toN(i,n):
    if i>n:
        return
    brute1toN(i+1,n)
    print(i)
n=int(input())
brute1toN(1,n)

#reverse the elements in array        
def reverse(arr, left, right):

    if left >= right:
        return

    arr[left], arr[right] = arr[right], arr[left]

    reverse(arr, left + 1, right - 1)


arr = list(map(int, input().split()))

reverse(arr, 0, len(arr) - 1)

print(arr)
#palindrom of a string
def palindrome(string,i):
    n=len(string)
    if i>=n/2:
        return True
    if string[i]!=string[n-i-1]:
        return False
    return palindrome(string,i+1)
string=input()
print(palindrome(string,0))
#fibanoci series
def fib(n):
    if n<=1:
        return n
    last=fib(n-1)
    lastsecond=fib(n-2)
    return last+lastsecond
n=int(input())
print(fib(n))
    
         
    
    