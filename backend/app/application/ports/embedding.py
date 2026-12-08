from typing import Protocol


class EmbeddingProvider(Protocol):
    """Async embedding interface. 实现：VLLMEmbeddingProvider（真实）、测试 Fake。"""

    @property
    def dimension(self) -> int:
        """向量维度（bge-m3 = 1024）。"""
        ...

    @property
    def model_name(self) -> str:
        """模型标识。"""
        ...

    async def embed(self, texts: list[str]) -> list[list[float]]:
        """返回每个输入文本对应的稠密向量，顺序与输入一致。"""
        ...
