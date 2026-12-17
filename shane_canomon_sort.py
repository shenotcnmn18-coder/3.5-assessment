def bubble_sort(arr):
    """Sorts a list in ascending order using Bubble Sort."""
    sorted_arr = arr.copy()
    n = len(sorted_arr)
    for i in range(n - 1):
        swapped = False
        for j in range(0, n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True
        if not swapped:
            break
    return sorted_arr


def build_unique_letter_array(full_name):
    """Extracts letters (excluding spaces/symbols) and discards duplicates."""
    unsorted_letters = []
    seen = set()

    for char in full_name:
        if char.isalpha():  # Excludes spaces, numbers, and symbols
            letter = char.lower()
            if letter not in seen:
                seen.add(letter)
                unsorted_letters.append(letter)

    return unsorted_letters


if __name__ == "__main__":
    full_name = "Shane Canomon"

    unsorted_array = build_unique_letter_array(full_name)
    sorted_array = bubble_sort(unsorted_array)

    print("Full Name:      ", full_name)
    print("Unsorted Array: ", unsorted_array)
    print("Sorted Array:   ", sorted_array)