"""Sample module with intentional off-by-one error for testing."""


def get_middle_elements(items):
    """Return elements from index 1 to len(items)-2 (middle elements).

    Bug: range should be range(1, len(items)-1) to exclude first and last,
    but uses len(items) which goes one too far.
    """
    result = []
    for i in range(1, len(items)):  # BUG: off-by-one, includes last element
        result.append(items[i])
    return result


def find_duplicates(lst):
    """Find duplicate elements in a list.

    Bug: iterates to len(lst) instead of len(lst)-1,
    causing index out of range on the inner loop.
    """
    duplicates = []
    for i in range(0, len(lst)):  # BUG: should be len(lst) - 1
        for j in range(i + 1, len(lst)):
            if lst[i] == lst[j] and lst[i] not in duplicates:
                duplicates.append(lst[i])
    return duplicates


if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    print("Middle elements:", get_middle_elements(data))
    print("Duplicates:", find_duplicates([1, 2, 3, 2, 4, 3]))
