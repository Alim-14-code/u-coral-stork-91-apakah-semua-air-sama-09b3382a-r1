"""Entry for make.fun competition u-coral-stork-91-apakah-semua-air-sama-09b3382a.

One line answering whether all water is the same, and why.
Writes the entry text to /output/entry.txt (no trailing newline).
"""

ENTRY = "Tidak. Air galon bikin tenang, air keran bikin waswas, air mata bikin sadar tagihan listrik naik lagi."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
