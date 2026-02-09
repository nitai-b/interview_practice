# Your Goal:
# Identify the indices of the two numbers that add up to the target.
# Rule 1: You must handle the "Dirty Data" (convert strings to floats, skip None).
# Rule 2: You must solve it using the Dictionary method to keep it fast.
# Rule 3: If no pair is found, return an empty list.

def find_bonus_pair(list_of_data, target):
    seen = {}

    for i, element in enumerate(list_of_data):
        if element == None:
            print(f"DEBUG: element: {element} is not a valid number, skipping")
            continue

        try:
            element = float(element)
        except Exception as e:
            print(f"DEBUG: element: {element} at index: {i} is not a valid number, skipping")
            continue

        seen[element] = i

        needed = target - element
        if needed in seen:
            return [seen[needed], i]

    return []


def main():
    # Example: Finding two numbers that add up to 511.0
    target_value = 511.0
    data = [120.50, 300.75, "90.00", 210.25, 450.00, None]

    print(f"Searching for pair that adds to: {target_value}")
    result = find_bonus_pair(data, target_value)

    print("-" * 20)
    print(f"Resulting Indices: {result}")

if __name__ == "__main__":
    main()
