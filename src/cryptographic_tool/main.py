import argparse
import sys

from cryptographic_tool.ciphers.rot import encrypt_bytes as rot_encrypt, decrypt_bytes as rot_decrypt
from cryptographic_tool.in_out import read_input, write_output

CIPHERS = {
    "rot": (rot_encrypt, rot_decrypt),
}

# parse command arguments
def parse_cipher(cipher: list[str]) -> tuple[str, list[str]]:
    if not cipher:
        raise ValueError("Missing cipher name.")
    name = cipher[0]
    return name, cipher[1:]

def get_rot(params: list[str]) -> int:
    # get rotation value
    if len(params) != 1:
        raise ValueError("syntax: -cipher rot [int]")
    try:
        return int(params[0])
    except ValueError as exc:
        raise ValueError("syntax: -cipher rot [int]") from exc

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Cryptographic tool - encrypt and decrypt"
    )
    p.add_argument(
        "-cipher",
        nargs="+",
        required=True,
        metavar=("NAME", "PARAM"),
        help="exapmle: -cipher rot 42",
    )
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "-e", 
        dest="mode", 
        action="store_const", 
        const="encrypt", 
        help="Encrypt"
    )
    mode.add_argument(
        "-d", 
        dest="mode", 
        action="store_const", 
        const="decrypt", 
        help="Decrypt"
    )
    p.add_argument(
        "-i", 
        dest="input", 
        metavar="FILE", 
        default=None, 
        help="Input file or stdin (default)"
    )
    p.add_argument(
        "-o", 
        dest="output", 
        metavar="FILE", 
        default=None, 
        help="Output file or stdin (default)"
    )
    
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        cipher, c_param = parse_cipher(args.cipher)
    except ValueError as exc:
        print(f"Argument error: {exc}", file=sys.stderr)
        return 2

    if cipher not in CIPHERS:
        print(f"No '{cipher}' option.", file=sys.stderr)
        return 2

    # get functions for cipher
    e, d = CIPHERS[cipher] 

    try:
        data = read_input(args.input)
    except OSError as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 1

    try:
        fn = e if args.mode == "encrypt" else d
        if cipher == "rot":
            rot = get_rot(c_param)
            result = fn(data, rot)
        else:
            raise ValueError(f"Cipher '{cipher}' not found.")
    except ValueError as exc:
        print(f"Cipher error: {exc}", file=sys.stderr)
        return 1

    try:
        write_output(result, args.output)
    except OSError as exc:
        print(f"Output error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
