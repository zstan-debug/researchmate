from typing import Protocol


class TaskQueue(Protocol):
    """同步任务投递边界。实现：CeleryTaskQueue（Task 5）、测试 Fake。

    业务层通过本接口投递任务，不直接依赖 Celery。
    """

    def enqueue_pipeline(self, document_id: str) -> str:
        """投递文档处理流水线任务，返回任务 ID。"""
        ...

    def enqueue_delete(self, document_id: str) -> str:
        """投递文档删除（向量清理）任务，返回任务 ID。"""
        ...
