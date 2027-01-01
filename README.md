# hitung-kredit-id

![Tes](https://github.com/finansial-insight/hitung-kredit-id/actions/workflows/tes.yml/badge.svg)

Alat terbuka untuk menghitung biaya kredit yang sebenarnya.

**[Buka kalkulator](https://finansial-insight.github.io/hitung-kredit-id/)**, bisa dipakai langsung dari HP.

## Fitur
| File | Fungsi |
|---|---|
| `index.html` | Kalkulator web |
| `bunga_flat.py` | Mengubah bunga flat menjadi bunga efektif |
| `biaya.py` | Memperhitungkan biaya admin dan provisi |
| `cicilan_nol.py` | Menghitung bunga tersembunyi pada cicilan 0% |

## Contoh
| Kasus (12 bulan, Rp12.000.000) | Bunga efektif per bulan | Per tahun (x12) |
|---|---|---|
| Bunga flat 1% | ±1,79% | ±21,46% |
| Bunga flat 1% + biaya Rp240.000 | ±2,12% | ±25,40% |
| Cicilan 0%, diskon tunai Rp600.000, admin Rp200.000 | ±1,08% | ±12,93% |

## Metode
Bunga efektif adalah nilai `r` yang memenuhi:

`nilai pinjaman = cicilan × (1 − (1 + r)^−tenor) / r`

- Pinjaman: nilai pinjaman = pokok − biaya
- Cicilan 0%: nilai pinjaman = harga − diskon tunai − admin

## Asumsi dan batasan
- Cicilan tetap, dibayar di akhir tiap bulan
- Biaya dan admin dibayar atau dipotong di awal
- Belum menghitung asuransi dan denda
- Tes otomatis memeriksa kode Python, belum kalkulator web

_Edukasi, bukan nasihat keuangan pribadi._
