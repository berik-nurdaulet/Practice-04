#1
def square(x):
    for i in range(1,x +1):
        yield i**2
n = int(input())
for i in square(n):
    print(i)


#2
def even(x):
    for i in range(0, x + 1, 2):
        yield i
n = int(input())
print(','.join(map(str, even(n))))

#3
def div(x):
    for i in range(0, x+1,1):
        if i%3==0 and i%4==0:
            yield i

n = int(input())
for i in div(n):
    print(i, end=" ")

#4
def squares(a,b):
    for i in range(a, b +1):
        yield i**2

n, m = map(int, input().split())
for i in squares(n,m):
    print(i)


#5
def coutdown(x):
    while x>=0:
        yield x
        x-=1

n = int(input())
for i in coutdown(n):
    print(i)
    