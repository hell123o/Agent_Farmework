from datetime import datetime

def get_time():
    """获取当前时间"""
    return str(datetime.now())

TOOL = get_time