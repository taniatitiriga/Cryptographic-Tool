import argparse
import sys

from cryptographic_tool.ciphers.rot import encrypt_bytes as rot_encrypt, decrypt_bytes as rot_decrypt
from cryptographic_tool.in_out import read_input, write_output

CIPHERS = {
    "rot": (rot_encrypt, rot_decrypt),
}

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Encrypt or decrypt data using a chosen cipher."
    )
    p.add_argument("-cipher", choices=CIPHERS.keys(), required=True,
                   help="Cipher to use.")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("-e", dest="mode", action="store_const", const="encrypt",
                      help="Encrypt the input.")
    mode.add_argument("-d", dest="mode", action="store_const", const="decrypt",
                      help="Decrypt the input.")
    p.add_argument("-rot", type=int, default=0,
                   help="Rotation value.")
    p.add_argument("-i", dest="input", metavar="FILE", default=None,
                   help="Input file. Reads from stdin if omitted.")
    p.add_argument("-o", dest="output", metavar="FILE", default=None,
                   help="Output file. Writes to stdout if omitted.")
    return p

def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    encrypt_fn, decrypt_fn = CIPHERS[args.cipher]

    try:
        data = read_input(args.input)
    except OSError as exc:
        print(f"Error reading input: {exc}", file=sys.stderr)
        return 1

    try:
        fn = encrypt_fn if args.mode == "encrypt" else decrypt_fn
        result = fn(data, args.rot)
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
