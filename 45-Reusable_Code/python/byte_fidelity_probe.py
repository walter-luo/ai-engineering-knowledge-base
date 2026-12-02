"""AEKB TC-001: bounded local byte fidelity and safe file primitives."""
import hashlib
import importlib.util
import json
import os
import platform
import sys
import tempfile
import unicodedata

def main():
    raw = b'{"id":"example-001","value":"001"}\r\n' + '{"id":"example-002","value":"e\u0301"}\r\n'.encode("utf-8")
    expected = hashlib.sha256(raw).hexdigest()
    assert hashlib.sha256(b"abc").hexdigest() == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    flags = {k: hasattr(os, k) for k in ("O_DIRECTORY", "O_NOFOLLOW", "getuid")}
    modules = {k: importlib.util.find_spec(k) is not None for k in ("resource", "fcntl")}
    with tempfile.TemporaryDirectory() as directory:
        path = os.path.join(directory, "input.jsonl")
        with open(path, "xb") as f:
            f.write(raw)
        with open(path, "rb") as f:
            actual = f.read()
        assert actual == raw and hashlib.sha256(actual).hexdigest() == expected
        rows = [json.loads(line) for line in actual.splitlines()]
        assert [r["value"] for r in rows] == ["001", "e\u0301"]
        nofollow = "NOT_TESTED"
        if os.name == "posix" and all(flags.values()):
            directory_fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
            try:
                os.symlink("input.jsonl", os.path.join(directory, "alias"))
                try:
                    alias_fd = os.open("alias", os.O_RDONLY | os.O_NOFOLLOW, dir_fd=directory_fd)
                except OSError as exc:
                    import errno
                    assert exc.errno == errno.ELOOP
                    nofollow = "PASS_BOUNDED"
                else:
                    os.close(alias_fd)
                    raise AssertionError("symlink unexpectedly opened")
            finally:
                os.close(directory_fd)
    print(json.dumps({"case_id":"TC-001","python":platform.python_version(),"os":platform.system(),
        "unicode":unicodedata.unidata_version,"flags":flags,"modules":modules,
        "byte_count":len(actual),"sha256":expected,"records":len(rows),
        "byte_fidelity":"PASS_BOUNDED","nofollow":nofollow},sort_keys=True))

if __name__ == "__main__":
    main()
