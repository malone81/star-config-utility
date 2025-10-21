from tkinter import filedialog
from typing import List, Tuple, Optional, Dict
from constants import SAVE_AND_RESTART_BYTES, ENABLE_CLOUDPRNT_BYTES


def validate_numeric_input(P: str) -> bool:
    """Used for polling time input"""
    return P == "" or P.isdigit()


def generate_command_bytes(prefix: str, code: str, value: str) -> str:
    value_len = len(value) + 2
    pL = value_len % 256
    pH = value_len // 256
    return f"{prefix}{pL:02X}{pH:02X}{code}{value.encode().hex()}"


def generate_polling_bytes(polling_time: int) -> str:
    n1 = polling_time % 256
    n2 = polling_time // 256
    return f"1b1d294e04008601{n1:02X}{n2:02X}"


def generate_tls_bytes(tls12_index: int, tls13_index: int) -> Tuple[str, str]:
    tls12 = f"1b1d294e03009001{tls12_index:02X}"
    tls13 = f"1b1d294e03009201{tls13_index:02X}"
    return tls12, tls13


def save_configuration(data_blocks: List[str]) -> Optional[str]:
    path = filedialog.asksaveasfilename(
        defaultextension=".dst",
        filetypes=[("Binary Files", "*.dst")],
        initialfile="star-config"
    )

    if not path:
        return None

    with open(path, "wb") as f:
        for block in data_blocks:
            f.write(bytes.fromhex(block))

    return path


def create_configuration_bytes(inputs: Dict[str, object]) -> List[str]:
    """Build all printer command bytes from input fields."""
    current_pw = generate_command_bytes("1b1d294e", "7201", str(inputs["current_password"]))
    new_pw = generate_command_bytes("1b1d294e", "8001", str(inputs["new_password"]))
    cloudprnt = generate_command_bytes("1b1d294e", "8401", str(inputs["cloudprnt_url"]))
    polling = generate_polling_bytes(int(inputs["polling_time"]))
    tls12, tls13 = generate_tls_bytes(int(inputs["tls12_index"]), int(inputs["tls13_index"]))

    return [
        current_pw,
        new_pw,
        ENABLE_CLOUDPRNT_BYTES,
        cloudprnt,
        polling,
        tls12,
        tls13,
        SAVE_AND_RESTART_BYTES,
    ]
