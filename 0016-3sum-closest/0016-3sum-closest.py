class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()
        closest_sum = nums[0] + nums[1] + nums[2]
        for k in range(len(nums) - 2):
            i = k + 1
            j = len(nums) - 1
            while i < j:
                total = nums[k] + nums[i] + nums[j]
                # Update closest sum
                if abs(total - target) < abs(closest_sum - target):
                    closest_sum = total
                # Exact match
                if total == target:
                    return total
                elif total < target:
                    i += 1
                else:
                    j -= 1
        return closest_sum
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        