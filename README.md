# 滑动窗口算法合集

这个合集包含了多个使用滑动窗口算法解决的实际问题。滑动窗口是一种高效的算法技巧，特别适用于处理数组/字符串的子数组/子串问题。

## 问题列表

### 1. [定长子串中元音的最大数目](https://leetcode.cn/problems/maximum-number-of-vowels-in-a-substring-of-given-length/description/)

**解法思路**：
- 使用固定大小为k的滑动窗口
- 维护窗口内元音字母的计数
- 窗口滑动时，移出左侧字符的计数并移入右侧字符的计数
- 记录窗口滑动过程中的最大元音计数
### 2. [子数组最大平均数 I](https://leetcode.cn/problems/maximum-average-subarray-i/description/)

**解法思路**：
- 维护一个固定大小为k的滑动窗口
- 计算窗口内元素的和
- 窗口滑动时，减去左侧移出元素，加上右侧移入元素
- 记录窗口滑动过程中的最大和，最后除以k得到最大平均数
### 3. [大小为 K 且平均值大于等于阈值的子数组数目](https://leetcode.cn/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/description/)

**解法思路**：
- 使用固定大小为k的滑动窗口
- 计算窗口内元素的和
- 当窗口平均值 ≥ 阈值时，计数加1
- 窗口滑动时更新和并检查新的平均值
### 4. [半径为 k 的子数组平均值](https://leetcode.cn/problems/k-radius-subarray-averages/)

**解法思路**：
- 计算以每个元素为中心，半径为k的子数组的平均值
- 使用滑动窗口计算连续子数组的和
- 窗口大小为2k+1
- 处理边界情况（无法形成完整窗口的位置）
### 5. [得到 K 个黑块的最少涂色次数](https://leetcode.cn/problems/minimum-recolors-to-get-k-consecutive-black-blocks/)

**解法思路**：
- 寻找长度为k的窗口中'B'最多的子串
- 需要涂色的次数 = k - 窗口内'B'的数量
- 使用滑动窗口维护窗口内'B'的计数
- 记录最小的涂色次数
### 6. [长度为 K 子数组中的最大和](https://leetcode.cn/problems/maximum-sum-of-distinct-subarrays-with-length-k/description/)

**解法思路**：
- 使用固定大小为k的滑动窗口
- 维护窗口内元素的哈希表计数
- 确保窗口内元素唯一
- 记录满足条件窗口的最大和
### 7. [可获得的最大点数](https://leetcode.cn/problems/maximum-points-you-can-obtain-from-cards/description/)

**解法思路**：
- 转换为寻找中间连续n-k个元素的最小和
- 使用滑动窗口计算所有可能的n-k连续子数组的和
- 总点数 = 总和 - 最小中间和
- 记录滑动过程中的最小和
