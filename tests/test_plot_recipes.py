import sys
import unittest
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from plot_recipes import interval_band, forest_intervals, marginal_hexbin


class Recipes(unittest.TestCase):
    def tearDown(self):
        plt.close("all")

    def test_interval(self):
        fig, ax = plt.subplots()
        x = np.arange(4.)
        center = np.array([3., 1., np.nan, 5.])
        old = center.copy()
        line, band = interval_band(ax, x, center, center-1, center+2,
                                   color="#365d7d", label="test interval")
        fig.canvas.draw()
        np.testing.assert_equal(line.get_ydata(), old)
        np.testing.assert_equal(center, old)
        self.assertEqual(len(band.get_paths()), 2)
        with self.assertRaises(ValueError):
            interval_band(ax, x, center, center+2, center-1,
                          color="k", label="bad")

    def test_forest(self):
        fig, ax = plt.subplots()
        points, intervals = forest_intervals(ax, ["A", "B"], [2, -1], [1, -3],
                                              [5, 0], reference=0, color="k")
        fig.canvas.draw()
        np.testing.assert_equal(points.get_xdata(), [2, -1])
        np.testing.assert_equal(intervals.get_segments()[0][:, 0], [1, 5])
        self.assertEqual(ax.get_yticklabels()[0].get_text(), "A")
        with self.assertRaises(ValueError):
            forest_intervals(ax, ["A"], [1], [4], [3], reference=0, color="k")

    def test_hexbin(self):
        fig, (main, top, right) = plt.subplots(1, 3)
        x, y = np.array([.1, .2, .4, .9]), np.array([.2, .3, .5, .8])
        h = marginal_hexbin(main, top, right, x, y, xbins=[0,.5,1],
                           ybins=[0,.5,1], gridsize=8, cmap="Blues", color="k")
        fig.canvas.draw()
        self.assertEqual(h.get_array().sum(), 4)
        self.assertEqual(sum(p.get_height() for p in top.patches), 4)
        self.assertEqual(sum(p.get_width() for p in right.patches), 4)
        self.assertEqual(main.get_xlim(), top.get_xlim())
        self.assertEqual(main.get_ylim(), right.get_ylim())
        with self.assertRaises(ValueError):
            marginal_hexbin(main, top, right, x, y, xbins=[0,.5],
                            ybins=[0,1], gridsize=8, cmap="Blues", color="k")


if __name__ == "__main__":
    unittest.main()
