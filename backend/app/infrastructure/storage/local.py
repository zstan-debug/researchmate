from pathlib import Path

from app.application.ports.storage import FileStorage


class LocalDiskStorage(FileStorage):
    """本地磁盘文件存储，key 由内容哈希生成，杜绝路径穿越。"""

    def __init__(self, base_dir: str | Path) -> None:
        self.base_dir = Path(base_dir)

    def build_key(self, content_hash: str, ext: str) -> str:
        return f"{content_hash[:2]}/{content_hash}.{ext}"

    def _path(self, key: str) -> Path:
        base = self.base_dir.resolve()
        target = (base / key).resolve()
        if not target.is_relative_to(base):
            raise ValueError(f"invalid storage key (path traversal): {key}")
        return target

    def save(self, key: str, data: bytes) -> None:
        path = self._path(key)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def read(self, key: str) -> bytes:
        return self._path(key).read_bytes()

    def delete(self, key: str) -> None:
        self._path(key).unlink(missing_ok=True)

    def exists(self, key: str) -> bool:
        return self._path(key).exists()
