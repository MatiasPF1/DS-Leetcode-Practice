def groupAnagrams(self, strs):
        dicti={}
        for i in strs:
            SortedString=''.join(sorted(i))
            if SortedString not in dicti:
                dicti[SortedString]=[]
            dicti[SortedString].append(i)
        return (dicti.values())
'''
Parameters: strs is a list of strings

1- We will iterate throught every string in the list 
     2-For each string, we will assign them to a temporary varaible that will sort the letters and join them back to a single string 
     3-Base Case: the sorted string is not in dictionary, the it will create a key with an empty list ans appeande this value to that list
     4-Loop Case: the sorted string will search if already inside the dictionary,if so , will appeande to the list with the same key 
     ----> this ensures anagrams are grouped with each other 

5-Return the values of the dictionary 

Runtime: O(N*KlogK) N is the number of strings in the list, K is the maximum length of a string in the list

'''