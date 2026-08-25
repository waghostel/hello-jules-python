import io
import unittest
from contextlib import redirect_stdout

import hello


class HelloWorldTest(unittest.TestCase):
    def test_get_greeting_default(self) -> None:
        self.assertEqual(hello.get_greeting(), "Hello, world!")

    def test_get_greeting_custom_name(self) -> None:
        self.assertEqual(hello.get_greeting("Jules"), "Hello, Jules!")

    def test_main_prints_hello_world(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            hello.main()

        self.assertEqual(output.getvalue(), "Hello, world!\n")


if __name__ == "__main__":
    unittest.main()
