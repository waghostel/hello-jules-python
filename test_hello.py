import io
import unittest
from contextlib import redirect_stdout

import hello


class HelloWorldTest(unittest.TestCase):
    def test_main_prints_hello_world(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            hello.main()

        self.assertEqual(output.getvalue(), "Hello, world!\n")


if __name__ == "__main__":
    unittest.main()
