class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        temp = []
        for n in nums: 
            #if value is found in list, go to next iteration
            if n == val:
                continue
            #add non matching values
            temp.append(n)
            
        for i in range(len(temp)):
            nums[i] = temp[i]
        
        return len(temp)