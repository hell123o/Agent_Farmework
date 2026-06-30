def calculator(expression: str):
    """计算数学表达式"""
    return str(eval(expression))

TOOL = calculator