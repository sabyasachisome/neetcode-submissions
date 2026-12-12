class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        num_map={}
        max_freq= float("-inf")
        for num in nums:
            num_map[num]= 1+ num_map.get(num,0)
            if max_freq<num_map[num]:
                res= num
                max_freq= num_map[num]
        return res