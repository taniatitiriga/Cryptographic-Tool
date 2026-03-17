import argparse
import sys

from cryptographic_tool.ciphers.rot import encrypt_bytes as rot_encrypt, decrypt_bytes as rot_decrypt
from cryptographic_tool.in_out import read_input, write_output

CIPHERS = {
    "rot": (rot_encrypt, rot_decrypt),
}

def parse_cipher_and_params(cipher_tokens: list[str]) -> tuple[str, list[str]]:
    if not cipher_tokens:
        raise ValueError("Missing cipher name.")
    name = cipher_tokens[0]
    return name, cipher_tokens[1:]

def parse_rot_param(params: list[str]) -> int:
    if not params:
        raise ValueError("rot cipher requires a rotation integer, e.g. -cipher rot 42")
    if len(params) != 1:
        raise ValueError("rot cipher expects exactly 1 integer parameter.")
    try:
        return int(params[0])
    except ValueError as exc:
        raise ValueError("rot cipher parameter must be an integer.") from exc

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Encrypt or decrypt data using a chosen cipher."
    )
    p.add_argument(
        "-cipher",
        nargs="+",
        required=True,
        metavar=("NAME", "PARAM"),
        help="Cipher and optional parameters, e.g. -cipher rot 42",
    )
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("-e", dest="mode", action="store_const", const="encrypt",
                      help="Encrypt the input.")
    mode.add_argument("-d", dest="mode", action="store_const", const="decrypt",
                      help="Decrypt the input.")
    p.add_argument("-i", dest="input", metavar="FILE", default=None,
                   help="Input file. Reads from stdin if omitted.")
    p.add_argument("-o", dest="output", metavar="FILE", default=None,
                   help="Output file. Writes to stdout if omitted.")
    return p

def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        cipher_name, cipher_params = parse_cipher_and_params(args.cipher)
    except ValueError as exc:
        print(f"Argument error: {exc}", file=sys.stderr)
        return 2

    if cipher_name not in CIPHERS:
        print(f"Argument error: unknown cipher '{cipher_name}'.", file=sys.stderr)
        return 2

    encrypt_fn, decrypt_fn = CIPHERS[cipher_name]

    try:
        data = read_input(args.input)
    except OSError as exc:
        print(f"Error reading input: {exc}", file=sys.stderr)
        return 1

    try:
        fn = encrypt_fn if args.mode == "encrypt" else decrypt_fn
        if cipher_name == "rot":
            rot = parse_rot_param(cipher_params)
            result = fn(data, rot)
        else:
            raise ValueError(f"Cipher '{cipher_name}' is not implemented.")
    except ValueError as exc:
        print(f"Cipher error: {exc}", file=sys.stderr)
        return 1

    try:
        write_output(result, args.output)
    except OSError as exc:
        print(f"Error writing output: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
