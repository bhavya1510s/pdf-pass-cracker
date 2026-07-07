# PDF Password Cracker

A multiprocessing PDF password brute force tool.

## Installation

```bash
pip install pdf-password-cracker
```

## Usage

```python
from pdf_password_cracker import crack_pdf

password = crack_pdf(
    "secret.pdf",
    1,
    4,
    "0123456789"
)

print(password)
```

CLI

```bash
pdf-cracker --file secret.pdf --min 1 --max 4 --numbers
```