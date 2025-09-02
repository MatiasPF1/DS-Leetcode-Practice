def twoSum(self, nums, target):
        dicti={}
        for index,value in enumerate(nums):
            needed=target-value
            if needed not in dicti:
                dicti[value]=index
            else:
                return [dicti[needed],index]
        return []
'''
1-typical Start solution Stating a Dictionary
2-Index and value will take from enumerat this same values from nums in a loop 
    3- target = value1 + needed ---> needed = target - value 
    4- if needed is not in dicti, then store it and continue the loop 
       if found , then pass the value as a key for the dicti, returning that index and the current index on the loop

Runtime: O(N)
Compxlexity: O(N)
'''
        