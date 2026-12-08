import pytest

from app.infrastructure.storage.local import LocalDiskStorage


def test_save_read_delete_exists(tmp_path):
    storage = LocalDiskStorage(tmp_path)
    key = storage.build_key("abc123", "pdf")
    assert key == "ab/abc123.pdf"

    storage.save(key, b"hello")
    assert storage.exists(key)
    assert storage.read(key) == b"hello"

    storage.delete(key)
    assert not storage.exists(key)


def test_path_traversal_rejected(tmp_path):
    storage = LocalDiskStorage(tmp_path)
    with pytest.raises(ValueError):
        storage.save("../evil", b"x")
    with pytest.raises(ValueError):
        storage.read("../../etc/passwd")
