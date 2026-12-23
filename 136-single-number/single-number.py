class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        mp = {}

        for n in nums:
            if n not in mp:
                mp[n] = 1       # first time: value = 1
            else:
                mp[n] += 1      # repeated: increase by 1

        for key in mp:
            if mp[key] == 1:
                return key
