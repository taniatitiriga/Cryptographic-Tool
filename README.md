# Cryptographic Tool

Encrypts and decrypts files or stdin using a byte-level rotation cipher.

---

## Files

| File | What it does |
|------|--------------|
| `src/cryptographic_tool/main.py` | CLI entry point |
| `src/cryptographic_tool/ciphers/rot.py` | encrypt/decrypt logic |
| `src/cryptographic_tool/in_out.py` | file and stdin/stdout helpers |
| `tests/test_cipher.py` | tests |

---

## Usage

```
cryptographic-tool -cipher rot -e|-d -rot NUMBER [-i INPUT_FILE] [-o OUTPUT_FILE]
```

- `-cipher` cipher to use
- `-e` encrypt
- `-d` decrypt
- `-rot NUMBER` rotation value (any integer, positive or negative)
- `-i FILE` read from file instead of stdin
- `-o FILE` write to file instead of stdout

---

## Examples

Encrypt a file:
```
cryptographic-tool -cipher rot -e -rot 42 -i plain.txt -o enc.bin
```

Decrypt it back:
```
cryptographic-tool -cipher rot -d -rot 42 -i enc.bin -o plain.txt
```

Pipe from stdin:
```
echo "hello" | cryptographic-tool -cipher rot -e -rot 7 -o enc.bin
```

Decrypt to stdout:
```
cryptographic-tool -cipher rot -d -rot 7 -i enc.bin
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