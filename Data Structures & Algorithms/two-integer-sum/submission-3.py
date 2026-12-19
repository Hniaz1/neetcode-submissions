class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        oldMap = {} #empty hashmap
        for i, n in enumerate(nums): #enum allows us to map idx to i val
            diff = target - n
            if diff in oldMap:
                return [oldMap[diff], i]
            oldMap[n] = i
        return []  #returns False/none if diff not found 
