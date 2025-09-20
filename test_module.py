import unittest
import mean_var_std


class UnitTests(unittest.TestCase):
    def test_calculate(self):
        actual = mean_var_std.calculate([2,6,2,8,4,0,1,5,7])
        expected = {
            'mean': [[3.6666666666666665, 5.0, 3.0],
                     [3.3333333333333335, 4.0, 4.333333333333333],
                     3.888888888888889],
            'variance': [[9.555555555555555, 0.6666666666666666, 8.666666666666666],
                         [6.222222222222221, 10.666666666666666, 6.222222222222221],
                         6.987654320987654],
            'standard deviation': [[3.0912061651652345, 0.816496580927726,
                                    2.943920288775949],
                                   [2.494438257849294, 3.265986323710904,
                                    2.494438257849294],
                                   2.644083299320584],
            'max': [[8, 6, 7],
                    [6, 8, 7],
                    8],
            'min': [[1, 4, 0],
                    [2, 0, 1],
                    0],
            'sum': [[11, 15, 9],
                    [10, 12, 13],
                    35]}
        self.assertAlmostEqual(actual['mean'][0][0], expected['mean'][0][0], places=10, msg="Mean test failed")
        self.assertAlmostEqual(actual['variance'][2], expected['variance'][2], places=10, msg="Variance test failed")
        self.assertEqual(actual['max'], expected['max'], "Max test failed")
        self.assertEqual(actual['min'], expected['min'], "Min test failed")
        self.assertEqual(actual['sum'], expected['sum'], "Sum test failed")

    


if __name__ == "__main__":
    unittest.main()
