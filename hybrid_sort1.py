

import math
#import random

def hybrid_sort1(nums: list[int]) -> None:
    n = len(nums)
    threshold = int(math.pow(n, 0.25))  # n^0.25

    def insertion_sort(start: int, end: int) -> None:
        for i in range(start + 1, end + 1):
            key = nums[i]
            j = i - 1
            while j >= start and nums[j] > key:
                nums[j + 1] = nums[j]
                j -= 1
            nums[j + 1] = key

        print("enter_insertion")

    def merge(start: int, mid: int, end: int) -> None:
        left = nums[start:mid + 1]
        right = nums[mid + 1:end + 1]
        i = j = 0
        k = start

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                nums[k] = left[i]
                i += 1
            else:
                nums[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            nums[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            nums[k] = right[j]
            j += 1
            k += 1

        print("enter_merge")

    def hybrid_recursive(start: int, end: int) -> None:
        if end - start + 1 <= threshold:
            insertion_sort(start, end)
        else:
            mid = (start + end) // 2
            hybrid_recursive(start, mid)
            hybrid_recursive(mid + 1, end)
            merge(start, mid, end)

    hybrid_recursive(0, n - 1)



# # 테스트 코드

# def test_sort(test_case: list[int], case_name: str) -> None:
#     print(f"\nTesting {case_name}:")
#     print(f"Before: {test_case}")
#     hybrid_sort1(test_case)
#     print(f"After:  {test_case}")
#     print(f"Sorted: {sorted(test_case) == test_case}")

# if __name__ == "__main__":
#      # 1. 빈 리스트
#     test_sort([], "Empty list")

#     # 2. 단일 요소 리스트
#     test_sort([1], "Single element list")

#     # 3. 이미 정렬된 리스트
#     test_sort([1, 2, 3, 4, 5], "Already sorted list")

#     # 4. 역순으로 정렬된 리스트
#     test_sort([5, 4, 3, 2, 1], "Reverse sorted list")

#     # 5. 모든 요소가 동일한 리스트
#     test_sort([3, 3, 3, 3, 3], "All elements are the same")

#     # 6. 음수를 포함한 리스트
#     test_sort([-3, 5, -1, 0, 2], "List with negative numbers")

#     # 7. 중복 요소가 있는 리스트
#     test_sort([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5], "List with duplicate elements")

#     # 8. 매우 큰 숫자와 매우 작은 숫자가 혼합된 리스트
#     test_sort([1000000, -1000000, 0, 1, -1], "List with very large and very small numbers")

#     # 9. 홀수 개의 요소를 가진 리스트
#     test_sort([4, 2, 7, 1, 3], "List with odd number of elements")

#     # 10. 짝수 개의 요소를 가진 리스트
#     test_sort([4, 2, 7, 1, 3, 5], "List with even number of elements")

#     # 11. 2의 거듭제곱이 아닌 길이의 리스트
#     test_sort([9, 4, 7, 2, 1, 5, 3], "List with non-power-of-2 length")

#     # 12. 매우 큰 리스트 (성능 테스트 및 재귀 깊이 확인을 위해)
#     large_list = random.sample(range(-10000, 10000), 1000)
#     test_sort(large_list, "Large list (1000 elements)")