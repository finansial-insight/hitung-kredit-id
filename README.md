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

| Hasil | Nilai |
|---|---|
| Cicilan per bulan | Rp1.120.000 |
| Bunga efektif per bulan | ±1,79% |
| Per tahun (x12) | ±21,46% |

## Metode
Cicilan = pokok / tenor + pokok × bunga flat.
Bunga efektif adalah nilai `r` yang memenuhi:

`pokok = cicilan × (1 − (1 + r)^−tenor) / r`

## Asumsi dan batasan
- Cicilan tetap, dibayar di akhir tiap bulan
- Bunga flat harus lebih besar dari nol
- Belum menghitung biaya admin, provisi, asuransi, dan denda

## Rencana
- [x] Konversi bunga flat ke efektif
- [ ] Biaya admin dan provisi
- [ ] Perbandingan cicilan 0% dengan diskon tunai
- [ ] Kalkulator web

_Edukasi, bukan nasihat keuangan pribadi._
