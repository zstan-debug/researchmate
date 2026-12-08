"""内存版测试替身，用于单元测试中隔离外部服务。"""

from typing import Any


class FakeEmbeddingProvider:
    def __init__(self, dimension: int = 1024, model: str = "fake-bge-m3") -> None:
        self._dimension = dimension
        self._model = model
        self.calls: list[list[str]] = []

    @property
    def dimension(self) -> int:
        return self._dimension

    @property
    def model_name(self) -> str:
        return self._model

    async def embed(self, texts: list[str]) -> list[list[float]]:
        self.calls.append(list(texts))
        return [[float(i + 1)] * self._dimension for i in range(len(texts))]


class FakeVectorStore:
    def __init__(self) -> None:
        self.records: list[tuple[list[float], dict[str, Any]]] = []
        self._dimension: int | None = None

    def ensure_collection(self, dimension: int) -> None:
        self._dimension = dimension

    def upsert(self, vectors: list[list[float]], metadatas: list[dict[str, Any]]) -> None:
        for vec, meta in zip(vectors, metadatas, strict=True):
            self.records.append((list(vec), dict(meta)))

    def delete_by_document(self, document_id: str) -> None:
        self.records = [
            (vec, meta) for vec, meta in self.records if meta.get("document_id") != document_id
        ]

    def count(self) -> int:
        return len(self.records)


class FakeTaskQueue:
    def __init__(self) -> None:
        self.pipeline_calls: list[str] = []
        self.delete_calls: list[str] = []

    def enqueue_pipeline(self, document_id: str) -> str:
        self.pipeline_calls.append(document_id)
        return f"pipeline-{document_id}"

    def enqueue_delete(self, document_id: str) -> str:
        self.delete_calls.append(document_id)
        return f"delete-{document_id}"
