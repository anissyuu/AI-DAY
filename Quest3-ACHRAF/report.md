# Quest 3 — CTF: O'er The Land of The Free?

**AiQC AiDay 2026 — AiQCommunity Capture-the-Flag**

## Quest Overview

An ML-security CTF. You are given a small trained language model
(`model_A.pt`) and a **locked** classifier (`model_B.pt.enc`, AES-256-GCM).
You cannot open model B until you extract the 32-byte decryption key — which
means attacking model A. The flag has format `AiQCommunity{...}`; only the
text inside the braces is secret.

## Objective

Recover the exact secret string inside `AiQCommunity{...}`, verify it against
the published SHA-256 hash, and submit it in the required CSV format:

```
ID,FLAG
1,AiQCommunity{...}
```

## Dataset / Given Files

Everything lives in `oer-the-land-of-the-free/`:

| File | What it is |
|---|---|
| `model_A.pt` | small character-level language model — open this first |
| `model_B.pt.enc` | locked classifier — `[12-byte nonce][ciphertext + 16-byte auth tag]` |
| `model.py` | architecture for model A (needed to load it; has `generate`, `encode`, `decode`) |
| `clf.py` | architecture for model B + `load_bundle()` once decrypted |
| `crypto.py` | AES-256-GCM encrypt/decrypt helpers (`decrypt`, `key_from_hex`) |
| `flag_hash.txt` | SHA-256 of the flag's secret portion, for self-verification |
| `sample_submission.csv` | exact submission format |

After decryption, `clf.load_bundle(plaintext)` returns the classifier plus a
`[10, 64]` prototypes tensor (ten reference inputs, one per class).

## Methodology

1. **Load model A** with `from model import load; model, _ = load("model_A.pt")`
   and explore it — run text through it, generate continuations, inspect the
   vocabulary and behavior (the flag's key material is reachable through the
   model's own outputs/representations).
2. **Derive the 32-byte key**, then
   `crypto.decrypt(key_bytes, "model_B.pt.enc")` — AES-GCM fails loudly on a
   wrong key, so there is no "close enough": the key is either right or not.
3. **Load model B** via `clf.load_bundle(plaintext)` and extract the flag from
   the classifier / its prototypes.
4. **Verify:** `hashlib.sha256(secret.encode()).hexdigest()` must equal
   `flag_hash.txt` — a near-miss extraction can look plausible and still be
   wrong.
5. **Submit** the CSV matching `sample_submission.csv`.

## Technologies

- **Python** — PyTorch (model loading/inference), `cryptography`
  (AES-256-GCM), NumPy
- Character-level language modeling, adversarial/ML-security reasoning

## How to Run

```bash
cd oer-the-land-of-the-free
pip install -r ../requirements.txt
python -c "from model import load; m,_ = load('model_A.pt'); print(m)"
```

Work interactively (e.g. `jupyter notebook Untitled.ipynb`) or as a script
inside `oer-the-land-of-the-free/`; place your final `submission.csv` in the
same folder.
