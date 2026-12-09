"""对外接口：values 向量归约到 9 分类标签。

输出与输入一一对应，纯函数、无跨批次状态，因此并发/重跑结果一致。
"""

# 标签空间大小（与探针 PARAMS["labels"] 一致）。
_LABELS = 9


def prepare(items):
    """预留钩子：当前工作负载无需预热，保持空操作以兼容评测口径。"""
    return None


def process(batch, options=None):
    """将每条的 values 求和后对标签空间取模，返回 ``{"label": int}`` 列表。"""
    if not batch:
        return []
    labels = _LABELS
    return [{"label": sum(item["values"]) % labels} for item in batch]


def reset():
    """无持久状态可清；保留接口以满足隔离性要求。"""
    return None
