#!/usr/bin/env python3
"""Entry make.fun: pidato perpisahan irisan pizza terakhir."""
import os

SENTENCE = (
    "Aku sengaja berhenti di ujung kotak, bukan karena tak mampu lebih cepat\u2014"
    "supaya suapan terakhirmu bukan kebetulan, melainkan pilihanku."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
