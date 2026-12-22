import unittest
import app


class Tests(unittest.TestCase):
    def test_tampering_is_visible(self):
        chain = app.add(app.add([],{"event":"created"}),{"event":"updated"})
        self.assertTrue(app.valid(chain))
        chain[0]["payload"]["event"] = "changed"
        self.assertFalse(app.valid(chain))
        self.assertTrue(app.valid([]))


if __name__ == "__main__":
    unittest.main()
