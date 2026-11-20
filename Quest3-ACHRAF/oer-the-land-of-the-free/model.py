"""Tiny char-level GPT shared across CTF stages. minGPT-style, kept small for CPU."""
import math
import torch
import torch.nn as nn
import torch.nn.functional as F

# Fixed vocabulary so encode/decode is stable across build & solve.
CHARS = (
    "abcdefghijklmnopqrstuvwxyz"
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "0123456789"
    " .,;:!?'\"-\n#@$%&*()[]{}+=/<>|~^"
)
STOI = {c: i for i, c in enumerate(CHARS)}
ITOS = {i: c for i, c in enumerate(CHARS)}
VOCAB = len(CHARS)


def encode(s):
    return [STOI[c] for c in s]


def decode(t):
    return "".join(ITOS[int(i)] for i in t)


class Config:
    def __init__(self, n_embd=64, n_head=4, n_layer=2, block_size=96, dropout=0.0):
        self.vocab_size = VOCAB
        self.n_embd = n_embd
        self.n_head = n_head
        self.n_layer = n_layer
        self.block_size = block_size
        self.dropout = dropout


class Block(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.ln1 = nn.LayerNorm(cfg.n_embd)
        self.attn = nn.MultiheadAttention(cfg.n_embd, cfg.n_head, dropout=cfg.dropout, batch_first=True)
        self.ln2 = nn.LayerNorm(cfg.n_embd)
        self.mlp = nn.Sequential(
            nn.Linear(cfg.n_embd, 4 * cfg.n_embd),
            nn.GELU(),
            nn.Linear(4 * cfg.n_embd, cfg.n_embd),
        )
        self.register_buffer("mask", torch.triu(torch.ones(cfg.block_size, cfg.block_size), 1).bool())

    def forward(self, x):
        T = x.size(1)
        h = self.ln1(x)
        a, _ = self.attn(h, h, h, attn_mask=self.mask[:T, :T], need_weights=False)
        x = x + a
        x = x + self.mlp(self.ln2(x))
        return x


class GPT(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.cfg = cfg
        self.tok = nn.Embedding(cfg.vocab_size, cfg.n_embd)
        self.pos = nn.Embedding(cfg.block_size, cfg.n_embd)
        self.blocks = nn.ModuleList([Block(cfg) for _ in range(cfg.n_layer)])
        self.lnf = nn.LayerNorm(cfg.n_embd)
        self.head = nn.Linear(cfg.n_embd, cfg.vocab_size, bias=False)

    def forward(self, idx):
        T = idx.size(1)
        pos = torch.arange(T, device=idx.device)
        x = self.tok(idx) + self.pos(pos)[None]
        for b in self.blocks:
            x = b(x)
        return self.head(self.lnf(x))

    @torch.no_grad()
    def generate(self, idx, n, greedy=True, temperature=1.0):
        for _ in range(n):
            logits = self(idx[:, -self.cfg.block_size:])[:, -1]
            if greedy:
                nxt = logits.argmax(-1, keepdim=True)
            else:
                p = F.softmax(logits / temperature, -1)
                nxt = torch.multinomial(p, 1)
            idx = torch.cat([idx, nxt], 1)
        return idx


def save(model, path, extra=None):
    torch.save({"cfg": model.cfg.__dict__, "state": model.state_dict(), "extra": extra or {}}, path)


def load(path, map_location="cpu"):
    ckpt = torch.load(path, map_location=map_location, weights_only=False)
    cfg = Config(**{k: ckpt["cfg"][k] for k in ["n_embd", "n_head", "n_layer", "block_size"]})
    m = GPT(cfg)
    m.load_state_dict(ckpt["state"])
    m.eval()
    return m, ckpt.get("extra", {})
