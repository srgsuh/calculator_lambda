import json
from typing import Callable
from operator import add, sub, mul, truediv

OPERATORS: dict[str, Callable[[float, float], float]] = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": truediv
}

def extract_json(event) -> dict | None:
    message: str = next((rec["Sns"]["Message"] for rec in event["Records"]), "")
    data: dict | None = None
    try:
        data = json.loads(message)
    except Exception:
        pass

    return data

def lambda_handler(event, context) -> dict[str, str | float]:
    errors: list[str] = []
    result: float | None = None

    def get_float_parameter(data: dict, param_name: str) -> float | None:
        result: float | None = None
        try:
            result = float(data[param_name])
        except Exception:
            errors.append(f"Missing or invalid float field {param_name}")
        return result
    
    data: dict | None = extract_json(event)
    if data is None:
        errors.append("Wrong incoming message format")
    else:
        op1 = get_float_parameter(data, "op1")
        op2 = get_float_parameter(data, "op2")
        
        operation = OPERATORS.get(data.get("operation", ""), None)
        if not operation:
            errors.append(f"The field \"operation\" is required. Supported operations: {[k for k in OPERATORS.keys()]} ")
        elif op1 is not None and op2 is not None:
            result = operation(op1, op2)

    output: dict = {"errors": errors} if errors else {"result": result}
    print(json.dumps(output))

    return output
    


