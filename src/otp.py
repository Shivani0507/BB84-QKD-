
import numpy as np


def encrypt_message(message: str, key: np.ndarray) -> str:
    """Encrypt a message using a binary One-Time Pad key."""

    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    key = np.asarray(key, dtype=int)

    message_bytes = np.frombuffer(message.encode("utf-8"), dtype=np.uint8)

    required_bits = len(message_bytes) * 8

    if len(key) < required_bits:
        raise ValueError("The key is too short for this message.")

    if not np.all(np.isin(key, [0, 1])):
        raise ValueError("The key must contain only binary values.")

    message_bits = np.unpackbits(message_bytes)

    encrypted_bits = np.bitwise_xor(
        message_bits,
        key[:required_bits],
    )

    return "".join(map(str, encrypted_bits))


def decrypt_message(encrypted_message: str, key: np.ndarray) -> str:
    """Decrypt a binary One-Time Pad ciphertext."""

    if not isinstance(encrypted_message, str):
        raise TypeError("Encrypted message must be a string.")

    if any(bit not in "01" for bit in encrypted_message):
        raise ValueError("Encrypted message must contain only 0s and 1s.")

    if len(encrypted_message) % 8 != 0:
        raise ValueError("Encrypted message length must be a multiple of 8.")

    key = np.asarray(key, dtype=int)

    required_bits = len(encrypted_message)

    if len(key) < required_bits:
        raise ValueError("The key is too short for decryption.")

    if not np.all(np.isin(key, [0, 1])):
        raise ValueError("The key must contain only binary values.")

    encrypted_bits = np.array(
        [int(bit) for bit in encrypted_message],
        dtype=np.uint8,
    )

    decrypted_bits = np.bitwise_xor(
        encrypted_bits,
        key[:required_bits],
    )

    decrypted_bytes = np.packbits(decrypted_bits)

    return decrypted_bytes.tobytes().decode("utf-8")
