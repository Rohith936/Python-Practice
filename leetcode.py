'''
l1=[1,2,3]
l2=[3,4,5]
a=int(''.join(map(str,l1)))#123 -> means joining the list items and converting into integer 
b=int(''.join(map(str,l2)))
result=str(a+b)
print(list(map(int,result)))#converting lists


c=[1,2,3]
result=''.join(map(str,c))#123 -> means joining the list items
print(result)
print(type(result))


def nu(num):
    a=0
    while num:
        if num%2==0:
            num/=2
        else:
            num-=1
        a+=1
    return a
print(nu(17))




nums=[12,324,1234]
a=len(nums)-1
d=0
while a>=0:
    c=nums[a]
    b=0
    while c:
        c//=10
        b+=1
    a-=1
    if b%2==0:
        d+=1
print(d)

n=234
n=list(str(n))
a=len(n)-1
b=1
c=0
while a>=0:
    b*=int(n[a])
    c+=int(n[a])
    a-=1
print(b-c)

candies = [2,3,5,1,3]
extraCandies=3
a=len(candies)
b=[]
for i in range(a):
    c=candies[i]+extraCandies
    b.append(c)
d=min(b)
for i in range(a):
    if b[i]==d:
        b[i]=False
    else:
        b[i]=True
print(b)


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

'''  
'''
class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return list(set(nums1).intersection(set(nums2)))
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        num=sorted(nums1+nums2)
        if len(num)%2!=0:
            return num[len(num)//2]
        else:
            return (num[len(num)//2]+num[(len(num)//2)-1])/2
'''
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in nums:
            if i==0:
                nums.remove(i)
                nums.append(i)
                
class Solution:
    def isHappy(self, n: int) -> bool:
        b=[]
        while n:
            a=0
            b.append(n)
            for i in str(n):
                a+=int(i)**2
            if a==1:
                return True
            if a in b:
                return False
            n=a
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        a=[]
        c=0
        for i in nums:
            c+=i
            a.append(c)
        return a
class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        a=[]
        b=0
        c=len(nums)//2
        for i in range(len(nums)//2):
            a.append(nums[b])
            a.append(nums[c])
            b+=1
            c+=1
        return a
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        a=len(nums)
        nums.reverse()
        k=k%a
        nums[:k]=nums[:k][::-1]
        nums[k:]=nums[k:][::-1]
class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        a=[]
        for i in accounts:
            a.append(sum(i))
        return max(a)
class Solution:
    def addBinary(self, a: str, b: str) -> str:
        a,b=int(a,2),int(b,2)
        return str(bin(a+b)[2:])

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        a=[]
        n=set(nums)
        for i in range(1,len(nums)+1):
            if i not in n:
                a.append(i)
        return a
class Solution:
    def countDigits(self, num: int) -> int:
        c=0
        for i in str(num):
            if num%int(i)==0:
                c+=1
        return c
class Solution:
    def defangIPaddr(self, address: str) -> str:
        address=address.replace('.','[.]')
        return address
'''
s=input()
s=list(s)
a=0
b=len(s)-1
while a<b:
    if s[b] not in 'aeiouAEIOU':
        b-=1
    elif s[a] not in 'aeiouAEIOU':
        a+=1
    else:
        s[a],s[b]=s[b],s[a]
        a+=1
        b-=1    
print(''.join(s))
'''
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if needle in haystack:
            return haystack.index(needle)
        return -1
class Solution:
    def reverseWords(self, s: str) -> str:
        s=s.split()
        for i in range(len(s)):
            s[i]=s[i][::-1]
        return ' '.join(s)
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n >0:
            for x in range(n):
                a=3**x
                if a>=n:
                    if a==n:
                        return True
                    if a>n:
                        break
        return False
class Solution:
    def isBoomerang(self, points: list[list[int]]) -> bool:
        x1,y1 = points[0]
        x2,y2 = points[1]
        x3,y3 = points[2]

        return (x2-x1)*(y3-y1) != (y2-y1)*(x3-x1)
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        a=list(num1)
        b=list(num2)
        for i,j in zip(a,b):
            i=int(i)
            j=int(j)
        a=int(''.join(a))
        b=int(''.join(b))
        return str(a+b)

class Solution:
    def toLowerCase(self, s: str) -> str:
        return s.lower()

class Solution:
    def capitalizeTitle(self, title: str) -> str:
        title=title.lower()
        a=title.split(' ')
        b=[]
        for i in a:
            if len(i)<3:
                b.append(i)
            else:
                c=i.title()
                b.append(c)
        return ' '.join(b)
class Solution:
    def minMoves(self, nums: List[int]) -> int:
        a=max(nums)
        count=0
        for i in  nums:
            while i<a:
                i+=1
                count+=1
        return count
class Solution:
    def firstUniqChar(self, s: str) -> int:
        for i in s:
            if s.count(i)==1:
                return s.index(i)
        return -1
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        for i in ransomNote:
            if i not in magazine:
                return False
            if ransomNote.count(i) > magazine.count(i):
                return False
        return True
class Solution:
    def judgeCircle(self, moves: str) -> bool:
        return moves.count('U') == moves.count('D') and moves.count('L') == moves.count('R')
s = input()
lst = []
c = 0
while c < len(s):
    b = s.rfind(s[c])
    for i in range(c, b + 1):
        if s.rfind(s[i]) > b:
            b = s.rfind(s[i])
    lst.append(b - c + 1)
    c = b + 1
print(lst)
class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for i in s:
            if i in '({[':
                stack.append(i)
            else:
                if not stack:
                    return False
                if i==')':
                    if stack[-1]=='(':
                        a=stack.pop()
                    else:
                        return False
                if i=='}':
                    if stack[-1]=='{':
                        a=stack.pop()
                    else:
                        return False
                if i==']':
                    if stack[-1]=='[':
                        a=stack.pop()
                    else:
                        return False
        return len(stack)==0
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        for i in t:
            if t.count(i) != s.count(i):
                return i
class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        c=0
        for i in stones:
            if i in jewels:
                c+=1
        return c
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        return nums[len(nums)//2]
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        a=len(nums)
        for i in range(a):
            if i not in nums:
                return i
        return a
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        for i in nums:
            if nums.count(i)==1:
                return i
class Solution:
    def validPalindrome(self, s: str) -> bool:
        if s==s[::-1]:
            return True
        for i in range(len(s)):
            a=s[:i]+s[i+1:]
            if a==a[::-1]:
                return True
        return False
import itertools
class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        a=list(itertools.combinations(nums, 2))
        b=[]
        for i in a:
            b.append(sum(i))
        return max(b)
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i in nums:
            if i==target:
                return nums.index(i)
        if target<nums[0]:
            return 0
        for i in range(len(nums)-1):
            if nums[i]<target and nums[i+1]>target:
                return i+1
        return len(nums)
from itertools import permutations
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        return list(permutations(nums))
class NumArray:

    def __init__(self, nums: list[int]):
        self.nums=nums

    def sumRange(self, left: int, right: int) -> int:
        self.left=left
        self.right=right
        self.a=(sum(self.nums[self.left:self.right+1]))
        return self.a

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)

class Solution:
    def isUgly(self, n: int) -> bool:
        if n<=0:
            return False
        while n>1:
            if n%2==0:
                n//=2
            elif n%3==0:
                n//=3
            elif n%5==0:
                n//=5
            else:
                return False
        return True
class NumArray:

    def __init__(self, nums: list[int]):
        self.nums=nums

    def sumRange(self, left: int, right: int) -> int:
        self.left=left
        self.right=right
        self.a=(sum(self.nums[self.left:self.right+1]))
        return self.a

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left=0
        right=len(nums)-1
        while left<=right:
            middle=(left+right)//2
            if nums[middle]==target:
                return middle
            elif target<nums[middle]:
                right=middle-1
            elif target>nums[middle]:
                left=middle+1
        return -1
class Solution:
    def toHex(self, num: int) -> str:
        return hex(num)[2:]
