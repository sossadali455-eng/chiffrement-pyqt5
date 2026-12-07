# Chiffrement (PyQt5 Text Encryption App)

A desktop encryption tool built with **Python**, **PyQt5**, and **NumPy** that reads text lines from `source.txt`, applies a two-stage matrix columnar transposition cipher using two numeric keys (`C1` and `C2`), writes the encrypted lines to `resultat.txt`, and lets you view either file in the interface[cite: 4, 5, 6, 7].

## Features

* **Two-Key Encryption (`C1` & `C2`):** Validates that both keys are numeric strings of length 2 to 8 and that their lengths are coprime (`PGCD(len(C1), len(C2)) == 1`) before encrypting[cite: 4].
* **Two-Pass Matrix Transposition:** Populates NumPy matrices, sorts columns based on key characters (`Tri` and `Transfer`), and runs a second encryption pass (`etape2`)[cite: 4].
* **Source & Encrypted File Viewer:** Displays either `source.txt` or `resultat.txt` inside a list widget (`QListWidget`) with error dialogs when no file radio button is selected[cite: 4, 5, 6, 7].

## Project Files

* `chiffrement.py` – PyQt5 GUI logic, key/GCD validation, matrix transposition cipher, and file read/write handlers[cite: 4].
* `interface.ui` – Qt Designer UI layout containing inputs `c1` and `c2`, `chiffrer` and `afficher` buttons, radio buttons (`r1`, `r2`), and list widget `lw`[cite: 5].
* `source.txt` – Sample plain-text input file[cite: 7].
* `resultat.txt` – Output file storing encrypted lines[cite: 6].

## How to Run

1. Install dependencies:
   ```bash
   pip install PyQt5 numpy
   ```[cite: 4]
2. Update the `loadUi(...)` path in `chiffrement.py` to point to `interface.ui` on your machine, and ensure `source.txt` and `resultat.txt` are in your working directory[cite: 4, 5, 6, 7].
3. Run the application:
   ```bash
   python chiffrement.py
   ```[cite: 4]

## Notes / Known Quirks

* `chiffrement.py` currently uses a hardcoded Windows path (`C:/Users/ali/Desktop/25R/interface.ui`) and fixed `30x30` / `30`-element NumPy arrays[cite: 4, 5].
* In `etape2`, `Tri(M1, i, len(c2))` passes `M1` while `etape2` populates `M2`, and `resultat.txt` is opened in append mode (`"a"`)—making those details good candidates for cleanup or future improvements[cite: 4].
