def is_palindrome(string):
    low = 0
    high = len(string) - 1

    while low <= high:
        print(f"low index: {low} | high index: {high}")
        if string[low] == " ":
            low += 1
            continue

        if string[high] == " ":
            high -= 1
            continue

        if string[low].lower() == string[high].lower():
            print(string[low], string[high])
            low += 1
            high -= 1
        else:
            return 0

        if string[low] != string[high]:
            return 0

    return 1

def main():
    string = "a b ba "
    result = is_palindrome(string)
    # Using a ternary operator for a cleaner print
    status = "a Palindrome" if result else "NOT a Palindrome"
    print(f"The string '{string}' is {status}")


if __name__ == "__main__":
    main()
