# Alih Aksara Incung

Kode sumber situs **[aksara.terus.in/incung](https://aksara.terus.in/incung/)**: alat gratis untuk menulis aksara Incung (surat incung), aksara Kerinci dari dataran tinggi Jambi.

Aksara Incung **belum ada di Unicode** (baru ada proposal awal L2/16-074 oleh Anshuman Pandey, 2016). Karena itu situs ini menulis Incung dengan **kode Unicode Rejang**, aksara saudaranya yang strukturnya sama. Font **Tanjung Tanah** buatan situs ini menampilkan kode itu dengan bentuk huruf Incung. Teks yang disalin ke tempat lain tampil sebagai aksara Rejang.

- **Alih aksara**: ubah tulisan Latin ke aksara Incung dan sebaliknya. Tanda vokal i, u, e, o; tanda akhir ng dan h; konsonan akhir lain diberi virama; gugus sengau di depan vokal menjadi huruf gugus.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Incung, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Kerinci**: semboyan, adat, kesenian, dan alam Kerinci.

## Font Tanjung Tanah

| Kode Rejang | Incung |
|---|---|
| U+A930–U+A941 | 18 huruf dasar (ka ga nga ta da na pa ba ma ca ja nya sa ra la ya wa ha) |
| U+A942–U+A945 | mba, ngga, nda, nyja |
| U+A946 | huruf a (pembawa vokal) |
| U+A947, U+A948, U+A949, U+A94B | tanda vokal i, u, e, o |
| U+A94F, U+A952 | tanda akhir ng, h |
| U+A953 | virama |

Gugus yang tidak ada di Rejang disimpan sebagai huruf + virama + huruf dan digabung lewat ligatur `rclt`: ma+virama+pa = mpa, na+virama+ta = nta, nya+virama+ca = nyca, nga+virama+ha = ngha, nga+virama+sa = ngsa. Kode Rejang lain (ai, au, eu, ea, n, r, tanda bagian) ditampilkan dengan Noto Sans Rejang.

Ragam huruf dan tanda dari font asli memakai pemilih variasi (cmap format 14): ka+FE00, ca+FE00 (bentuk ca dalam L2/16-074), ra+FE00, tanda i+FE00 dan +FE01, virama+FE00.

Glifnya berasal dari font **Incoung** karya Ridwan Maulana ([Writing Tradition Project](https://bit.ly/Font_MenulisTradisi), SIL Open Font License 1.1), yang aslinya menaruh aksara di slot huruf Latin; berkas asli beserta OFL.txt dan FONTLOG.txt-nya ada di `_alat/sumber/`. Bentuknya sama dengan tabel proposal awal Unicode Kerinci (Pandey 2016, L2/16-074). Tanjung Tanah adalah Versi Modifikasinya: glif dipindah ke kode Rejang, gugus digabung lewat ligatur, dan ditambah jangkar tanda vokal. Karena "Incoung" adalah Reserved Font Name, font turunan ini diberi nama Tanjung Tanah. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraIncung.alihAksara(teks)`, `AksaraIncung.analisis(teks)`, `AksaraIncung.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-incung.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Tanjung Tanah** (turunan font Incoung karya Ridwan Maulana): SIL Open Font License 1.1
- **Font Noto Sans Rejang**: SIL Open Font License 1.1, © The Noto Project Authors

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
