class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # Pointer k tracks the write position for valid elements.
        # The first two elements are always valid since each element can appear at most twice.
        k = 2
        
        for i in range(2, len(nums)):
            # Because nums is sorted, if the current element is different from
            # the element two positions back in our valid section, it hasn't
            # appeared twice yet.
            if nums[i] != nums[k - 2]:
                nums[k] = nums[i]
                k += 1
                
        # If len(nums) < 2, the loop doesn't run, so return min(len(nums), k)
        return min(len(nums), k)
