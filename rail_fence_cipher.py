"""Rail Fence Cipher encoding and decoding.

Characters are written in a zigzag across the given number of rails,
then each rail is read left to right to produce the encoded string.
Assumes number of rails >= 2. All characters (including spaces and
punctuation) are preserved
"""


def _rail_pattern(length, num_rails):
    """Yield the rail index for each character position in zigzag order"""
    rail = 0
    direction = 1
    for _ in range(length):
        yield rail
        if rail == 0:
            direction = 1
        elif rail == num_rails - 1:
            direction = -1
        rail += direction


def encode_rail_fence_cipher(string, num_rails):
    """Encode a string using the rail fence cipher"""
    rails = [[] for _ in range(num_rails)]
    for char, rail in zip(string, _rail_pattern(len(string), num_rails)):
        rails[rail].append(char)
    return "".join(char for rail in rails for char in rail)


def decode_rail_fence_cipher(string, num_rails):
    """Decode a string encoded with the rail fence cipheR"""
    pattern = list(_rail_pattern(len(string), num_rails))
    chars = iter(string)
    decoded = [None] * len(string)
    for rail in range(num_rails):
        for position, position_rail in enumerate(pattern):
            if position_rail == rail:
                decoded[position] = next(chars)
    return "".join(decoded)


def _prompt_action(input_func):
    """Prompt until the user chooses to encode or decode"""
    while True:
        answer = input_func("Action (encode/decode): ").strip().lower()
        if answer in ("encode", "e"):
            return "encode"
        if answer in ("decode", "d"):
            return "decode"
        print("Please type 'encode' or 'decode'.")


def _prompt_rails(input_func):
    """Prompt until the user provides a valid number of rails (>= 2)"""
    while True:
        answer = input_func("Number of rails (>= 2): ").strip()
        try:
            rails = int(answer)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if rails < 2:
            print("Number of rails must be >= 2.")
            continue
        return rails


def _interactive(input_func=input):
    """Run the cipher by prompting the user for a input"""
    action = _prompt_action(input_func)
    text = input_func("Text: ")
    rails = _prompt_rails(input_func)
    cipher = encode_rail_fence_cipher if action == "encode" else decode_rail_fence_cipher
    result = cipher(text, rails)
    print(result)
    return result


def _main(argv=None):
    import argparse
    import sys

    argv = list(sys.argv[1:] if argv is None else argv)

    # With no command line arguments fall back to interactive prompts
    if not argv:
        _interactive()
        return

    parser = argparse.ArgumentParser(
        prog="rail_fence_cipher",
        description="Encode or decode text with the Rail Fence Cipher.",
    )
    parser.add_argument("action", choices=("encode", "decode"), help="operation to perform")
    parser.add_argument("text", help="text to encode or decode")
    parser.add_argument("rails", type=int, help="number of rails (>= 2)")
    args = parser.parse_args(argv)
    if args.rails < 2:
        parser.error("rails must be >= 2")
    action = encode_rail_fence_cipher if args.action == "encode" else decode_rail_fence_cipher
    print(action(args.text, args.rails))


if __name__ == "__main__":
    _main()
