import pytest
import tempfile
import os

from cryptographic_tool.ciphers.rot import encrypt_bytes, decrypt_bytes
from cryptographic_tool.in_out import read_input, write_output

text = b"test cipher"

def enc_dec(pt: bytes, rot: int) -> bytes:
    # encrypt and decrypt back a text
    return decrypt_bytes(encrypt_bytes(pt, rot), rot)


def ascii():
    assert enc_dec(text, 42) == text

def rot_zero():
    assert enc_dec(text, 0) == text

def large_rot():
    assert enc_dec(text, 99999) == text

def rot_negative():
    assert enc_dec(text, -7) == text

def all_byte_values():
    data = bytes(range(256))
    assert enc_dec(data, 1000) == data

def empty():
    assert enc_dec(b"", 13) == b""

def binary_data():
    data = bytes([0x00, 0xFF, 0x80, 0x01, 0xFE])
    assert enc_dec(data, 7) == data

def long_string():
    data = b"A" * 10_000
    assert enc_dec(data, 255) == data


def rot_1():
    assert encrypt_bytes(text, 1) != text

def diff_rots():
    assert encrypt_bytes(text, 1) != encrypt_bytes(text, 2)

def rot_255():
    assert encrypt_bytes(text, 256) == encrypt_bytes(text, 0)


# IO tests

def file():
    rot = 86

    with tempfile.TemporaryDirectory() as tmp:
        enc_path = os.path.join(tmp, "enc.bin")
        dec_path = os.path.join(tmp, "dec.bin")

        write_output(encrypt_bytes(text, rot), enc_path)
        enc = read_input(enc_path)
        write_output(decrypt_bytes(enc, rot), dec_path)
        dec = read_input(dec_path)

    assert dec == text


def miss_file():
    with pytest.raises(OSError):
        read_input("/nonexistent/path/file.bin")
 