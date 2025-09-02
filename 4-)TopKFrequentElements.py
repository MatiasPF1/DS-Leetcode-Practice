def topKFrequent(self, nums, k):
        dic1 = {}  
        dic2 = {}  
        res = []
        for n in nums:
            dic1[n] = 1 + dic1.get(n, 0)
        for number, frequency in dic1.items(): 
            if frequency not in dic2:
                dic2[frequency] = []
            dic2[frequency].append(number)
        topK = sorted(dic2.keys(), reverse=True)
        count = 0
        for freq in topK:
            for num in dic2[freq]:
                if count == k:
                    return res
                res.append(num)
                count += 1
        return res
'''
Parameters: nums list of interfers, k is an integer(TopK)

#1-Stating the Principal stuff
    -We state 2 dictionaries and a result list 


#2-Loopining thorught lists for dic1 and dic2 to end in a topK list
    -First Loop: get frequency of each number in nums and store in the first dictionary(dic1)
    -Second Loop: since theres numbers that can have the same frequency, we will loop throught the first dictionary
    and store them in lists in a second dictionary(dic2) based on Frequency as a key
    -topK will store the keys(lis based on frequency) of the second dictionary in a sorted == False(From highest to lowest manner) 


#3-Getting topK elements in a result list 
    -We will loop throught the topK list, and for each frequency we will loop throught the list of numbers that have that frequency
    -If the count is equal to k, then we return the result list 
    -If not, we append the number to the result list and increase the count by 1

    
    -Finally, we return the result list

Runtime: O(N)
Compxlexity: O(N)

'''
