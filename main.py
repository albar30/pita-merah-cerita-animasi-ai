#!/usr/bin/env python3
"""Pita Merah — cerita pendek terbaik untuk animasi AI.

Program kecil ini menulis satu cerita pendek Bahasa Indonesia
(maksimal 1000 karakter) ke /output/entry.txt.

Cerita: di Jakarta tahun 2089, Roda, robot penyapu jalan, mengumpulkan
benda-benda hilang dan memproyeksikan kenangan yang menempel padanya ke
awan. Suatu malam ia menemukan pita rambut merah — dan kenangan itu
ternyata milik perempuan yang menciptakannya.
"""

import os

STORY = (
    "Jakarta, 2089. Roda, robot penyapu jalan, mengumpulkan benda-benda "
    "hilang: satu sepatu, kunci, boneka sobek. Kadang ia berhenti di depan "
    "etalase toko mainan, menatap gasing yang berputar, lalu kembali "
    "menyapu. Setiap malam, ia memproyeksikan kenangan yang menempel pada "
    "benda itu ke awan, agar para insomniawan kota bisa menonton. Suatu "
    "malam, di antara sampah basah, ia menemukan pita rambut merah. Di "
    "awan muncul seorang gadis kecil yang berlari mengejar layang-layang "
    "sambil tertawa. Di balkon lantai empat puluh, seorang perempuan tua "
    "menatap langit dan membeku \u2014 di rambutnya yang putih, masih "
    "tersangkut pita merah yang sama, sudah pudar. Itu dirinya, enam puluh "
    "tahun lalu. Ia turun berlari, kakinya gemetar, dan memeluk robot itu. "
    "\u2018Kau menyimpannya,\u2019 bisiknya. Roda berkedip. Untuk pertama "
    "kalinya, ia menyimpan satu benda untuk dirinya sendiri: kenangan "
    "tentang gadis yang menciptakannya, lalu melupakannya."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = STORY.strip()
    if not text:
        raise SystemExit("cerita kosong")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"cerita {len(text)} karakter, melebihi batas {MAX_CHARS}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"menulis {len(text)} karakter ke {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
