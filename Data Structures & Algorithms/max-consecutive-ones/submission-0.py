class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        counter = 0
        best = 0
        #input: nums=[1,1,0,1,1,1]
        #iter1: counter = 1
        #iter2: counter = 2
        #iter3
        for i in range(len(nums)): 
            if nums[i] == 1:
                counter+=1
                best = max(best, counter)
            else:
                counter = 0


        return best
