class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        Duplicate_getter = set()
        for num in nums:
            if num in Duplicate_getter:
                return True
            Duplicate_getter.add(num)
        return False
