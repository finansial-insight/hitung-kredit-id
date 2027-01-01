# hitung-kredit-id

![Tes](https://github.com/finansial-insight/hitung-kredit-id/actions/workflows/tes.yml/badge.svg)

Alat terbuka untuk menghitung biaya kredit yang sebenarnya.

## Cara pakai
Butuh Python 3. Unduh repo ini, lalu jalankan:

```
python bunga_flat.py
```

## Contoh
Pinjaman Rp12.000.000, bunga flat 1% per bulan, 12 bulan:

| Hasil | Tanpa biaya | Dengan biaya Rp240.000 |
|---|---|---|
| Uang diterima | Rp12.000.000 | Rp11.760.000 |
| Cicilan per bulan | Rp1.120.000 | Rp1.120.000 |
| Bunga efektif per bulan | ±1,79% | ±2,12% |
| Per tahun (x12) | ±21,46% | ±25,40% |

## Metode
Cicilan = pokok / tenor + pokok × bunga flat.
Bunga efektif adalah nilai `r` yang memenuhi:

`uang diterima = cicilan × (1 − (1 + r)^−tenor) / r`

Kode: `bunga_flat.py` dan `biaya.py`.

## Asumsi dan batasan
- Cicilan tetap, dibayar di akhir tiap bulan
- Bunga flat harus lebih besar dari nol
- Biaya admin dan provisi dianggap dipotong saat pencairan
- Belum menghitung asuransi dan denda

## Rencana
- [x] Konversi bunga flat ke efektif
- [x] Biaya admin dan provisi
- [ ] Perbandingan cicilan 0% dengan diskon tunai
- [ ] Kalkulator web

_Edukasi, bukan nasihat keuangan pribadi._
