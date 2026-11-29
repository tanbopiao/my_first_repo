"""道统第一课：最小算子。"""
from __future__ import annotations


def hello(name: str = "宗源") -> str:
    return f"你好，{name}。万物起于微，行则将至。"


DISPATCH = {"hello": hello}
TOOLS_META = {"hello": {"desc": "道统问好", "schema": {"type": "object", "properties": {"name": {"type": "string"}}}}}
