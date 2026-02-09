def two_sum_no_dict(nums, target):
    nums = sorted(nums)
    low = 0
    high = len(nums) - 1

    while low <= high:
        sum = nums[low] + nums[high]
        if sum == target:
            return [low, high]
        if sum < target:
            low += 1
        if sum > target:
            high -= 1

    return []

def main():
    test_nums = [15, 2, 7, 11]
    test_target = 9

    print(f"--- Starting Two Sum (Sorted Pointers) ---")
    print(f"Input: {test_nums} | Target: {test_target}")

    result = two_sum_no_dict(test_nums, test_target)

    if result:
        print(f"\nSUCCESS: Found target at sorted indices {result}")
    else:
        print(f"\nFAILED: No pair found.")

if __name__ == "__main__":
    main()
