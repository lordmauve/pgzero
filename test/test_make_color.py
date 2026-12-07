import unittest

from pgzero.screen import make_color


class MakeColorTest(unittest.TestCase):
    def test_valid_name(self):
        self.assertEqual(make_color("green"), (0, 255, 0, 255))

    def test_tuple_passthrough(self):
        self.assertEqual(make_color((1, 2, 3)), (1, 2, 3))

    def test_misspelled_name_suggests_closest(self):
        with self.assertRaises(ValueError) as cm:
            make_color("gren")
        self.assertIn("Did you mean 'green'?", str(cm.exception))

    def test_misspelled_name_ignores_case(self):
        with self.assertRaises(ValueError) as cm:
            make_color("PURPEL")
        self.assertIn("Did you mean 'purple'?", str(cm.exception))

    def test_unrelated_name_has_no_suggestion(self):
        with self.assertRaises(ValueError) as cm:
            make_color("xyzzyqq")
        self.assertNotIn("Did you mean", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
