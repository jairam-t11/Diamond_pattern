n = int(input())
for i in range(n):
    zero = "0 " * (2* i + 1)
    dot = ". " * (n - i - 1)
    each = dot + zero + dot
    print(each)
for i in range(1,n):
    zero = "0 " * (2* (n-i) - 1)
    dot = ". " * (i)
    each = dot + zero + dot 
    print(each)
