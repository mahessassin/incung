# Membuat font "Tanjung Tanah": huruf Incung (Kerinci) yang ditaruh pada kode Unicode Rejang (U+A930–U+A95F).
# Incung belum ada di Unicode; Rejang adalah aksara saudaranya dengan struktur yang sama (huruf dasar,
# huruf prenasal mba ngga nda nyja, tanda vokal, tanda akhir ng dan h, virama), jadi teks dari situs ini
# tetap terbaca sebagai aksara Rejang di tempat lain.
# Gugus Incung yang tidak ada di Rejang (mpa, nta, nyca, ngha, ngsa) disimpan sebagai huruf + virama + huruf
# dan digabung menjadi satu bentuk lewat ligatur.
# Bentuk huruf mengikuti tabel dalam proposal awal Unicode Kerinci (Pandey 2016, L2/16-074),
# yang diambil dari naskah (Voorhoeve 1970, Westenenk 1922), digambar ulang dengan goresan bulat.
# Nama font dari naskah Undang-Undang Tanjung Tanah, yang dua halaman terakhirnya ditulis dengan aksara Incung.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, psMat, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 58
H = 480              # tinggi badan huruf
SISI = 50
MIRING = math.radians(9)   # Incung = "miring": semua huruf dicondongkan sedikit

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'TanjungTanah-Regular', 'Tanjung Tanah', 'Tanjung Tanah Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 850, 250
f.os2_winascent, f.os2_windescent = 950, 350
f.hhea_ascent, f.hhea_descent = 950, -350
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 850, -250, 0
SKRIP = (('DFLT', ('dflt',)), ('rjng', ('dflt',)))


def C(x1, y1, x2, y2, x, y):
    return ('c', x1, y1, x2, y2, x, y)


def gambar(g, jalur, tebal=TEBAL, titik_=()):
    lapis = fontforge.layer()
    for gores in jalur:
        c = fontforge.contour()
        c.moveTo(*gores[0])
        for t in gores[1:]:
            if t[0] == 'c': c.cubicTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: c.lineTo(*t)
        lapis += c
    if jalur:
        lapis = lapis.stroke('circular', tebal, 'round', 'round')
    for x, y, r in titik_:
        k = r * 0.5523
        c = fontforge.contour()
        c.moveTo(x, y + r)
        c.cubicTo((x + k, y + r), (x + r, y + k), (x + r, y)); c.cubicTo((x + r, y - k), (x + k, y - r), (x, y - r))
        c.cubicTo((x - k, y - r), (x - r, y - k), (x - r, y)); c.cubicTo((x - r, y + k), (x - k, y + r), (x, y + r))
        c.closed = True
        lapis += c
    g.layers['Fore'] = g.layers['Fore'] + lapis
    g.removeOverlap()
    g.transform(psMat.skew(MIRING))


# ---------------- Huruf (kode Rejang); koordinat tegak, lalu dicondongkan ----------------
KA_ = [[(0, 0), (0, H), (250, H), (250, 330)]]
GA_ = [[(0, 0), (190, H), (310, 330)]]
NA_ = [[(0, 300), (70, H), (170, 240), (250, H), (270, 0)]]
PA_ = [[(0, 230), (80, 0), (330, H)]]
HA_ = [[(0, 0), (0, H), (170, H), (170, 250), (330, 300)]]
CA_ = [[(0, H), (170, 150), C(215, 70, 190, 0, 130, 0), C(70, 0, 45, 70, 90, 150), (260, H)]]
NYA_ = [[(0, 0), (90, H), (180, 0), (270, H), (360, 0), (450, H)]]
KONS = {
    'ka':   (0xA930, KA_),
    'ga':   (0xA931, GA_),
    'nga':  (0xA932, [[(0, 0), (100, H), (210, 0), (310, H)], [(400, 0), (500, H)]]),
    'ta':   (0xA933, [[(0, 170), (300, 290)]]),
    'da':   (0xA934, [[(270, H), (20, 440), (0, 240), (250, 220), (240, 0)]]),
    'na':   (0xA935, NA_),
    'pa':   (0xA936, PA_),
    'ba':   (0xA937, [[(0, 330), (0, 430), (330, H)], [(170, 455), (150, 0)]]),
    'ma':   (0xA938, [[(0, 430), (40, H)], [(40, H), (110, 0), (220, 360), (300, 0), (420, H)]]),
    'ca':   (0xA939, CA_),
    'ja':   (0xA93A, [[(0, 0), (60, H), (155, 170), (250, H), (320, 0)]]),
    'nya':  (0xA93B, NYA_),
    'sa':   (0xA93C, [[(0, 140), (300, 240)], [(20, 300), (320, 400)]]),
    'ra':   (0xA93D, [[(0, H), (150, H), (70, 0)], [(180, H), (200, 40), (330, 80)]]),
    'la':   (0xA93E, [[(0, 420), (150, H), (60, 60), (240, 0)]]),
    'ya':   (0xA93F, [[(0, H), (100, 0), (200, 380), (300, 0), (400, H)]]),
    'wa':   (0xA940, [[(0, 200), (320, 320)], [(180, H), (130, 0)]]),
    'ha':   (0xA941, HA_),
    'mba':  (0xA942, [[(0, 230), (70, 0), (280, H)], [(300, 0), (430, H), (530, 300)]]),
    'ngga': (0xA943, [[(0, 0), (100, H), (210, 0), (310, H)], [(360, 0), (480, H), (590, 300)]]),
    'nda':  (0xA944, NA_ + [[(80, 0), (330, H)]]),
    'nyja': (0xA945, [[(0, 0), (80, 210), (160, 0), (240, 210), (320, 0), (400, 210)], [(0, 270), (80, H), (160, 270), (240, H), (320, 270), (400, H)]]),
    'a':    (0xA946, [[(0, H), (0, 0), (280, H), (280, 0)]]),
}
# Gugus yang tidak ada di Rejang: dibentuk dari huruf + virama + huruf
GUGUS = {
    'mpa':  (('ma', 'pa'), [[(0, 120), (0, H)], [(0, 300), (90, 0), (340, H)], [(90, 0)]]),
    'nta':  (('na', 'ta'), [[(0, 200), (0, 0), (260, 30), (280, 330)]]),
    'nyca': (('nya', 'ca'), [[(0, 330), (90, 440)], [(60, 250), (150, 360)], [(120, 170), (290, H)], [(150, 230), C(200, 140, 180, 60, 120, 60), C(60, 60, 50, 140, 100, 200), (210, 330)]]),
    'ngha': (('nga', 'ha'), [[(0, 230), (70, 0), (160, H), (330, H), (330, 250), (480, 300)]]),
    'ngsa': (('nga', 'sa'), [[(0, 80), (300, 160)], [(10, 220), (310, 300)], [(20, 360), (320, 440)]]),
}


def huruf(nama, kode, jalur):
    g = f.createChar(kode, nama)
    gambar(g, jalur)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(SISI - x0, 0))
    g.width = int(x1 - x0 + 2 * SISI)
    cx = g.width / 2
    g.addAnchorPoint('atas', 'base', cx + 30, max(y1, H) + 50)
    g.addAnchorPoint('bawah', 'base', cx - 20, min(y0, 0) - 50)
    g.glyphclass = 'baseglyph'
    return g


f.addLookup('gugus', 'gsub_ligature', (), (('rclt', SKRIP),))
f.addLookupSubtable('gugus', 'gugus-1')
f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')

for nama, (kode, jalur) in KONS.items():
    huruf(nama, kode, jalur)


# ---------------- Tanda ----------------
def tanda(kode, nama, jangkar, jalur, tebal=TEBAL * 0.85):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal)
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)
    return g

def berjarak(kode, nama, jalur, tebal=TEBAL * 0.9, sisi=30):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(sisi - x0, 0))
    g.width = int(x1 - x0 + sisi + SISI)
    g.glyphclass = 'baseglyph'
    g.addAnchorPoint('atas', 'base', g.width / 2, H + 50)
    g.addAnchorPoint('bawah', 'base', g.width / 2, -50)
    return g

berjarak(0xA947, 'vokal-i', [[(0, 380), (190, 120)], [(0, 120), (190, 380)], [(190, 380), C(300, 380, 300, 120, 190, 120)]])   # i: silang berkait di kanan
tanda(0xA948, 'vokal-u', 'bawah', [[(10, -10), (-20, -170)]])                                     # u: coret pendek di bawah
tanda(0xA949, 'vokal-e', 'atas', [[(-75, 0), (0, 95), (75, 0)]])                                  # e: tanda ^ di atas
tanda(0xA94B, 'vokal-o', 'bawah', [[(-80, -20), C(-70, -130, 70, -130, 80, -20)]])                # o: mangkuk kecil di bawah
tanda(0xA94F, 'akhir-ng', 'atas', [[(0, 0), (15, 130)]])                                          # ng: coret tegak di atas
berjarak(0xA952, 'akhir-h', [[(0, 60), (0, 420)], [(110, 60), (110, 420)]])                      # h: dua garis tegak
berjarak(0xA953, 'virama', [[(0, 60), (0, 420)]])                                                 # virama: satu garis tegak

for nama, (urut, jalur) in GUGUS.items():
    g = f.createChar(-1, nama)
    gambar(g, jalur)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(SISI - x0, 0))
    g.width = int(x1 - x0 + 2 * SISI)
    g.addAnchorPoint('atas', 'base', g.width / 2 + 30, max(y1, H) + 50)
    g.addAnchorPoint('bawah', 'base', g.width / 2 - 20, -50)
    g.glyphclass = 'baseglyph'
    g.addPosSub('gugus-1', (urut[0], 'virama', urut[1]))

# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC')
gambar(g, [], titik_=[(260 + 150 * math.cos(t * 0.5236), 240 + 150 * math.sin(t * 0.5236), 18) for t in range(12)])
g.transform(psMat.skew(-MIRING))
g.width = 520; g.glyphclass = 'baseglyph'
g.addAnchorPoint('atas', 'base', 280, H + 50); g.addAnchorPoint('bawah', 'base', 250, -50)

for kode, lebar in [(0x20, 300), (0xA0, 300), (0x200B, 0), (0x200C, 0), (0x200D, 0)]:
    g = f.createChar(kode); g.width = lebar

f.selection.all(); f.round(); f.canonicalContours(); f.canonicalStart()
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'TanjungTanah-Regular.' + ext))
print('font selesai', len([g for g in f.glyphs()]))
