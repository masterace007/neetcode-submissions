class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        nums.sort()

        for i in range(len(nums)-2):
            j = i + 1
            k = len(nums)-1
            while j < k:
                if nums[j] + nums[k] + nums[i] == 0:
                    temp = list()
                    temp.append(nums[i])
                    temp.append(nums[j])
                    temp.append(nums[k])
                    ans.add(tuple(temp))
                    j += 1
                elif nums[j] + nums[k] + nums[i] > 0:
                    k -= 1
                else:
                    j += 1
        ans_ans = list(ans)
        return ans_ans
            
