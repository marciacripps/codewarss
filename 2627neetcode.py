#this is simple just return evens
def only_evens(nums):
    s = []
    for i in nums:
        if i % 2 == 0:
            s.append(i)
    return s

print(only_evens([1,2,3,4]))

# Example 1:

# Input: nums = [1, 2, 3, 3]

# Output: true

def has_dupes(nums):
    s = set()
    for i in nums:
        if i in s:
            return True
        
        s.add(i)
    return False 

nums = [1, 2, 3, 3]
print(has_dupes(nums))

#try it in one line 
def has_dupes_one_line(nums):
    return len(nums)!=len(set(nums))

print(has_dupes_one_line([1,1,2]))

#is palindrome
# Input: s = "Was it a car or a cat I saw?"
# Output: true
# Input: s = "tab a cat"
# Output: false

def isPalindrome(s): 
        #clean the str w ''.join(.lower()) and .isalnum()
        #reach for [::-1] to do the reverse work 
        cleaned = ''.join(i.lower() for i in s if i.isalnum())
        if cleaned == cleaned[::-1]:
            return True
        else:
            return False

print(isPalindrome("Was it a car or a cat I saw?"))

#simple 
def is_anagram(s,t):
    if len(s)!=len(t):
        return False
    return sorted(s)==sorted(t)


# Input: 
# nums = [3,4,5,6], target = 7

# Output: [0,1]
# Explanation: nums[0] + nums[1] == 7, so we return [0, 1].

def two_sum(nums, target):
    s = {}
    for i, num in enumerate(nums):
        need = target - num 
        if need in s: 
            return [s[need],i]
        else:
            s[num]=i

nums = [3,4,5,6]
target = 7

print(two_sum(nums,target))


# Input: strs = ["act","pots","tops","cat","stop","hat"]

# Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]
# out= {} actually looks like {"aet": ["eat", "tea"], "ant": ["tan"]} 

def group_anagrams(strs):
    out = {}
    for i in strs:
        key = ''.join(sorted(i))
        if key in out:
            out[key].append(i)
        else:
            out[key] = [i]
    return list(out.values())

strs = ["act","pots","tops","cat","stop","hat"]
print(group_anagrams(strs))


# Example 1:

# Input: nums = [1,2,2,3,3,3], k = 2

# Output: [2,3]

def topk_frequent(nums,k):
    count = {}
    for i in nums:
        if i in count:
            count[i]=count[i]+1
        else:
            count[i]=1
    return sorted(count,key=count.get,reverse=True)[:k]

nums = [1,2,2,3,3,3]
k = 2

print(topk_frequent(nums,k))


#brute force product of an array except itself

def product_except_self(nums):
    s = []
    for i in range(len(nums)):
        product = 1
        for j in range(len(nums)):
            if j != i:
                product = product * nums[j]
        s.append(product)
    return s

print(product_except_self([1, 2, 4, 6]))

#optimal solution 
def product_except_self(nums):
    s = [1] * len(nums)          # one slot per position

    left = 1
    for i in range(len(nums)):
        s[i] = left              # store left product
        left = left * nums[i]    # update for next position

    right = 1
    for i in range(len(nums) - 1, -1, -1):
        s[i] = s[i] * right      # multiply in right product
        right = right * nums[i]  # update for next position

    return s

print(product_except_self([1, 2, 3]))

def is_valid_sudoku(board):
    seen = set()
    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue
            row_key = (val, "row", r)
            col_key = (val, "col", c)
            box_key = (val, "box", r // 3, c // 3)
            if row_key in seen or col_key in seen or box_key in seen:
                return False
            seen.add(row_key)
            seen.add(col_key)
            seen.add(box_key)
    return True

