# Winter is coming, you must prepare your ski holidays. The objective of this kata is to determine the number of pair of gloves you can constitute from the gloves you have in your drawer.

# Given an array describing the color of each glove, return the number of pairs you can constitute, assuming that only gloves of the same color can form pairs.

# Examples:
# input = ["red", "green", "red", "blue", "blue"]
# result = 2 (1 red pair + 1 blue pair)

# input = ["red", "red", "red", "red", "red", "red"]
# result = 3 (3 red pairs)

#https://www.codewars.com/kata/58235a167a8cb37e1a0000db/train/python 

def number_of_pairs(gloves):
    s = set()
    r = 0 
    for i in gloves:
        if i in s:
            r +=1 
            s.remove(i)
        else:
            s.add(i)
    return r 

gloves = ["red", "red", "red", "red", "red", "red"]

print(number_of_pairs(gloves))


# Find Screen https://www.codewars.com/kata/5bbd279c8f8bbd5ee500000f/train/python 
#Given an integer width and a string ratio written as WIDTH:HEIGHT, output the screen dimensions as a string written as WIDTHxHEIGHT.
#test.assert_equals(find_screen_height(1024, "4:3"), "1024x768")
#test.assert_equals(find_screen_height(1280, "16:9"), "1280x720")
# the math is 1024 * 3/4 for first one so don't over think that part

def find_screen_height(width, ratio): 
    nums = list(map(int,ratio.split(':')))
    height = int(width * nums[1]/nums[0])
    return f'{width}x{height}'

print(find_screen_height(1024, "4:3"))