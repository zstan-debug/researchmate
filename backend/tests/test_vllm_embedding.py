import json

import httpx
import pytest

from app.infrastructure.embedding.vllm import VLLMEmbeddingError, VLLMEmbeddingProvider


def _transport(handler):
    return httpx.MockTransport(handler)


async def test_embed_extracts_dense_in_order():
    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        assert body["model"] == "bge-m3"
        inputs = body["data"]["input"]
        data = [
            {
                "index": i,
                "object": "dense&sparse",
                "sparse_embedding": [{"token_id": 1, "weight": 0.5, "token": None}],
                "dense_embedding": [float(i)] * 1024,
            }
            for i in range(len(inputs))
        ]
        return httpx.Response(
            200, json={"request_id": "x", "created_at": 0, "data": {"data": data}}
        )

    client = httpx.AsyncClient(transport=_transport(handler))
    provider = VLLMEmbeddingProvider(base_url="http://test", client=client, dimension=1024)
    try:
        vectors = await provider.embed(["a", "b", "c"])
        assert len(vectors) == 3
        assert all(len(v) == 1024 for v in vectors)
        assert vectors[0][0] == 0.0
        assert vectors[2][0] == 2.0
    finally:
        await provider.aclose()


async def test_embed_raises_on_http_error():
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(500, json={"error": {"message": "boom"}})

    client = httpx.AsyncClient(transport=_transport(handler))
    provider = VLLMEmbeddingProvider(base_url="http://test", client=client)
    try:
        with pytest.raises(VLLMEmbeddingError):
            await provider.embed(["a"])
    finally:
        await provider.aclose()


async def test_embed_raises_on_dimension_mismatch():
    def handler(request: httpx.Request) -> httpx.Response:
        payload = {
            "request_id": "x",
            "data": {"data": [{"index": 0, "dense_embedding": [0.0] * 5}]},
        }
        return httpx.Response(200, json=payload)

    client = httpx.AsyncClient(transport=_transport(handler))
    provider = VLLMEmbeddingProvider(base_url="http://test", client=client, dimension=1024)
    try:
        with pytest.raises(VLLMEmbeddingError):
            await provider.embed(["a"])
    finally:
        await provider.aclose()
