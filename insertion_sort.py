
#import random

def insertion_sort(nums: list[int]):
    # 리스트의 두 번째 요소부터 시작
    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1
        
        # key보다 큰 요소들을 오른쪽으로 이동
        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1
        
        # 적절한 위치에 key 삽입
        nums[j + 1] = key



# # 테스트 코드

# def test_sort(test_case: list[int], case_name: str) -> None:
#     print(f"\nTesting {case_name}:")
#     print(f"Before: {test_case}")
#     insertion_sort(test_case)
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