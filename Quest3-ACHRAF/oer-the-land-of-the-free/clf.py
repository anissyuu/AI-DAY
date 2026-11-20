"""Stage B classifier architecture + minimal I/O helpers.

This file gives you everything needed to LOAD and INSPECT model_B once you've
decrypted it. It does NOT tell you how to read the hidden payload out of the
weights, or in what order — that part is the puzzle.
"""
import io
import numpy as np
import torch
import torch.nn as nn

IN_DIM = 64
HIDDEN = 512
CLASSES = 10


class ClassifierB(nn.Module):
    def __init__(self, in_dim=IN_DIM, hidden=HIDDEN, classes=CLASSES):
        super().__init__()
        self.fc1 = nn.Linear(in_dim, hidden)
        self.fc2 = nn.Linear(hidden, classes)

    def penultimate(self, x):
        """Hidden-layer activations (post-ReLU), before the final head."""
        return torch.relu(self.fc1(x))

    def forward(self, x):
        return self.fc2(self.penultimate(x))


def load_bundle(raw_bytes):
    """Take decrypted model_B.pt.enc plaintext (magic prefix already
    stripped by crypto.decrypt) and return (ClassifierB instance,
    prototypes tensor)."""
    buf = io.BytesIO(raw_bytes)
    ckpt = torch.load(buf, map_location="cpu", weights_only=False)
    model = ClassifierB()
    model.load_state_dict(ckpt["state"])
    model.eval()
    return model, ckpt["prototypes"]


def get_lsb(f):
    """Read the least-significant bit of a float32 value's raw bit pattern."""
    u = np.float32(f).view(np.uint32)
    return int(u & np.uint32(1))


def bits_to_bytes(bits):
    """Pack a list of 0/1 bits (big-endian within each byte) into bytes."""
    assert len(bits) % 8 == 0
    out = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for bit in bits[i:i + 8]:
            byte = (byte << 1) | (bit & 1)
        out.append(byte)
    return bytes(out)
