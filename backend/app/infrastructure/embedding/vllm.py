import httpx

from app.application.ports.embedding import EmbeddingProvider
from app.core.config import get_settings


class VLLMEmbeddingError(RuntimeError):
    """嵌入服务调用失败。"""


class VLLMEmbeddingProvider(EmbeddingProvider):
    """自托管 bge-m3，走 vLLM 原生 /pooling 端点（非 OpenAI 兼容）。"""

    def __init__(
        self,
        *,
        base_url: str | None = None,
        path: str | None = None,
        model: str | None = None,
        dimension: int | None = None,
        timeout: float | None = None,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        settings = get_settings()
        self.base_url = (base_url or settings.embedding_base_url).rstrip("/")
        self.path = path or settings.embedding_path
        self.model = model or settings.embedding_model
        self._dimension = dimension or settings.embedding_dim
        self._timeout = timeout or settings.embedding_timeout_seconds
        self._owns_client = client is None
        self._client = client or httpx.AsyncClient(timeout=self._timeout)

    @property
    def dimension(self) -> int:
        return self._dimension

    @property
    def model_name(self) -> str:
        return self.model

    async def embed(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        url = f"{self.base_url}{self.path}"
        payload = {"model": self.model, "data": {"input": texts}}
        try:
            resp = await self._client.post(url, json=payload)
        except httpx.HTTPError as exc:
            raise VLLMEmbeddingError(f"embedding request failed: {exc}") from exc

        if resp.status_code != 200:
            raise VLLMEmbeddingError(
                f"embedding returned HTTP {resp.status_code}: {resp.text[:500]}"
            )

        try:
            items = resp.json()["data"]["data"]
        except (KeyError, TypeError, ValueError) as exc:
            raise VLLMEmbeddingError(
                f"unexpected embedding response shape: {resp.text[:500]}"
            ) from exc

        ordered = sorted(items, key=lambda item: item["index"])
        vectors = [item["dense_embedding"] for item in ordered]
        for vec in vectors:
            if len(vec) != self._dimension:
                raise VLLMEmbeddingError(
                    f"unexpected embedding dimension {len(vec)} != {self._dimension}"
                )
        return vectors

    async def aclose(self) -> None:
        if self._owns_client:
            await self._client.aclose()
