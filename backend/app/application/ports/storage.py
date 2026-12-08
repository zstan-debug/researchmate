from typing import Protocol


class FileStorage(Protocol):
    """文件存储接口。实现：LocalDiskStorage（真实），预留 S3 适配。"""

    def build_key(self, content_hash: str, ext: str) -> str:
        """由内容哈希生成存储 key（不含用户可控的文件名，防路径穿越）。"""
        ...

    def save(self, key: str, data: bytes) -> None:
        ...

    def read(self, key: str) -> bytes:
        ...

    def delete(self, key: str) -> None:
        ...

    def exists(self, key: str) -> bool:
        ...
