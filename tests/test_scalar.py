import unittest

import numpy as np
from shapely.geometry import Polygon

from meshjp import mesh_coord, mesh_polygon


class MeshPolygonTest(unittest.TestCase):
    def test_scalar(self):
        for code in (533946403, '533946403', np.int64(533946403), np.array(533946403)):
            with self.subTest(code=code):
                polygon = mesh_polygon(code)
                self.assertIsInstance(polygon, Polygon)
                self.assertEqual(polygon.bounds, mesh_coord(code))

    def test_sequence(self):
        for codes in ([], [5339], np.array([5339]), [5339, 5340]):
            with self.subTest(codes=codes):
                polygons = mesh_polygon(codes)
                self.assertIsInstance(polygons, list)
                self.assertEqual([p.bounds for p in polygons],
                                 [mesh_coord(code) for code in codes])
