class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        pairs = [nums[i] + nums[i+1] for i in range(len(nums) - 1)]
        # print(pairs)
        count = 0

        while any(nums[i] > nums[i + 1] for i in range(len(nums) - 1)):
            pairs = [nums[i] + nums[i+1] for i in range(len(nums) - 1)]
            min_pair = pairs[0]
            min_pair_pos = 0
            for i in range(1, len(pairs)):
                if min_pair > pairs[i]:
                    min_pair = pairs[i]
                    min_pair_pos = i
            
            # print(min_pair_pos)
            # print(nums)
            if min_pair_pos + 2 < len(nums):
                nums = nums[:min_pair_pos] + [nums[min_pair_pos] + nums[min_pair_pos + 1]] + nums[min_pair_pos + 2:]
            else:
                nums = nums[:min_pair_pos] + [nums[min_pair_pos] + nums[min_pair_pos + 1]]
            count += 1

        return count