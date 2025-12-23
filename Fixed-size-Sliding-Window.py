class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowel = set('aeiou')
        cnt = 0
        max_cnt = 0
        for i, c in enumerate(s):
            if c in vowel:
                cnt += 1
            max_cnt = max(max_cnt, cnt)
            if i - k + 1 < 0:
                continue
            if s[i - k + 1] in vowel:
                cnt -= 1
        return max_cnt
# https://leetcode.cn/problems/maximum-number-of-vowels-in-a-substring-of-given-length/description/
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        s = 0
        max_s = -inf
        left = 0
        for i, x in enumerate(nums):
            s += x
            if i >= k:
                s -= nums[left]
                left += 1
            if i - k + 1 >= 0:
                max_s = max(s, max_s) 
        return max_s / k
# https://leetcode.cn/problems/maximum-average-subarray-i/description/
class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        s = 0
        cnt = 0
        ans = -inf
        for i, x in enumerate(arr):
            s += x
            if i - k + 1 < 0:
                continue
            if s // k >= threshold:
                cnt += 1
            ans = max(cnt, ans)
            s -= arr[i - k + 1]
        return ans
# https://leetcode.cn/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/description/
class Solution:
    def getAverages(self, nums: List[int], k: int) -> List[int]:
        avgs = [-1] * len(nums)
        s = 0
        for i, x in enumerate(nums):
            s += x
            if i - 2 * k < 0:
                continue
            avgs[i - k] = s // (2 * k + 1)
            s -= nums[i - 2 * k]
        return avgs
# https://leetcode.cn/problems/k-radius-subarray-averages/
class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        left = 0
        cnt = 0
        min_cnt = inf
        for i, x in enumerate(blocks):
            cnt += int(x == 'W')
            if i >= k:
                cnt -= int(blocks[left] == 'W')
                left += 1
            if i >= k - 1:
                min_cnt = min(cnt, min_cnt)
        return min_cnt
# https://leetcode.cn/problems/minimum-recolors-to-get-k-consecutive-black-blocks/
class Solution:
    def maxSum(self, nums: List[int], m: int, k: int) -> int:
        ans = s = 0
        cnt = defaultdict(int)
        for i, x in enumerate(nums):
            s += x
            cnt[x] += 1
            left = i - k + 1
            if left < 0:
                continue
            if len(cnt) >= m:
                ans = max(s, ans)
            s -= nums[left]
            cnt[nums[left]] -= 1
            if cnt[nums[left]] == 0:
                del cnt[nums[left]]
        return ans
# https://leetcode.cn/problems/maximum-sum-of-distinct-subarrays-with-length-k/description/
class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        ans = s = 0
        cnt = defaultdict(int)
        for i, x in enumerate(nums):
            s += x
            cnt[x] += 1
            left = i - k + 1
            if left < 0:
                continue
            if len(cnt) == k:
                ans = max(s, ans)
            s -= nums[left]
            cnt[nums[left]] -= 1
            if cnt[nums[left]] == 0:
                del cnt[nums[left]]
        return ans
# https://leetcode.cn/problems/maximum-sum-of-distinct-subarrays-with-length-k/description/
class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        n = len(cardPoints)
        m = n - k
        min_s = s = sum(cardPoints[:m])
        for in_, out in zip(cardPoints[m:], cardPoints):
            s += in_ - out
            min_s = min(s, min_s)
        return sum(cardPoints) - min_s
# https://leetcode.cn/problems/maximum-points-you-can-obtain-from-cards/description/















        
            













            
        