# PDF Password Cracker

A simple, multiprocessing PDF password brute force tool. Designed for speed and ease of use.

## Features
- 🚀 **Multiprocessing**: Utilizes multiple CPU cores to crack passwords faster.
- 📊 **Interactive CLI**: Easy to use interactive mode if no arguments are provided.
- 🎯 **Targeted Search**: Specify minimum and maximum password lengths, and choose character sets (numbers, letters, specials).
- 📈 **Live Progress**: Shows a real-time progress bar with estimated time remaining using `tqdm`.

## Installation

1. Clone the repository:
```bash
git clone https://github.com/bhavya1510s/pdf-pass-cracker.git
cd pdf-pass-cracker
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Interactive Mode
Run the script without any arguments to use the interactive setup:
```bash
python main.py
```

### Command Line Mode
You can also pass arguments directly via the command line:
```bash
python main.py --file secret.pdf --min 1 --max 4 --numbers --letters
```

#### Available Arguments:
- `-f`, `--file`     : Path to the PDF file you want to crack.
- `--min`            : Minimum password length.
- `--max`            : Maximum password length.
- `--numbers`        : Include numbers (0-9).
- `--letters`        : Include letters (a-z, A-Z).
- `--special`        : Include special characters (!@#...).
- `--cores`          : (Optional) Number of CPU cores to use. Defaults to all available cores.

## Disclaimer
This tool is intended for **educational purposes and personal use only**. Please only use it on PDF files that you own or have explicit permission to access.