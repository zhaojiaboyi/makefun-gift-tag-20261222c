import os, tempfile
TEXT = "To: my houseplant, for surviving another year of my care. From: the reason you needed luck.\n"
def main():
    assert TEXT.endswith("\n") and TEXT.count("\n") == 1, "gift tag must stay one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = TEXT.encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data); f.flush(); os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        dest = os.path.join(out_dir, "entry.txt")
        os.replace(tmp, dest)
        os.chmod(dest, 0o644)
        with open(dest, "rb") as f:
            assert f.read() == data, "read-back mismatch"
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
if __name__ == "__main__":
    main()
