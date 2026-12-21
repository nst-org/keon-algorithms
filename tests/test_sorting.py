import unittest

from algorithms.sorting import (
    bitonic_sort,
    bogo_sort,
    bubble_sort,
    bucket_sort,
    cocktail_shaker_sort,
    comb_sort,
    counting_sort,
    cycle_sort,
    exchange_sort,
    gnome_sort,
    insertion_sort,
    max_heap_sort,
    merge_sort,
    min_heap_sort,
    pancake_sort,
    pigeonhole_sort,
    quick_sort,
    radix_sort,
    selection_sort,
    shell_sort,
)


def is_sorted(array):
    """
    Helper function to check if the given array is sorted.
    :param array: Array to check if sorted
    :return: True if sorted in ascending order, else False
    """
    return all(array[i] <= array[i + 1] for i in range(len(array) - 1))


class TestSuite(unittest.TestCase):
    def _assert_sorts(self, sort_fn, array):
        expected = sorted(array)
        self.assertEqual(sort_fn(list(array)), expected)

    def test_bogo_sort(self):
        self._assert_sorts(bogo_sort, [1, 23, 5])

    def test_bitonic_sort(self):
        self._assert_sorts(bitonic_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_bubble_sort(self):
        self._assert_sorts(bubble_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_comb_sort(self):
        self._assert_sorts(comb_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_counting_sort(self):
        self._assert_sorts(counting_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_cycle_sort(self):
        self._assert_sorts(cycle_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_exchange_sort(self):
        self._assert_sorts(exchange_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_heap_sort(self):
        self._assert_sorts(max_heap_sort, [1, 3, 2, 5, 65, 23, 57, 1232])
        self._assert_sorts(min_heap_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_insertion_sort(self):
        self._assert_sorts(insertion_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_merge_sort(self):
        self._assert_sorts(merge_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_pancake_sort(self):
        self._assert_sorts(pancake_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_pigeonhole_sort(self):
        self._assert_sorts(pigeonhole_sort, [1, 5, 65, 23, 57, 1232])

    def test_quick_sort(self):
        self._assert_sorts(quick_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_selection_sort(self):
        self._assert_sorts(selection_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_bucket_sort(self):
        self._assert_sorts(bucket_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_shell_sort(self):
        self._assert_sorts(shell_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_radix_sort(self):
        self._assert_sorts(radix_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_gnome_sort(self):
        self._assert_sorts(gnome_sort, [1, 3, 2, 5, 65, 23, 57, 1232])

    def test_cocktail_shaker_sort(self):
        self._assert_sorts(cocktail_shaker_sort, [1, 3, 2, 5, 65, 23, 57, 1232])


if __name__ == "__main__":
    unittest.main()
