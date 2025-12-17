import json

def get_message(event) -> str:
    return next((rec["Sns"]["Message"] for rec in event["Records"]), "")


def lambda_handler(event, context) -> None:
    message = get_message(event)
    print(f"LAMBDA SAYS: {message}")