def twoSumSorted(self, numbers, target):
        left,right=0,len(numbers)-1
        while left<right:
            currentSum=numbers[left]+numbers[right]
            if currentSum < target:
                left+=1
            elif currentSum > target:
                right-=1
            else:
                return [left+1,right+1]
        return []
''''
Parameters: numbers is a list of integers sorted in ascending order, target is an integer
Why Two Pointer?: since array is sorted, we can use two pointer to solve this without extra space(O(1)) and in linear time (O(N))
'''