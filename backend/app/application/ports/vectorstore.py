from typing import Any, Protocol


class VectorStore(Protocol):
    """同步向量库接口。实现：MilvusVectorStore（Task 5）、测试 Fake。

    metadata 约定（upsert 时每项 dict 需含）：
    - chunk_id: str（向量主键）
    - document_id: str
    - knowledge_base_id: str
    - seq: int（Chunk 序号）
    - page: int | None
    """

    def ensure_collection(self, dimension: int) -> None:
        """幂等地确保集合存在且维度匹配。"""
        ...

    def upsert(self, vectors: list[list[float]], metadatas: list[dict[str, Any]]) -> None:
        """写入向量及其元数据（长度须一致）。"""
        ...

    def delete_by_document(self, document_id: str) -> None:
        """删除某文档的全部向量。"""
        ...

    def count(self) -> int:
        """返回当前向量总数（用于调试/校验）。"""
        ...
