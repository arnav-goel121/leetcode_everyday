# [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/)

| My difficulty | LeetCode | Revise on | Solved | Revised |
| --- | --- | --- | --- | --- |
| ★★☆☆☆ Easy | Easy | 2027-01-14 | 1×, last 2026-12-31 | 0× |

**Topics:** Array, Two Pointers

## Problem

<!-- statement:start -->

<p>Given an integer array <code>nums</code>, move all <code>0</code>&#39;s to the end of it while maintaining the relative order of the non-zero elements.</p>
<p><strong>Note</strong> that you must do this in-place without making a copy of the array.</p>
<p><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> nums = [0,1,0,3,12]
<strong>Output:</strong> [1,3,12,0,0]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> nums = [0]
<strong>Output:</strong> [0]
</pre>

<p><strong>Constraints:</strong></p>
<ul>
<li><code>1 &lt;= nums.length &lt;= 10<sup>4</sup></code></li>
<li><code>-2<sup>31</sup> &lt;= nums[i] &lt;= 2<sup>31</sup> - 1</code></li>
</ul>
<strong>Follow up:</strong> Could you minimize the total number of operations done?

<!-- statement:end -->

## My note

<details>
<summary>Show note (try to recall it first)</summary>

was not able to interpret the two pointer approach initially used another array but the space was not optimized

</details>

## Solution

- [solution.cpp](solution.cpp)
