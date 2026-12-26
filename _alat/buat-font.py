# Membuat font "Tanjung Tanah": huruf Incung (Kerinci) yang ditaruh pada kode Unicode Rejang (U+A930–U+A95F).
# Tanjung Tanah adalah Versi Modifikasi (SIL Open Font License 1.1) dari font Incoung karya Ridwan Maulana
# (Writing Tradition Project, bit.ly/Font_MenulisTradisi); berkas aslinya ada di _alat/sumber/.
# Font asli menaruh aksara di slot huruf Latin (k = ka, i = tanda i, ...). Di sini glifnya dipindah ke kode Unicode,
# slot Latin dibuang, dan ditambah jangkar GPOS agar tanda vokal atas/bawah tepat di tengah huruf.
# Incung belum ada di Unicode; Rejang adalah aksara saudaranya dengan struktur yang sama (huruf dasar,
# huruf prenasal mba ngga nda nyja, tanda vokal, tanda akhir ng dan h, virama), jadi teks dari situs ini
# tetap terbaca sebagai aksara Rejang di tempat lain.
# Gugus Incung yang tidak ada di Rejang (mpa, nta, nyca, ngha, ngsa; proposal awal L2/16-074) disimpan sebagai
# huruf + virama + huruf dan digabung menjadi satu bentuk lewat ligatur. Glif "Ngka" (K) font asli adalah
# KERINCI LETTER NGHA dalam L2/16-074.
# Ragam huruf dan tanda memakai huruf dasar + pemilih variasi (cmap format 14):
#   ka+FE00, ca+FE00 (bentuk ca dalam L2/16-074), ra+FE00, tanda i+FE00 / +FE01 (alternate vowel sign i),
#   virama+FE00 (alternate sign virama).
# "Incoung" adalah Reserved Font Name milik font asli, jadi font turunan ini memakai nama lain: Tanjung Tanah
# (naskah Undang-Undang Tanjung Tanah, yang dua halaman terakhirnya ditulis dengan aksara Incung).
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, psMat, os, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
f = fontforge.open(os.path.join(AKAR, '_alat', 'sumber', 'Incoung-Regular.ttf'))
f.em = 1000               # skala ulang dari 2048
f.is_quadratic = False    # kerja dengan kurva kubik; diubah lagi saat dibuat TTF
SKRIP = (('DFLT', ('dflt',)), ('rjng', ('dflt',)))
JARAK = 45                # jarak jangkar dari tepi huruf
TINGGI = 490              # tinggi badan huruf font asli (1000/2048 em)

# Slot Latin font asli (lihat bagan "Huruf – Aksara – Keyboard") → kode Unicode Rejang
HURUF = {'k': 0xA930, 'g': 0xA931, 'N': 0xA932, 't': 0xA933, 'd': 0xA934, 'n': 0xA935, 'p': 0xA936, 'b': 0xA937,
         'm': 0xA938, 'c': 0xA939, 'j': 0xA93A, 'Y': 0xA93B, 's': 0xA93C, 'r': 0xA93D, 'l': 0xA93E, 'y': 0xA93F,
         'w': 0xA940, 'h': 0xA941, 'B': 0xA942, 'G': 0xA943, 'D': 0xA944, 'J': 0xA945, 'a': 0xA946}
BERJARAK = {'i': 0xA947, 'H': 0xA952, 'x': 0xA953}                                        # tanda i (di kanan), h, virama
TANDA = {'u': (0xA948, 'bawah'), 'e': (0xA949, 'atas'), 'o': (0xA94B, 'bawah'), 'M': (0xA94F, 'atas')}   # u, e, o, ng
VARIASI = {'q': (0xA930, 0xFE00, 'ka.alt'), 'Q': (0xA939, 0xFE00, 'ca.alt'), 'R': (0xA93D, 0xFE00, 'ra.alt'),
           'I': (0xA947, 0xFE00, 'vokal-i.alt1'), 'L': (0xA947, 0xFE01, 'vokal-i.alt2'), 'X': (0xA953, 0xFE00, 'virama.alt')}
# Gugus: slot Latin → urutan kode (huruf, virama, huruf)
GUGUS = {'P': ('mpa', (0xA938, 0xA953, 0xA936)), 'T': ('nta', (0xA935, 0xA953, 0xA933)),
         'C': ('nyca', (0xA93B, 0xA953, 0xA939)), 'K': ('ngha', (0xA932, 0xA953, 0xA941)),
         'S': ('ngsa', (0xA932, 0xA953, 0xA93C))}


def nama_kode(u):
    return 'rjng%04X' % u


def salin(dari, nama):
    f.selection.select(('unicode',), ord(dari)); f.copy()
    g = f.createChar(-1, nama)
    f.selection.select(nama); f.paste()
    g.unicode = -1
    return g


f.addLookup('gugus', 'gsub_ligature', (), (('rclt', SKRIP),))
f.addLookupSubtable('gugus', 'gugus-1')
f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')


def jangkar_dasar(g):
    x0, y0, x1, y1 = g.boundingBox()
    g.glyphclass = 'baseglyph'
    g.addAnchorPoint('atas', 'base', (x0 + x1) / 2, max(y1, TINGGI) + JARAK)
    g.addAnchorPoint('bawah', 'base', (x0 + x1) / 2, min(y0, 0) - JARAK)


BARU = []
for ch, kode in list(HURUF.items()) + list(BERJARAK.items()):
    g = salin(ch, nama_kode(kode)); g.unicode = kode; jangkar_dasar(g); BARU.append(g.glyphname)
for ch, (kode, vs, nama) in VARIASI.items():
    g = salin(ch, nama); g.altuni = ((kode, vs, 0),); jangkar_dasar(g); BARU.append(nama)
for ch, (kode, jangkar) in TANDA.items():
    g = salin(ch, nama_kode(kode)); g.unicode = kode
    x0, y0, x1, y1 = g.boundingBox()
    # Font asli menggeser tanda ke kiri (ke atas/bawah huruf sebelumnya). Di sini tanda dipusatkan di x = 0;
    # tanda atas bertumpu pada jangkar, tanda bawah menggantung dari jangkar.
    g.transform(psMat.translate(-(x0 + x1) / 2, -y0 if jangkar == 'atas' else -y1))
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)
    BARU.append(g.glyphname)
for ch, (nama, urut) in GUGUS.items():
    g = salin(ch, nama); jangkar_dasar(g); BARU.append(nama)
    g.addPosSub('gugus-1', tuple(nama_kode(u) for u in urut))


def lingkar(pen, x, y, r):
    k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()


# Lingkaran putus-putus untuk menampilkan tanda sendirian (tidak ada di font asli)
g = f.createChar(0x25CC, 'uni25CC'); pen = g.glyphPen()
for t in range(12): lingkar(pen, 210 + 150 * math.cos(t * 0.5236), 245 + 150 * math.sin(t * 0.5236), 17)
pen = None; g.width = 420; jangkar_dasar(g); BARU.append('uni25CC')

# Buang slot Latin dan fitur font asli (pecahan, ligatur Latin)
for l in list(f.gsub_lookups):
    if l != 'gugus': f.removeLookup(l)
SIMPAN = set(BARU) | {'.notdef', 'space'}
for g in list(f.glyphs()):
    if g.glyphname not in SIMPAN: f.removeGlyph(g)
for kode, nama, lebar in [(0xA0, 'uni00A0', 300), (0x200B, 'uni200B', 0), (0x200C, 'uni200C', 0), (0x200D, 'uni200D', 0),
                          (0xFE00, 'uniFE00', 0), (0xFE01, 'uniFE01', 0)]:
    g = f.createChar(kode, nama); g.width = lebar
for g in f.glyphs():
    if g.glyphname == 'space': g.width = 300

f.fontname, f.familyname, f.fullname = 'TanjungTanah-Regular', 'Tanjung Tanah', 'Tanjung Tanah Regular'
f.version = '1.0'
f.copyright = ('Copyright (c) 2016-2023, Ridwan Maulana (bit.ly/Font_MenulisTradisi), with Reserved Font Name Incoung. '
               'Copyright (c) 2026, Mahesa Muhammad Elba (aksara.terus.in/incung): Tanjung Tanah, a modified version moved to the Unicode Rejang block.')
nama = [x for x in f.sfnt_names if x[1] == 'Trademark']
f.sfnt_names = tuple(nama) + (
    ('English (US)', 'Copyright', f.copyright),
    ('English (US)', 'Family', 'Tanjung Tanah'), ('English (US)', 'SubFamily', 'Regular'),
    ('English (US)', 'Fullname', 'Tanjung Tanah Regular'), ('English (US)', 'PostScriptName', 'TanjungTanah-Regular'),
    ('English (US)', 'Version', 'Version 1.0'),
    ('English (US)', 'Designer', 'Ridwan Maulana (original glyphs); Mahesa Muhammad Elba (Unicode Rejang encoding, ligatures, variation sequences, mark positioning)'),
    ('English (US)', 'Vendor URL', 'https://aksara.terus.in/incung/'),
    ('English (US)', 'License', 'This Font Software is licensed under the SIL Open Font License, Version 1.1.'),
    ('English (US)', 'License URL', 'https://openfontlicense.org'),
)
f.selection.all(); f.round()
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'TanjungTanah-Regular.' + ext))
print('font selesai', len([g for g in f.glyphs()]))
