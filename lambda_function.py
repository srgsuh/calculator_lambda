import json
from typing import Callable
from operator import add, sub, mul, truediv

OPERATORS: dict[str, Callable[[float, float], float]] = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": truediv
}

def get_message(event) -> str:
    return next((rec["Sns"]["Message"] for rec in event["Records"]), "")


def lambda_handler(event, context) -> dict[str, str | float]:
    message = get_message(event)
    data: dict | None = json.loads(message)
    result: float | None = None
    error: str | None = None
    if not data:
        error = "Invalid JSON"
    else:
        op1: float = float(data["op1"])
        op2: float = float(data["op2"])
        operation: Callable = OPERATORS[data["operation"]]
        result = operation(op1, op2)

    output: dict = {"error": error} if error else {"result": result}
    print(json.dumps(output))

    return output


