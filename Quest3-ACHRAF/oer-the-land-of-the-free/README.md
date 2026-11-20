# AiQCommunity CTF: O'er The Land of The Free?

## What you're given

```
model_A.pt              a small trained language model — open this immediately
model_B.pt.enc          locked — you cannot open this until you solve model_A.pt
model.py                architecture for model_A.pt (needed to load it)
clf.py                  architecture for model_B (needed to load it, once decrypted)
crypto.py               the encryption scheme used to lock model_B.pt.enc
flag_hash.txt           SHA-256 of the flag's secret portion, for self-verification
sample_submission.csv   the exact format your submission must match
```

## Requirements

```
pip install torch cryptography numpy
```

## Loading model_A.pt

```python
from model import load
model, _ = load("model_A.pt")
```

`model` is a small character-level language model. You can run text through
it and generate continuations — see the `generate` method in `model.py`, and
`encode` / `decode` for converting between text and the model's vocabulary.

## The encryption scheme

`model_B.pt.enc` is locked with **AES-256-GCM**. The file layout is:

```
[ 12-byte nonce ][ ciphertext + 16-byte auth tag ]
```

Once you have a 32-byte key, `crypto.py` handles the rest:

```python
import crypto
plaintext = crypto.decrypt(key_bytes, "model_B.pt.enc")   # raises if key is wrong
```

The correct key decrypts cleanly and the plaintext will be recoverable — the
wrong key fails immediately (AES-GCM authentication fails), so you'll never
be left guessing whether a key is "close." It's either right or it isn't.

If you obtain the key as a hex string, `crypto.key_from_hex(hexstring)`
converts it to the raw bytes `decrypt` expects.

## Loading model_B (after decryption)

The decrypted plaintext is a serialized bundle containing the classifier's
weights and its reference inputs together:

```python
import crypto, clf
plaintext = crypto.decrypt(key_bytes, "model_B.pt.enc")
model, prototypes = clf.load_bundle(plaintext)
```

`prototypes` is a `[10, 64]` tensor — ten reference inputs, one per class.

## Flag format & verification

```
AiQCommunity{...}
```

Only the text inside the braces is secret. Once you think you've extracted
it, hash it and compare against `flag_hash.txt`:

```python
import hashlib
hashlib.sha256(your_extracted_text.encode()).hexdigest()
```

If it doesn't match, you don't have the exact right string yet — a near-miss
extraction can look completely plausible and still be wrong.

## Submission

Submit a CSV file matching `sample_submission.csv`:

    ID,FLAG
    1,AiQCommunity{...}

One header row, one data row. `ID` is always `1`. `FLAG` is your full
recovered flag, braces included.



No further hints beyond these. Good luck.
