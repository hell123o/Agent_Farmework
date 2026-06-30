from pathlib import Path

def read_file(path: str):
    """读取文件内容"""
    return Path(path).read_text(encoding="utf-8")

TOOL = read_file