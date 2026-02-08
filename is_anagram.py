def is_anagram(string1, string2):
    if len(string1) != len(string2):
        return False

    char_map = {}

    for char in string1:
        if char in char_map:
            char_map[char] += 1
        else:
            char_map[char] = 1

    for char in string2:
        if char in char_map:
            char_map[char] -= 1

    for value in char_map.values():
        if value != 0:
            return False
    return True


def main():
    string1 = "anagram"
    string2 = "naagram"
    result = is_anagram(string1, string2)
    print(f"the result of is_anagram of '{string1}' and '{string2}' is: {result}")


if __name__ == "__main__":
    main()
