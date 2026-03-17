# Cryptographic Tool

Encrypts and decrypts files or stdin using a byte-level rotation cipher.

---

## Structure

| File | What it does |
|------|--------------|
| `src/cryptographic_tool/main.py` | CLI entry point |
| `src/cryptographic_tool/ciphers` | ciphers implementation |
| `src/cryptographic_tool/in_out.py` | file and stdin/stdout helpers |
| `tests/test_cipher.py` | tests |

---

## Installation
 
Requires [uv](https://docs.astral.sh/uv/getting-started/installation/).
 
Clone and install:
```
git clone https://github.com/taniatitiriga/Cryptographic-Tool
cd Cryptographic-Tool
uv sync
```
 
Install dev dependencies:
```
uv sync --group dev
```

 ---

## Usage

```
cryptographic-tool -cipher rot [ROT] -e|-d [-i INPUT_FILE] [-o OUTPUT_FILE]
```

- `-cipher NAME [PARAM ...]` cipher to use with parameters
- `-e` encrypt
- `-d` decrypt
- `ROT` rotation value (any integer, positive or negative) used by `rot` (required)
- `-i FILE` read from file instead of stdin
- `-o FILE` write to file instead of stdout

---

## Examples

Encrypt a file:
```
cryptographic-tool -cipher rot 42 -e -i plain.txt -o enc.bin
```

Decrypt it back:
```
cryptographic-tool -cipher rot 42 -d -i enc.bin -o plain.txt
```

Pipe from stdin:
```
echo "hello" | cryptographic-tool -cipher rot 7 -e -o enc.bin
```

Decrypt to stdout:
```
cryptographic-tool -cipher rot 7 -d -i enc.bin
```

---

## ROT

**Encrypt:** each byte becomes \((byte + rot) % 256\)

**Decrypt:** each byte becomes \((byte - rot) % 256\)

---

## Run tests

Using `uv`:
```
uv sync --group dev
uv run pytest -v
```
