# hitung-kredit-id

![Tes](https://github.com/finansial-insight/hitung-kredit-id/actions/workflows/tes.yml/badge.svg)

Alat terbuka untuk menghitung biaya kredit yang sebenarnya.

## Fitur
| File | Fungsi |
|---|---|
| `bunga_flat.py` | Mengubah bunga flat menjadi bunga efektif |
| `biaya.py` | Memperhitungkan biaya admin dan provisi |
| `cicilan_nol.py` | Menghitung bunga tersembunyi pada cicilan 0% |

## Contoh 1: bunga flat
Pinjaman Rp12.000.000, bunga flat 1% per bulan, 12 bulan:

| Hasil | Tanpa biaya | Dengan biaya Rp240.000 |
|---|---|---|
| Uang diterima | Rp12.000.000 | Rp11.760.000 |
| Cicilan per bulan | Rp1.120.000 | Rp1.120.000 |
| Bunga efektif per bulan | ±1,79% | ±2,12% |
| Per tahun (x12) | ±21,46% | ±25,40% |

## Contoh 2: cicilan 0%
Harga Rp12.000.000. Bayar tunai dapat diskon Rp600.000. Cicilan 0% selama 12 bulan dikenai admin Rp200.000 di awal.

Hasilnya setara bunga **±1,08% per bulan (±12,93% per tahun)**.

## Metode
Bunga efektif adalah nilai `r` yang memenuhi:

`nilai pinjaman = cicilan × (1 − (1 + r)^−tenor) / r`

- Pinjaman biasa: nilai pinjaman = pokok − biaya
- Cicilan 0%: nilai pinjaman = harga − diskon tunai − admin

## Asumsi dan batasan
- Cicilan tetap, dibayar di akhir tiap bulan
- Biaya dan admin dibayar atau dipotong di awal
- Belum menghitung asuransi dan denda

## Rencana
- [x] Konversi bunga flat ke efektif
- [x] Biaya admin dan provisi
- [x] Perbandingan cicilan 0% dengan diskon tunai
- [ ] Kalkulator web

_Edukasi, bukan nasihat keuangan pribadi._
