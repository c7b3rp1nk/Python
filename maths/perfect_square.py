import math
from typing import Union


def perfect_square(num: int) -> bool:
    """
    Check if a number is a perfect square.
    
    :param num: Number to check
    :return: True if num is a perfect square, False otherwise

    >>> perfect_square(9)
    True
    >>> perfect_square(16)
    True
    >>> perfect_square(1)
    True
    >>> perfect_square(0)
    True
    >>> perfect_square(10)
    False
    >>> perfect_square(-4)
    False
    >>> perfect_square(4.0)
    False
    """
    if not isinstance(num, int) or num < 0:
        return False
    root = math.isqrt(num)
    return root * root == num


def perfect_square_binary_search(n: int) -> bool:
    """
    Check if a number is a perfect square using binary search.
    Time complexity: O(log(n))
    Space complexity: O(1)

    :param n: Number to check
    :return: True if n is a perfect square, False otherwise

    >>> perfect_square_binary_search(9)
    True
    >>> perfect_square_binary_search(16)
    True
    >>> perfect_square_binary_search(1)
    True
    >>> perfect_square_binary_search(0)
    True
    >>> perfect_square_binary_search(10)
    False
    >>> perfect_square_binary_search(-1)
    False
    >>> perfect_square_binary_search(1.1)
    False
    >>> perfect_square_binary_search("a")
    False
    >>> perfect_square_binary_search(None)
    False
    """
    if not isinstance(n, int) or n < 0:
        return False

    left, right = 0, n
    while left <= right:
        mid = (left + right) // 2
        square = mid * mid
        if square == n:
            return True
        elif square > n:
            right = mid - 1
        else:
            left = mid + 1
    return False


if __name__ == "__main__":
    import doctest
    doctest.testmod()
