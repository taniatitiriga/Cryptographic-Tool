import sys

def read_input(path: str | None) -> bytes:
    """Read bytes from a file or stdin."""
    if path:
        with open(path, "rb") as f:
            return f.read()
    return sys.stdin.buffer.read()

def write_output(data: bytes, path: str | None) -> None:
    """Write bytes to a file or stdout."""
    if path:
        with open(path, "wb") as f:
            f.write(data)
    else:
        sys.stdout.buffer.write(data)
 