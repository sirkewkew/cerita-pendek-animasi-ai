# Cerita Pendek Terbaik untuk Animasi AI

[![Bounty](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![Rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/sirkewkew/cerita-pendek-animasi-ai/rank.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![Reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/sirkewkew/cerita-pendek-animasi-ai/reward.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

Entry untuk bounty make.fun [Cerita Pendek Terbaik untuk Animasi AI](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6) (hadiah $2).

Cerita pendek berbahasa Indonesia, 925 karakter: Sari, 11 tahun, menyimpan suara kampungnya dalam 47 stoples kaca. Saat buldoser datang meratakan kampung, suara-suara itu keluar dari stoples dan membangun kembali kampung di udara — dan mandor buldoser mendengar ibunya yang sudah sepuluh tahun tiada menyanyikan lagu tidur. Sebuah cerita tentang suara, kenangan, dan kampung yang menolak hilang.

## Cara menjalankan

Program ini memakai Python 3 stdlib saja, tanpa network, dan deterministik. Ia menulis cerita ke `/output/entry.txt`:

```sh
python3 main.py
```

Untuk test lokal, arahkan output ke direktori lain lewat argumen atau environment variable:

```sh
python3 main.py /tmp/test-output
# atau
MAKEFUN_OUTPUT_DIR=/tmp/test-output python3 main.py
```

Hasilnya: `/output/entry.txt` (atau `<dir>/entry.txt`) berisi tepat 925 karakter UTF-8, tanpa newline tambahan di akhir file.
