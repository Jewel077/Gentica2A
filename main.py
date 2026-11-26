"""Assessment 3.7: Sorting Algorithms
Sorts the unique letters of a full name using Insertion Sort."""

FULL_NAME = "JEWEL FAYE GENTICA"


def build_unsorted_array(name):
    """Keep letters only (spaces/symbols excluded) and discard duplicates."""
    unsorted = []
    for ch in name.upper():
        if ch.isalpha() and ch not in unsorted:
            unsorted.append(ch)
    return unsorted


def insertion_sort(arr):
    """Return a sorted copy of arr (ascending, A to Z) using Insertion Sort."""
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


if __name__ == "__main__":
    unsorted_array = build_unsorted_array(FULL_NAME)
    sorted_array = insertion_sort(unsorted_array)
    print("Full name:", FULL_NAME)
    print("Unsorted :", unsorted_array)
    print("Sorted   :", sorted_array)