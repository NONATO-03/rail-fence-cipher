<p align="center">
  <img src="assets/banner.svg" alt="Rail Fence Cipher" width="100%">
</p>

<p align="center">
  <b>🇺🇸 English</b> &nbsp;·&nbsp; <a href="README.pt-BR.md">🇧🇷 Português</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://github.com/NONATO-03/rail-fence-cipher/actions/workflows/tests.yml/badge.svg" alt="Tests">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License: MIT">
</p>

A Python implementation of the [Rail Fence Cipher](https://en.wikipedia.org/wiki/Rail_fence_cipher), a classic transposition cipher that encodes a message by writing its characters in a zigzag across a number of "rails" and then reading each rail from left to right.

## How it works

### Encoding

Characters are placed diagonally while moving down. When the bottom rail is reached, the direction reverses and the characters move diagonally up until the top rail and so on until the end of the string, the encoded string is produced by reading each rail from left to right:

<p align="center">
  <img src="assets/encode-diagram.svg" alt="Encoding: the text is written in a zigzag over 3 rails and each rail is read left to right" width="100%">
</p>

So `"WEAREDISCOVEREDFLEEATONCE"` on 3 rails becomes `"WECRLTEERDSOEEFEAOCAIVDEN"`.

### Decoding

Decoding will reverse the process, the length of the ciphertext determines the zigzag pattern, so we know how many characters belong to each rail. The ciphertext is split into those rail segments and the message is recovered by reading the grid back in zigzag order:

<p align="center">
  <img src="assets/decode-diagram.svg" alt="Decoding: the ciphertext is split into rail segments and read back in zigzag order" width="100%">
</p>

## Getting started

No dependencies, just Python 3.10+.

```bash
git clone https://github.com/NONATO-03/rail-fence-cipher.git
cd rail-fence-cipher
```

## Usage

### As a library

```python
from rail_fence_cipher import encode_rail_fence_cipher, decode_rail_fence_cipher

encode_rail_fence_cipher("WEAREDISCOVEREDFLEEATONCE", 3)
# 'WECRLTEERDSOEEFEAOCAIVDEN'

decode_rail_fence_cipher("WECRLTEERDSOEEFEAOCAIVDEN", 3)
# 'WEAREDISCOVEREDFLEEATONCE'
```

### From the command line

```bash
python3 -m rail_fence_cipher encode "Hello, World!" 3
# Hoo!el,Wrdl l

python3 -m rail_fence_cipher decode "Hoo!el,Wrdl l" 3
# Hello, World!
```

### Interactive mode

Run the script with no arguments and it will prompt you for the action, the text, and the number of rails:

```bash
python3 rail_fence_cipher.py
# Action (encode/decode): encode
# Text: Hello, World!
# Number of rails (>= 2): 3
# Hoo!el,Wrdl l
```

Invalid answers (an unknown action, a non-number, or fewer than two rails) are re-prompted until a valid value is entered.

### Behavior

- The number of rails is assumed to be **>= 2**.
- An empty string encodes/decodes to an empty string.
- **All characters are preserved** spaces and punctuation are part of the message and are not filtered out.

## Tests

```bash
python3 -m unittest -v
```

The suite covers the classic example in both directions, empty strings, two rails, more rails than characters, punctuation/spaces, encode→decode round trips for 2–11 rails, and the CLI. Tests also run on every push via [GitHub Actions](.github/workflows/tests.yml).

## Project structure

```
rail-fence-cipher/
├── assets/                    # SVG diagrams used in the READMEs
│   ├── banner.svg
│   ├── encode-diagram.svg
│   └── decode-diagram.svg
├── .github/workflows/
│   └── tests.yml              # CI: runs the test suite on Python 3.10–3.13
├── rail_fence_cipher.py       # encode/decode functions + CLI
├── test_rail_fence_cipher.py  # unit tests
├── README.md                  # this file
├── README.pt-BR.md            # Portuguese version
└── LICENSE                    # MIT
```

## License

Released under the [MIT License](LICENSE).
