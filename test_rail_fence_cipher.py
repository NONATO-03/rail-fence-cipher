import contextlib
import io
import unittest

from rail_fence_cipher import (
    _interactive,
    _main,
    decode_rail_fence_cipher,
    encode_rail_fence_cipher,
)


class EncodeTests(unittest.TestCase):
    def test_example_three_rails(self):
        self.assertEqual(
            encode_rail_fence_cipher("WEAREDISCOVEREDFLEEATONCE", 3),
            "WECRLTEERDSOEEFEAOCAIVDEN",
        )

    def test_empty_string(self):
        self.assertEqual(encode_rail_fence_cipher("", 3), "")

    def test_two_rails(self):
        self.assertEqual(encode_rail_fence_cipher("HELLO", 2), "HLOEL")

    def test_more_rails_than_characters(self):
        self.assertEqual(encode_rail_fence_cipher("AB", 5), "AB")

    def test_preserves_spaces_and_punctuation(self):
        self.assertEqual(
            encode_rail_fence_cipher("Hello, World!", 3),
            "Hoo!el,Wrdl l",
        )


class DecodeTests(unittest.TestCase):
    def test_example_three_rails(self):
        self.assertEqual(
            decode_rail_fence_cipher("WECRLTEERDSOEEFEAOCAIVDEN", 3),
            "WEAREDISCOVEREDFLEEATONCE",
        )

    def test_empty_string(self):
        self.assertEqual(decode_rail_fence_cipher("", 3), "")

    def test_two_rails(self):
        self.assertEqual(decode_rail_fence_cipher("HLOEL", 2), "HELLO")

    def test_preserves_spaces_and_punctuation(self):
        self.assertEqual(
            decode_rail_fence_cipher("Hoo!el,Wrdl l", 3),
            "Hello, World!",
        )


class RoundTripTests(unittest.TestCase):
    def test_round_trip_various_rails(self):
        message = "The quick brown fox jumps over the lazy dog, 123 times!"
        for num_rails in range(2, 12):
            encoded = encode_rail_fence_cipher(message, num_rails)
            self.assertEqual(
                decode_rail_fence_cipher(encoded, num_rails),
                message,
                msg=f"round trip failed for {num_rails} rails",
            )


class CliTests(unittest.TestCase):
    def run_cli(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            _main(list(argv))
        return out.getvalue().rstrip("\n")

    def test_encode(self):
        self.assertEqual(
            self.run_cli("encode", "WEAREDISCOVEREDFLEEATONCE", "3"),
            "WECRLTEERDSOEEFEAOCAIVDEN",
        )

    def test_decode(self):
        self.assertEqual(
            self.run_cli("decode", "WECRLTEERDSOEEFEAOCAIVDEN", "3"),
            "WEAREDISCOVEREDFLEEATONCE",
        )

    def test_rejects_fewer_than_two_rails(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                self.run_cli("encode", "HELLO", "1")


class InteractiveTests(unittest.TestCase):
    def run_interactive(self, answers):
        supplied = iter(answers)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            result = _interactive(input_func=lambda _prompt="": next(supplied))
        return result, out.getvalue()

    def test_encode(self):
        result, _ = self.run_interactive(["encode", "WEAREDISCOVEREDFLEEATONCE", "3"])
        self.assertEqual(result, "WECRLTEERDSOEEFEAOCAIVDEN")

    def test_decode(self):
        result, _ = self.run_interactive(["decode", "WECRLTEERDSOEEFEAOCAIVDEN", "3"])
        self.assertEqual(result, "WEAREDISCOVEREDFLEEATONCE")

    def test_reprompts_on_invalid_action(self):
        result, _ = self.run_interactive(["nope", "encode", "HELLO", "2"])
        self.assertEqual(result, "HLOEL")

    def test_reprompts_on_invalid_rails(self):
        result, _ = self.run_interactive(["encode", "HELLO", "abc", "1", "2"])
        self.assertEqual(result, "HLOEL")


if __name__ == "__main__":
    unittest.main()
