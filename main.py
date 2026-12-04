#!/usr/bin/env python3
"""Entry untuk bounty make.fun "Cerita Pendek Terbaik untuk Animasi AI".

Program ini menulis satu cerita pendek (925 karakter, di bawah batas gate
1000 karakter) ke /output/entry.txt. Python 3 stdlib saja, tanpa network,
tanpa membaca file luar: output selalu sama di setiap run (deterministik).

Cerita: Sari menyimpan suara kampungnya dalam stoples kaca; saat buldoser
datang, suara-suara itu membangun kembali kampung di udara — dan mandor
buldoser mendengar ibunya yang sudah tiada bernyanyi.
"""

import os
import sys
from pathlib import Path

STORY = (
    "Sari, 11 tahun, menyimpan suara kampungnya dalam 47 stoples kaca. "
    "Setiap sore ia menutup stoples di depan penjual siomay yang kukusannya "
    "mendesis, di samping Pak RT yang mengetuk kentongan jam 03:12, di bawah "
    "pohon mangga tempat ibunya dulu bernyanyi. Besok, buldoser datang. "
    "Tengah malam, stoples-stoples itu bergetar sendiri. Satu demi satu "
    "tutupnya terlepas \u2014 suara-suara itu keluar dan membangun kembali "
    "kampung di udara: atap-atap dari tawa, jalan dari langkah kaki, dan di "
    "tengahnya, suara ibu Sari menyanyikan lagu tidur yang hanya dikenal "
    "satu orang: mandor buldoser itu. Mandor itu berhenti di gerbang, helm "
    "di tangan, mendengarkan ibunya yang sudah sepuluh tahun tiada. Saat "
    "subuh, kampung suara itu memudar seperti embun. Sari menyodorkan satu "
    "stoples terakhir. 'Buat Bapak. Jangan dibuka sekaligus.' Mandor itu "
    "mengangguk, lalu mematikan mesin buldoser. 'Besok saja,' katanya. "
    "'Hari ini, kampung masih bernyanyi.'"
)


def main(argv=None):
    """Tulis STORY ke entry.txt di dalam direktori output.

    Direktori output default adalah /output (sesuai spesifikasi bounty).
    Untuk test lokal, beri direktori lain sebagai argumen pertama, atau
    lewat environment variable MAKEFUN_OUTPUT_DIR. Argumen menang atas env.
    """
    args = list(sys.argv[1:] if argv is None else argv)
    # Override untuk test lokal: argumen posisi pertama, atau env MAKEFUN_OUTPUT_DIR.
    output_dir = args[0] if args else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # Tanpa newline tambahan di akhir file: tulis persis isi STORY.
    out_path.write_text(STORY, encoding="utf-8", newline="")
    print(f"Wrote {len(STORY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
