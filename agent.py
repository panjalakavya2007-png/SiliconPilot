
from dataclasses import dataclass
from uuid import uuid4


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


def route_request(message: str) -> str:
    text = message.lower()

    modules = {
        "rtl_lab": [
            "verilog", "systemverilog", "rtl",
            "testbench", "fpga", "digital logic"
        ],
        "embedded_lab": [
            "microcontroller", "uart", "spi",
            "i2c", "can", "embedded", "stm32"
        ],
        "circuit_lab": [
            "circuit", "resistor", "capacitor",
            "transistor", "voltage", "current",
            "ngspice"
        ],
        "signal_lab": [
            "signal", "waveform", "frequency",
            "fft", "filter", "noise", "sampling"
        ]
    }

    for module, keywords in modules.items():
        if any(keyword in text for keyword in keywords):
            return module

    return "general_engineering"


def create_request(message: str) -> EngineeringRequest:
    clean_message = validate_request(message)

    selected_module = route_request(clean_message)

    return EngineeringRequest(
        request_id=f"SP-{uuid4().hex[:8].upper()}",
        message=clean_message,
        module=selected_module,
        status="routed"
    )
