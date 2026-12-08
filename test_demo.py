import math
import unittest
from demo import center, increments, permutation_test, synthetic_prices

class ValidationTests(unittest.TestCase):
    def test_centering(self):
        self.assertAlmostEqual(sum(center([1., 2., 3.])), 0)

    def test_price_change(self):
        self.assertAlmostEqual(increments([1., 2., 4.])[1], math.log(2))

    def test_reproducible_and_valid(self):
        returns = increments(synthetic_prices(41))
        a = permutation_test(returns, 149, 41)
        self.assertEqual(a, permutation_test(returns,149,41))
        self.assertTrue(1/150 <= a["two_sided_p_value"] <= 1)

    def test_known_serial_dependence(self):
        result = permutation_test([-.1,.1]*40, 499, 41)
        self.assertLess(result["two_sided_p_value"], .01)

    def test_invalid(self):
        for values, trials in [([1,1,1],2),([1,2,3],0)]:
            with self.assertRaises(ValueError):
                permutation_test(values,trials)
