#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单快速排序算法实现
作者：AI助手
"""

def quicksort(arr):
    """
    快速排序算法 - 简单版本
    
    参数:
        arr: 待排序的列表
        
    返回:
        排序后的新列表
    """
    # 基础情况：如果数组长度小于等于1，直接返回
    if len(arr) <= 1:
        return arr
    
    # 选择中间元素作为基准点（pivot）
    pivot = arr[len(arr) // 2]
    
    # 分割数组：小于基准的、等于基准的、大于基准的
    left = [x for x in arr if x < pivot]    # 小于基准的元素
    middle = [x for x in arr if x == pivot]  # 等于基准的元素
    right = [x for x in arr if x > pivot]   # 大于基准的元素
    
    # 递归排序左右两部分，然后合并结果
    return quicksort(left) + middle + quicksort(right)


def quicksort_inplace(arr, low=0, high=None):
    """
    原地快速排序 - 不使用额外空间
    
    参数:
        arr: 待排序的列表
        low: 起始索引
        high: 结束索引
    """
    if high is None:
        high = len(arr) - 1
    
    # 使用栈来避免递归深度问题
    stack = [(low, high)]
    
    while stack:
        low, high = stack.pop()
        
        if low < high:
            # 分区操作，返回基准的最终位置
            pivot_index = partition(arr, low, high)
            
            # 将左右子数组加入栈中继续处理
            stack.append((low, pivot_index - 1))
            stack.append((pivot_index + 1, high))


def partition(arr, low, high):
    """
    分区函数：将数组分为小于和大于基准的两部分
    
    参数:
        arr: 数组
        low: 起始索引  
        high: 结束索引
        
    返回:
        基准元素的最终位置
    """
    # 选择最后一个元素作为基准
    pivot = arr[high]
    
    # i指向小于基准元素的最后一个位置
    i = low - 1
    
    # 遍历数组，将小于等于基准的元素移到左边
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # 交换元素
    
    # 将基准元素放到正确位置
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# 使用示例
if __name__ == "__main__":
    # 测试数据
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5],
        [3, 3, 3, 3],
        [42]
    ]
    
    print("快速排序算法演示")
    print("=" * 40)
    
    for i, arr in enumerate(test_arrays, 1):
        print(f"\n测试 {i}:")
        print(f"原数组: {arr}")
        
        # 方法1：简单快速排序（返回新数组）
        sorted_arr1 = quicksort(arr.copy())
        print(f"简单版: {sorted_arr1}")
        
        # 方法2：原地快速排序（修改原数组）
        arr_copy = arr.copy()
        quicksort_inplace(arr_copy)
        print(f"原地版: {arr_copy}")
        
        # 验证结果
        expected = sorted(arr)
        assert sorted_arr1 == expected, "简单版结果错误！"
        assert arr_copy == expected, "原地版结果错误！"
        print("✓ 排序正确")
    
    print("\n" + "=" * 40)
    print("算法特点:")
    print("• 时间复杂度: 平均 O(n log n), 最坏 O(n²)")
    print("• 空间复杂度: O(log n)")
    print("• 不稳定排序")
    print("• 分治算法")
    
    print("\n工作原理:")
    print("1. 选择一个基准元素")
    print("2. 将数组分为三部分：小于基准、等于基准、大于基准")
    print("3. 递归对左右两部分进行排序")
    print("4. 合并结果")