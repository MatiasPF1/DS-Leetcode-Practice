def isAnagram(self, s, t):
        count = {}
        for x in s:
            count[x] = count.get(x, 0) + 1
        for x in t:
            count[x] = count.get(x, 0) - 1
        for val in count.values():
            if val != 0:
                return False
        return True


'''
Parameters: S and T are Strings 

1-State a dictionary 

2-From there , we will iterate and count the numbers of appearence of each letter in S and + 1
3-Same with T but instead we will -1 the ocurrence 

4-Now every character in the dictionary will be 0 if they are anagrams , if not , is false 
'''