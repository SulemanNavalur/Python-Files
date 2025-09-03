import unittest 
import stats 


class StatsTest(unittest.TestCase):
    def setUp(self):
        self.items = [10,20,30]

    def testMean(self):
        self.assertEqual(stats.mean(self.items),20)
        self.items.append(40)
        self.assertEqual(stats.mean(self.items),25)

    def testMedian(self):
        self.assertEqual(stats.median(self.items),20)
        self.items.append(40)
        self.assertEqual(stats.median(self.items),25)


unittest.main()