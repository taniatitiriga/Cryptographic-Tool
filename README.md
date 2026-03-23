# Cryptographic Tool

Encrypt and decrypt text and files.
Features:
- rot cipher

---


## Installation
 
Requires [uv](https://docs.astral.sh/uv/getting-started/installation/).
 
Clone and install:
```
git clone https://github.com/taniatitiriga/Cryptographic-Tool
cd Cryptographic-Tool
uv sync
```
 
Install dependencies:
```
uv sync --group dev
```

 ---

## Usage - Rot cipher

```
cryptographic-tool -cipher rot [ROT] -e|-d [-i FILENAME] [-o FILENAME]
```

- `-cipher NAME [PARAM ...]` cipher to use with parameters
- `-e` encrypt mode
- `-d` decrypt mode
- `ROT` rotation value (int)
- `-i FILE` input file
- `-o FILE` output file

---


**Encrypt:** each byte becomes \((byte + rot) % 256\)

**Decrypt:** each byte becomes \((byte - rot) % 256\)

---

## Run tests

Using `uv`:
```
uv sync --group dev
uv run pytest -v
```
