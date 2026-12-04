# Second largest number in a list
# l=[22,4,2,5,3,100]
# first=float('-inf')
# second=float('-inf')

# for i in l:
#     if i > first:
#         second=first
#         first=i
#     elif i > second and i != second:
#         second=i


# print(first)
# print(second)

# # 3rd Largest Element
# l1 = [22, 4, 2, 5, 3, 100]

# first = float('-inf')
# second = float('-inf')
# third = float('-inf')

# for i in l:
#   if i > first:
#     third = second
#     second = first
#     first = i
#   elif i > second and i != first:
#     third = second
#     second = i
#   elif i > third and i != first and i != second:
#     third = i

# print('First:', first)
# print('Second:', second)
# print('Third:', third)



'''reverse a array '''
# l=0
# r=len(l1)-1
# print(l1)
# while l<=r:
#     l1[l],l1[r]=l1[r],l1[l]
#     l +=1
#     r -=1


# print(l1)


''' Rotate an array left by K positions.'''
# num=[1,2,3,4,5]
# k=2
# one line answer
# ans=num[3:]+num[:3]
# print(ans)
# for i in range(k):
#     e=num.pop()
#     num.insert(0,e)

# print(num)
 

''' Rotate an array right by K positions.'''
# ans= [30, 40, 50, 10, 20]
# values=[10,20,30,40,50]
# ans=values[::-1]
# ans=ans[:3][::-1] + ans[3:][::-1]
# print(ans)

#Move all zeros to the end.
'''
values=[0,1,0,3,12]

i=0
j=1
while j<len(values):
    if values[i]==0 and values[j] !=0:
        values[i],values[j] = values[j],values[i]
        i +=1
    elif values[i] !=0:
        i +=1

    j +=1



print(values)

'''

# Remove duplicates from a sorted array.
'''
nums=[1,2,2,3,4,4,5]
i=0
while i < len(nums) - 1:
    if nums[i] == nums[i + 1]:
        nums.pop(i)
    else:
        i += 1

print(nums)

'''

#Find the missing number from 1 to N.
'''
values=[1,2,3,4,6]
output = 2n=6
original_sum = n * (n + 1) // 2
current_sum = sum(values)
number_missing = original_sum - current_sum
print(number_missing)
'''

# Find the majority element (Moore's Voting Algorithm).
'''
nums = [2, 2, 1, 1, 1, 2, 2]
# output = 2

h = len(nums) // 2
d = {}
result = None

for i in nums:
  if i in d:
    d[i] += 1
  else:
    d[i] = 1

  if d[i] > h:
    result = i

print(result)

'''

# Find two numbers whose sum equals the target (Two Sum).
'''
values = [2, 7, 11, 15]
target = 9
d = {}
for i in values:
    val=target-i
    if val in d:
        print((d[val], i))
        break
    d[i] = i
'''

# Find all pairs with a given sum.
'''
values = [1, 5, 7, -1, 5]
target = 6
d={}
res=[]
for i in values:
    ele=target-i
    if ele in d:
        d[ele]=i
        res.append((ele,i))
    else:
        d[i]=i

print(d)
print(res)
'''

# Find the maximum subarray sum (Kadane's Algorithm).
'''
total = 0
maximum = float('-inf')
values = [-2,1,-2,24,3]
for i in values:
    total += i
    maximum = max(maximum, total)
    if total < 0:
        total = 0

print(maximum)
'''


# Find the maximum subarray product 
'''
values = [2, 3, -2, 4]
max_product=1
product=1
for i in values:
    product *= i
    max_product = max(max_product, product)
    if product == 0:
        product = 1

print(max_product)
'''
# what is Find the longest consecutive sequence
'''
l = [1, 1, 1, 2, 3, 4, 5, 10, 12, 13]

if not l:
    print(0)
else:
    count = 1
    total = 1
    for i in range(1, len(l)):
        if l[i] == l[i - 1]:
            continue
        elif l[i] == l[i - 1] + 1:
            count += 1
        else:
            count = 1
        total = max(total, count)
    print(total)  

'''

#Find the leaders in an array.
'''

def find_leaders(arr):
    leaders = []
    max_from_right = float('-inf')

    for x in reversed(arr): # ----> Reversed Is inbuild method so i reversed
        if x >= max_from_right:
            leaders.append(x)
            max_from_right = x

    return leaders[::-1]  # restore original left-to-right order


print(find_leaders([16, 17, 4, 3, 5, 2]))  # [17, 5, 2]
print(find_leaders([1, 2, 3]))             # [3]
print(find_leaders([]))                    # []
'''
#---------------------------------------------------------------------------------------------------------------------

# Check Whether Two Strings Are Anagrams
# Question: Given two strings, 
# check whether both contain exactly the same characters with the same frequencies.
s="listen"
t="silent"
'''
# Flag=True

# if len(s)==len(t):
#     for i in s:
#         if i not in t:
#             Flag=False

#             break

#     print(Flag)
# print("Not ")
#-----------------------------------------------------------------------------
# Another Apporach

if len(s)==len(t) and sorted(s)==sorted(t):
    print("It is Anagram")
else:
    print("It is Not Anagram")

'''
#------------------------------------------------------------------------------------------------------------------
# Find the First Non-Repeating Character
# Question: Given a string, find the first character that appears exactly once.

# Example 1:
# Input: "aabbcde"

# Output: "c"
'''
s="aabbccddee"
d={}
for i in s:
    d[i]=d.get(i,0)+1

   

print(d)

for i in d:
    if d[i]==1:
        print(i)
        break
else:
    printa(-1)
'''

#---------------------------------------------------------------
# remove the Duplicate charater from string
s="aabbccddee"
d={}
st=set()
for i in s:
    d[i]=d.get(i,0)+1

print(d)
ans=""
for i in d:
    ans=ans+i

print(ans)

#-------------------------------------------------------------------------------------------------------
# Find the Longest Common Prefix
# Question: Given a list of strings, find the longest prefix common to all strings.
'''
def longest_common_prefix(strs):
    if len(strs) == 0:
        return ""

    result = ""
    base = strs[0]

    for i in range(len(base)):
        for word in strs[1:]:
            # Stop if this word is too short or its character at i differs
            if i == len(word) or word[i] != base[i]:
                return result
        result += base[i]

    return result


print(longest_common_prefix(["flower", "flow", "flight"]))  # "fl"
print(longest_common_prefix(["dog", "racecar", "car"]))     # ""
print(longest_common_prefix(["interview", "internet"]))     # "inter"
print(longest_common_prefix(["alone"]))                     # "alone"
'''

#------------------------------------------------------------------------------------------
# Longest Substring Without Repeating Characters
# Important SP/DSE pattern
# Question: Given a string, find the length of the longest substring that contains no repeated characters.

# Input: "abcabcbb"
# Output: 3
# s="abcabcbb"

# Question: Given a string, find the length of the longest substring that contains no repeated characters.

# Input: "abcabcbb"
# Output: 3
'''
s = "abcabcbb"

res = ""
ans = []
count = 0

for i in s:
    if not i in ans:
        ans.append(i)
        count += 1

    else:
        # Remove from the front until the repeated character is gone
        while i in ans:
            ans.pop(0)
            count -= 1
        ans.append(i)
        count += 1

    # Save the window if it's the longest so far
    if count > len(res):
        res = "".join(ans)

print(len(res))  # 3

# best and Optimal Soluction for this question
d={}
maxi=0
l=0
r=0
f="abcabcbb"
while r < len(f):
    if f[r] in d:
        l=max(l,d[f[r]]+1)


    maxi=max(maxi,r-l+1)
    d[f[r]]=r
    r +=1

print(maxi)


'''
'''
#------------------------------------------------------------------------------------------------------------
# Check Whether One String Is a Rotation of Another
# Question: Given two strings, check whether the second string can be obtained by rotating the first string.
def are_rotations(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    return s2 in s1 + s1

print(are_rotations("abcd", "cdab"))  # True
print(are_rotations("abcd", "acbd"))  # False
print(are_rotations("aaab", "abaa"))  # True
print(are_rotations("abc", "abcd"))   # False
#-------------------------------------------------------------------------------------------
'''
# 13. Find All Permutations of a String

def permu(res, values):
    if len(res) == len(values):
        print("".join(res))
        return

    for i in range(len(values)):
        if values[i] not in res:
            res.append(values[i])
            permu(res, values)
            res.pop()

permu([], "abc")