

import math
#import random

def shell_sort2(nums: list[int]) -> None:
    n = len(nums)

    if n <= 1:
        return
    
    # 간격 시퀀스 생성
    gaps = []
    
    # 첫 번째 부분: 2^n + 1 시퀀스
    k = 0
    while True:
        gap = 2**k + 1
        if gap < n:
            gaps.append(gap)
            k += 1
        else:
            break
    
    # 두 번째 부분: 2k + 1 시퀀스 (k는 log n부터 1까지)
    k = int(math.log2(n))
    while k > 0:
        gap = 2*k + 1
        if gap not in gaps:
            gaps.append(gap)
        k -= 1
    
    # 마지막으로 1 추가 (이미 포함되어 있지 않다면)
    if 1 not in gaps:
        gaps.append(1)
    
    # 간격을 큰 것부터 작은 순으로 정렬
    gaps.sort(reverse=True)
    
    # Shell Sort 실행
    for gap in gaps:
        for i in range(gap, n):
            temp = nums[i]
            j = i
            while j >= gap and nums[j - gap] > temp:
                nums[j] = nums[j - gap]
                j -= gap
            nums[j] = temp



# # 테스트 코드

# def test_sort(test_case: list[int], case_name: str) -> None:
#     print(f"\nTesting {case_name}:")
#     print(f"Before: {test_case}")
#     shell_sort2(test_case)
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