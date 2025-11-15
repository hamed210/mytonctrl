import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from mypylib.mypylib import Dict, dec2hex, hex2dec, b2mb

class TestMyPyLib(unittest.TestCase):
    def test_dict_initialization(self):
        d = Dict({'a': 1, 'b': 2})
        self.assertEqual(d.a, 1)
        self.assertEqual(d.b, 2)

    def test_nested_dict(self):
        d = Dict({'a': {'b': 1}})
        self.assertIsInstance(d.a, Dict)
        self.assertEqual(d.a.b, 1)

    def test_list_of_dicts(self):
        d = Dict({'a': [{'b': 1}, {'c': 2}]})
        self.assertIsInstance(d.a, list)
        self.assertIsInstance(d.a[0], Dict)
        self.assertEqual(d.a[0].b, 1)
        self.assertEqual(d.a[1].c, 2)

    def test_attribute_assignment(self):
        d = Dict({})
        d.a = 1
        self.assertEqual(d.a, 1)
        self.assertEqual(d['a'], 1)

    def test_dec2hex(self):
        self.assertEqual(dec2hex(255), 'ff')
        self.assertEqual(dec2hex(10), '0a')
        self.assertEqual(dec2hex(0), '00')

    def test_hex2dec(self):
        self.assertEqual(hex2dec('ff'), 255)
        self.assertEqual(hex2dec('0a'), 10)
        self.assertEqual(hex2dec('00'), 0)

    def test_b2mb(self):
        self.assertEqual(b2mb(1000000), 1.0)
        self.assertEqual(b2mb(500000), 0.5)
        self.assertEqual(b2mb(0), 0.0)

if __name__ == '__main__':
    unittest.main()
