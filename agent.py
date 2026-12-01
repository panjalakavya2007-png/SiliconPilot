
from dataclasses import dataclass


@dataclass
class EngineeringRequest:
    request_id: str
    message: str
    module: str
    status: str


def validate_request(message: str) -> str:
    if not isinstance(message, str):
        raise TypeError("Engineering request must be text.")

    message = message.strip()

    if not message:
        raise ValueError("Engineering request cannot be empty.")

    if len(message) > 5000:
        raise ValueError("Engineering request is too long.")

    return message


def create_request(message: str) -> EngineeringRequest:
    clean_message = validate_request(message)

    return EngineeringRequest(
        request_id="SP-001",
        message=clean_message,
        module="unassigned",
        status="received"
    )
