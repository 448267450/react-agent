import re
from datetime import datetime

def calculator(expression):
    if not re.fullmatch(r"[0-9+\-*/().\s]+", expression):
        return "Error: only numbers and + - * / () are allowed"
    try:
        return str(eval(expression, {"__builtins__":{}},{}))
    except Exception as e:
        return r"Error: {e}"
    
    
def get_current_time(_=""):
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

TOOLS = {
    "calculator": {
        "func": calculator,
        "description": "Evaluate a math expression. Input: an expression like '(3+5)*2'.",
    },
    "get_current_time": {
        "func": get_current_time,
        "description": "Get the current local date and time. Input: an empty string.",
    },
}

if __name__ == "__main__":
    print(calculator("(3+5)*2"))
    print(calculator("import os"))
    print(get_current_time)