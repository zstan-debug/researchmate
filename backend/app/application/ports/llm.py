from typing import Protocol


class LLMProvider(Protocol):
    """聊天/生成模型接口，第二阶段再实现，第一阶段仅占位。"""

    async def complete(self, prompt: str) -> str:
        ...
