#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速排序算法实现
包含基本版本、优化版本和测试代码
"""

import random
import time
import sys
from typing import List


def quicksort_basic(arr: List[int]) -> List[int]:
    """
    基本版本的快速排序算法
    
    Args:
        arr: 待排序的整数列表
        
    Returns:
        排序后的列表
    """
    if len(arr) <= 1:
        return arr
    
    # 选择中间元素作为基准
    pivot = arr[len(arr) // 2]
    
    # 分割数组
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    # 递归排序并合并
    return quicksort_basic(left) + middle + quicksort_basic(right)


def quicksort_inplace(arr: List[int], low: int = 0, high: int = None) -> None:
    """
    原地快速排序算法（更节省内存）
    使用迭代方式避免递归深度问题
    
    Args:
        arr: 待排序的整数列表
        low: 起始索引
        high: 结束索引
    """
    if high is None:
        high = len(arr) - 1
    
    # 使用栈来模拟递归，避免递归深度问题
    stack = [(low, high)]
    
    while stack:
        low, high = stack.pop()
        
        if low < high:
            # 使用三数取中法选择基准，避免最坏情况
            pivot_index = partition_median_of_three(arr, low, high)
            
            # 将子问题压入栈中
            stack.append((low, pivot_index - 1))
            stack.append((pivot_index + 1, high))


def partition_median_of_three(arr: List[int], low: int, high: int) -> int:
    """
    使用三数取中法的分区函数
    
    Args:
        arr: 数组
        low: 起始索引
        high: 结束索引
        
    Returns:
        基准元素的最终位置
    """
    # 三数取中法选择基准
    mid = (low + high) // 2
    
    # 排序 arr[low], arr[mid], arr[high]
    if arr[mid] < arr[low]:
        arr[low], arr[mid] = arr[mid], arr[low]
    if arr[high] < arr[low]:
        arr[low], arr[high] = arr[high], arr[low]
    if arr[high] < arr[mid]:
        arr[mid], arr[high] = arr[high], arr[mid]
    
    # 将中位数放到最后作为基准
    arr[mid], arr[high] = arr[high], arr[mid]
    
    return partition(arr, low, high)


def partition(arr: List[int], low: int, high: int) -> int:
    """
    分区函数，将数组分为小于和大于基准元素的两部分
    
    Args:
        arr: 数组
        low: 起始索引
        high: 结束索引
        
    Returns:
        基准元素的最终位置
    """
    # 选择最后一个元素作为基准
    pivot = arr[high]
    
    # 小于基准元素的最后一个位置
    i = low - 1
    
    for j in range(low, high):
        # 如果当前元素小于或等于基准元素
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    # 将基准元素放到正确位置
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort_random_pivot(arr: List[int], low: int = 0, high: int = None) -> None:
    """
    使用随机基准的快速排序（避免最坏情况）
    使用迭代版本避免递归深度问题
    
    Args:
        arr: 待排序的整数列表
        low: 起始索引
        high: 结束索引
    """
    if high is None:
        high = len(arr) - 1
    
    # 使用栈来模拟递归
    stack = [(low, high)]
    
    while stack:
        low, high = stack.pop()
        
        if low < high:
            # 随机选择基准元素
            random_index = random.randint(low, high)
            arr[random_index], arr[high] = arr[high], arr[random_index]
            
            # 分区操作
            pivot_index = partition(arr, low, high)
            
            # 将子问题压入栈中
            stack.append((low, pivot_index - 1))
            stack.append((pivot_index + 1, high))


def quicksort_three_way(arr: List[int], low: int = 0, high: int = None) -> None:
    """
    三路快速排序（适合有大量重复元素的情况）
    使用迭代版本避免递归深度问题
    
    Args:
        arr: 待排序的整数列表
        low: 起始索引
        high: 结束索引
    """
    if high is None:
        high = len(arr) - 1
    
    # 使用栈来模拟递归
    stack = [(low, high)]
    
    while stack:
        low, high = stack.pop()
        
        if low < high:
            lt, gt = three_way_partition(arr, low, high)
            # 将子问题压入栈中
            stack.append((low, lt - 1))
            stack.append((gt + 1, high))


def three_way_partition(arr: List[int], low: int, high: int) -> tuple:
    """
    三路分区函数
    
    Args:
        arr: 数组
        low: 起始索引
        high: 结束索引
        
    Returns:
        (lt, gt) 其中 arr[low:lt] < pivot, arr[lt:gt+1] == pivot, arr[gt+1:high+1] > pivot
    """
    pivot = arr[low]
    lt = low  # arr[low:lt] < pivot
    i = low + 1  # arr[lt:i] == pivot
    gt = high  # arr[gt+1:high+1] > pivot
    
    while i <= gt:
        if arr[i] < pivot:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i += 1
        elif arr[i] > pivot:
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1
        else:
            i += 1
    
    return lt, gt


def insertion_sort(arr: List[int], low: int, high: int) -> None:
    """
    插入排序，用于小数组的优化
    
    Args:
        arr: 数组
        low: 起始索引
        high: 结束索引
    """
    for i in range(low + 1, high + 1):
        key = arr[i]
        j = i - 1
        while j >= low and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def quicksort_optimized(arr: List[int], low: int = 0, high: int = None) -> None:
    """
    优化的快速排序算法
    - 使用迭代避免递归深度问题
    - 对小数组使用插入排序
    - 使用三数取中法选择基准
    
    Args:
        arr: 待排序的整数列表
        low: 起始索引
        high: 结束索引
    """
    if high is None:
        high = len(arr) - 1
    
    stack = [(low, high)]
    
    while stack:
        low, high = stack.pop()
        
        if low < high:
            # 对小数组使用插入排序
            if high - low < 10:
                insertion_sort(arr, low, high)
            else:
                # 使用三数取中法选择基准
                pivot_index = partition_median_of_three(arr, low, high)
                
                # 将较小的子问题先入栈（保持栈深度较小）
                if pivot_index - low < high - pivot_index:
                    stack.append((pivot_index + 1, high))
                    stack.append((low, pivot_index - 1))
                else:
                    stack.append((low, pivot_index - 1))
                    stack.append((pivot_index + 1, high))


def generate_test_data(size: int, data_type: str = "random") -> List[int]:
    """
    生成测试数据
    
    Args:
        size: 数据大小
        data_type: 数据类型 ("random", "sorted", "reverse", "duplicate")
        
    Returns:
        测试数据列表
    """
    if data_type == "random":
        return [random.randint(1, 1000) for _ in range(size)]
    elif data_type == "sorted":
        return list(range(1, size + 1))
    elif data_type == "reverse":
        return list(range(size, 0, -1))
    elif data_type == "duplicate":
        return [random.randint(1, 10) for _ in range(size)]
    else:
        raise ValueError("无效的数据类型")


def test_quicksort():
    """测试快速排序算法"""
    print("=" * 50)
    print("快速排序算法测试")
    print("=" * 50)
    
    # 测试小数据集
    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [1],
        [],
        [3, 3, 3, 3],
        [5, 4, 3, 2, 1]
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n测试用例 {i}: {test_case}")
        
        # 测试基本版本
        result_basic = quicksort_basic(test_case.copy())
        print(f"基本版本结果: {result_basic}")
        
        # 测试原地版本
        arr_inplace = test_case.copy()
        quicksort_inplace(arr_inplace)
        print(f"原地版本结果: {arr_inplace}")
        
        # 测试随机基准版本
        arr_random = test_case.copy()
        quicksort_random_pivot(arr_random)
        print(f"随机基准结果: {arr_random}")
        
        # 测试三路版本
        arr_three_way = test_case.copy()
        quicksort_three_way(arr_three_way)
        print(f"三路版本结果: {arr_three_way}")
        
        # 测试优化版本
        arr_optimized = test_case.copy()
        quicksort_optimized(arr_optimized)
        print(f"优化版本结果: {arr_optimized}")
        
        # 验证结果正确性
        expected = sorted(test_case)
        assert result_basic == expected, "基本版本结果错误"
        assert arr_inplace == expected, "原地版本结果错误"
        assert arr_random == expected, "随机基准版本结果错误"
        assert arr_three_way == expected, "三路版本结果错误"
        assert arr_optimized == expected, "优化版本结果错误"
        print("✓ 所有版本结果正确")


def performance_test():
    """性能测试"""
    print("\n" + "=" * 50)
    print("性能测试")
    print("=" * 50)
    
    sizes = [1000, 5000]  # 减少测试大小以避免超时
    data_types = ["random", "sorted", "reverse", "duplicate"]
    
    for size in sizes:
        print(f"\n数据大小: {size}")
        print("-" * 30)
        
        for data_type in data_types:
            print(f"\n数据类型: {data_type}")
            test_data = generate_test_data(size, data_type)
            
            # 测试原地快速排序
            arr = test_data.copy()
            start_time = time.time()
            quicksort_inplace(arr)
            end_time = time.time()
            print(f"原地快排: {end_time - start_time:.4f} 秒")
            
            # 测试随机基准快速排序
            arr = test_data.copy()
            start_time = time.time()
            quicksort_random_pivot(arr)
            end_time = time.time()
            print(f"随机基准: {end_time - start_time:.4f} 秒")
            
            # 测试三路快速排序
            arr = test_data.copy()
            start_time = time.time()
            quicksort_three_way(arr)
            end_time = time.time()
            print(f"三路快排: {end_time - start_time:.4f} 秒")
            
            # 测试优化快速排序
            arr = test_data.copy()
            start_time = time.time()
            quicksort_optimized(arr)
            end_time = time.time()
            print(f"优化快排: {end_time - start_time:.4f} 秒")
            
            # 对比Python内置排序
            arr = test_data.copy()
            start_time = time.time()
            arr.sort()
            end_time = time.time()
            print(f"内置排序: {end_time - start_time:.4f} 秒")


if __name__ == "__main__":
    # 增加递归限制
    sys.setrecursionlimit(2000)
    
    # 运行测试
    test_quicksort()
    
    # 运行性能测试
    performance_test()
    
    # 交互式演示
    print("\n" + "=" * 50)
    print("交互式演示")
    print("=" * 50)
    
    # 生成一个随机数组进行演示
    demo_array = generate_test_data(20, "random")
    print(f"原始数组: {demo_array}")
    
    # 使用不同算法排序
    result = quicksort_basic(demo_array.copy())
    print(f"排序结果: {result}")
    
    print("\n算法说明:")
    print("1. 基本版本: 简单易懂，但使用额外空间")
    print("2. 原地版本: 节省内存，使用迭代避免递归深度问题")
    print("3. 随机基准: 避免最坏情况，平均性能更好")
    print("4. 三路分区: 适合有大量重复元素的情况")
    print("5. 优化版本: 综合多种优化技术")
    print("\n时间复杂度:")
    print("- 平均情况: O(n log n)")
    print("- 最坏情况: O(n²)")
    print("- 最好情况: O(n log n)")
    print("空间复杂度: O(log n) (递归栈空间)")