# num=int(input('Enter a Number'))

# prime=True

# for i in range(2,num):
    
#     if num % i==0:
#         prime=False
#         break
# if prime:
#     print('it  is  a prime Number')
# else:
        
#     print('Not a prime Number')
    



# print(prime)


# def isprime(n):
#     if n <=1:
#         return False

#     for i  in range(2,n):
#         if n%i==0:
#             return False

#         return True

#n=10
#count=0
#i=1
# while  count != n:
#     if isprime(i):
#         count +=1
#         print(i)

#     i=i+1

# print('10th Prime Number',i-1)
#----------------------------------------------------------------------------------------
# n=10
# i=1

# while n:
#     if isprime(i):
#         n=n-1
#         print(i)

#     i=i+1

# def isprime(n):
#     if n < 2:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True


# x = 1
# for i in range(1, 5):
#     count = 0
#     res = []
#     while count < i:
#         if not isprime(x):          # keep 1 and composite numbers
#             res.append(x)
#             count += 1
#         x = x + 1

#     print(*(res[::-1] if i % 2 == 0 else res), sep="  ")

# 
values = [1, 3,2, 2]
ans = []

def part(values, i, res):
    if i == len(values):
        ans.append(res.copy())
        return
    res.append(values[i])
    part(values, i + 1, res)
    res.pop()
    part(values, i + 1, res)

part(values, 0, [])

total = sum(values)
if total % 2 != 0:
    print("No equal split possible: total is odd")
else:
    for subset in ans:
        if 2 * sum(subset) == total:
            print(subset)
    




