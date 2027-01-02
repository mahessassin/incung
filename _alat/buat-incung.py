# Bangun ~/alih-aksara-incung/index.html dari halaman Jawa (mengikuti buat-rejang.py)
# Aksara Incung ditulis dengan kode Unicode Rejang dan ditampilkan dengan font Tanjung Tanah
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def incung(*teks, spasi=True):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(SUHAT, JUDUL, TERIMA, SEMBOYAN, HURUF_A, TANDA_A, NGIMBANG_A, AKHIR_A, TANYA_A, GAMBAR_A) = incung(
    'Suhat Incoung', 'Aksara Incung', 'Terima kasih', 'Kerinci', 'Huruf', 'Tanda vokal', 'Gugus', 'Tanda akhir', 'Tanya jawab', 'Gambar')
C_TIP, C_KERINCI, C_RUMAH, C_TEMPAT, C_MANDI, C_IA, C_SIULAK, C_LINTAS, C_KINCAI = incung('tip', 'Kerinci', 'rumah', 'tempat', 'mandi', 'ia', 'Siulak', 'lintas', 'Kincai')
KA = 'ꤰ'
LANG = 'kvr-Rjng'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Incung (surat incung, aksara Kerinci) secara langsung, lengkap dengan tanda vokal, tanda akhir, virama, huruf gugus, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Incung · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Incung Online: Latin ke Aksara Incung (Kerinci) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Incung: Latin ⇄ aksara Kerinci')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/incung')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/incung'")
s = s.replace('aksara-jawa.png', 'aksara-incung.png')
rep('content="#efe5d6" media', 'content="#f3e8dc" media')
rep('content="#1e1712" media', 'content="#1d140d" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Incung: tulisan {JUDUL} pada naskah daluang"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/TanjungTanah-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Incung (surat incung, aksara Kerinci) dari Kerinci dan Sungai Penuh, Jambi, dan sebaliknya. Incung belum ada di Unicode, jadi ditulis dengan kode Unicode Rejang dan ditampilkan dengan font Tanjung Tanah buatan sendiri. Ada tanda vokal i, u, e, o, tanda akhir ng dan h, virama, huruf gugus mba, ngga, nda, nyja, mpa, nta, nyca, ngha, ngsa, uraian tiap suku kata, editor gambar, serta kata-kata Kerinci. Tampilannya berwarna jingga kunyit, dengan bilah bambu bertulis aksara Incung yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Incung';src:url('fonts/TanjungTanah-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:125%;unicode-range:U+25CC,U+A930-A949,U+A94B,U+A94F,U+A952-A953}\n"
       "@font-face{font-family:'Aksara Incung';src:url('fonts/NotoSansRejang-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+A94A,U+A94C-A94E,U+A950-A951,U+A95F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Incung'")
s = s.replace('"Aksara Jawa"', '"Aksara Incung"')

# Palet jingga kunyit dan krem bambu
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#f3e8dc,#1d140d);--g1:light-dark(#dcb796,#6f4a2c);--g2:light-dark(#e5c8ad,#5a3c24);--g3:light-dark(#eed8c4,#46301d);--g4:light-dark(#f4e4d6,#332316);\n'
       ' --aksen:light-dark(#a8530f,#f2a865);\n'
       ' --lempeng-garis:light-dark(#3a2414,#f0d9bd);--lempeng-isi:light-dark(#f0deb0,#3d301f);--kilau:light-dark(#ffffff,#f7e6cc);--bulan:light-dark(#f8efe6,#261a11);--aksen-ink:light-dark(#ffffff,#1d0f04);\n'
       ' --kayu:light-dark(#b8954c,#7f6533);--tali:light-dark(#6e3b1c,#d9a072);\n'
       ' --bg:light-dark(#fbf7f3,#140e09);--card:light-dark(#fffdfa,#1e1610);--ink:light-dark(#2e1f14,#f1e7dd);\n'
       ' --soft:light-dark(#756254,#bba899);--line:light-dark(#ecdfd2,#3a2c21);--hover:light-dark(#f7ece2,#2a1f16);\n'
       ' --aks:light-dark(#2e1f14,#f6ece2);')
for a, b in [('#3a2717', '#2e1f14'), ('%233a2717', '%232e1f14'), ('#8b5a2b', '#a8530f'), ('#e0b787', '#f2a865'),
             ('#6e4520', '#3a2414'), ('#f8f1e6', '#f9f1e8')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "bambu: ['#efe0b8', '#d6bd84']")
rep("sogan: ['#5a3518', '#26140a']", "kunyit: ['#b8611a', '#5e2c08']")
s = s.replace("['#a8530f', 'soga']", "['#a8530f', 'jingga kunyit']").replace("['#2e1f14', 'cokelat sogan']", "['#2e1f14', 'tinta gelap']")

# ---------------- Hero: naskah daluang bertulis aksara Incung ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 640px}\n'
    '.lempeng-svg text{font-family:\'Aksara Incung\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan di naskah daluang: dua baris di tiap halaman, mengikuti lengkung kertas
BARIS = incung('Allah subhanahu wa taala', 'Mahesa Muhammad Elba', 'Sakti Alam Kerinci', 'Suhat Incoung', spasi=False)
KIRI_H = 'M0,-6 C-62,-30 -146,-26 -206,-6 L-212,214 C-146,196 -62,198 0,222 Z'
KANAN_H = 'M0,-6 C62,-30 146,-26 206,-6 L212,214 C146,196 62,198 0,222 Z'
def jalur_baris(k):
    sisi = -1 if k < 2 else 1; y = (58, 132)[k % 2]
    x0, x1 = (-192, -16) if sisi < 0 else (16, 192)
    c = y - 18
    return f'M{x0},{y + (6 if sisi < 0 else -8)} C{x0 + 60},{c} {x1 - 60},{c} {x1},{y + (-8 if sisi < 0 else 6)}'
JALUR = ''.join(f'<path id="baris{k}" d="{jalur_baris(k)}"/>' for k in range(4))
TULISAN = ''.join(f'<text font-size="21" textLength="170" lengthAdjust="spacingAndGlyphs"><textPath href="#baris{k}">{BARIS[k]}</textPath></text>' for k in range(4))
SERAT = ''.join(f'<path d="M{x},{y} l{l},{d}" stroke="var(--kayu)" stroke-width="1.2" opacity=".35" stroke-linecap="round"/>'
                for x, y, l, d in ((-180, 20, 40, -2), (-120, 100, 56, 1), (-170, 176, 38, -1), (-70, 168, 44, 2), (40, 24, 50, -2),
                                   (120, 98, 44, 1), (60, 176, 52, -1), (150, 170, 30, 2), (-96, 30, 30, 1), (140, 30, 28, -1)))
BENTUK = f'<path d="{KIRI_H}"/><path d="{KANAN_H}"/>'
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="bentuk-naskah">{BENTUK}</clipPath>
      {JALUR}
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="370" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,560 C360,546 410,574 470,560 S560,548 600,558"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Naskah daluang terbuka, seperti Kitab Undang-Undang Tanjung Tanah dari Kerinci.
           Tulisan: nama Allah Subhanahu wa Ta'ala, nama pembuat "Mahesa Muhammad Elba", "Sakti Alam Kerinci", dan "Suhat Incoung" (surat incung). -->
      <g id="lempeng" role="presentation">
        <g transform="translate(238 336) rotate(-10) scale(.98)">
          <!-- sampul di bawah halaman -->
          <path d="M0,4 C-66,-20 -150,-16 -218,4 L-224,232 C-150,214 -66,216 0,240 C66,216 150,214 224,232 L218,4 C150,-16 66,-20 0,4 Z" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.6" stroke-linejoin="round"/>
          <path d="M-212,214 C-146,196 -62,198 0,222 C62,198 146,196 212,214 L214,222 C146,204 62,206 0,230 C-62,206 -146,204 -214,222 Z" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="1.2" opacity=".9"/>
          <path d="{KIRI_H}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.6" stroke-linejoin="round"/>
          <path d="{KANAN_H}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.6" stroke-linejoin="round"/>
          <path d="M0,-6 L0,222" stroke="var(--lempeng-garis)" stroke-width="1.6" opacity=".55"/>
          <path d="M-2,-4 C-10,60 -10,160 -2,220 M2,-4 C10,60 10,160 2,220" fill="none" stroke="var(--kayu)" stroke-width="6" opacity=".25"/>
          {SERAT}
          {TULISAN}
          <g clip-path="url(#bentuk-naskah)"><rect x="-240" y="-60" width="480" height="320" fill="url(#kilau)" opacity=".9" transform="rotate(10)"/></g>
          <!-- pita penanda -->
          <path d="M4,-8 C8,80 2,200 14,300" fill="none" stroke="var(--tali)" stroke-width="5" stroke-linecap="round"/>
          <path d="M14,300 l-9,22 M14,300 l9,21" stroke="var(--tali)" stroke-width="4" stroke-linecap="round"/>
        </g>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: naskah memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik naskah: kilau menyapu halaman")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 620;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Incung';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../rejang/" title="Alih aksara Rejang">Aksara Rejang</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Incung</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#semboyan">Kerinci</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SUHAT}</span> Suhat Incoung</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Incung</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#semboyan">Kerinci</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../rejang/">Aksara Rejang</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Kerinci dari dataran tinggi Jambi. Ketik dalam huruf Latin, aksara Incung langsung muncul, lengkap dengan tanda vokal, tanda akhir, dan huruf gugus. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi situs ini memakai kode aksara Rejang, saudaranya.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Aksara Incung").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Incung di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datang di Bumi Sakti Alam Kerinci.
Aksara Incung ditulis miring.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Incung yang disalin dari situs ini (atau teks aksara Rejang). Huruf tanpa tanda vokal dibaca a; tanda e dibaca e, betulkan sendiri bila sebenarnya é.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Aksara Incung tidak memakai pasangan. Bunyi <b>ng</b> dan <b>h</b> di akhir suku kata punya tanda sendiri: <b>rumah</b> → <span class="aks">{C_RUMAH}</span>; konsonan akhir lain dimatikan dengan <b>virama</b> <span class="aks">꥓</span>: <b>tip</b> → <span class="aks">{C_TIP}</span>. '
       f'<b>e</b> dan <b>é</b> sama-sama memakai tanda e: <b>Kerinci</b> → <span class="aks">{C_KERINCI}</span>. '
       f'Gugus <b>mb ngg nd nj mp nt nc ngh ngs</b> di depan vokal menjadi huruf gugus: <b>mandi</b> → <span class="aks">{C_MANDI}</span>, <b>tempat</b> → <span class="aks">{C_TEMPAT}</span>. Beri petik untuk memisahkan, misalnya <b>tan\'ta</b>. Angka tetap 0–9.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Incung</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Incung di aplikasi lain?</b> Teks yang disalin memakai kode aksara Rejang. Di perangkat lain tampil sebagai aksara Rejang, atau sebagai Incung bila font Tanjung Tanah dipasang. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/TanjungTanah-Regular.ttf" download>Unduh font Tanjung Tanah</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Incung',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, VOKAL, AKHIR, A, VIRAMA, NAMA_VOKAL, NAMA_AKHIR } = window.AksaraIncung;")
s = s.replace("'aksj-'", "'aksic-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Incung')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Incung';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Incung' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'kvr-Rjng' : 'kvr';\n    latin.lang = a === 'maju' ? 'kvr' : 'kvr-Rjng';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Kerinci', 'Sungai Penuh', 'Kincai', 'Siulak', 'Kayu Aro', 'Semurup', 'Hiang', 'Lempur', 'Tanjung Tanah'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const NAMA_K = { ng: 'nga', ny: 'nya', mb: 'mba', ngg: 'ngga', nd: 'nda', nj: 'nyja', mp: 'mpa', nt: 'nta', nc: 'nyca', ngh: 'ngha', ngs: 'ngsa' };
  const DASAR = ['k', 'g', 'ng', 't', 'd', 'n', 'p', 'b', 'm', 'c', 'j', 'ny', 'r', 'l', 'y', 'w', 's', 'h'];
  $('g-wyanjana').innerHTML = DASAR.map(l => tile(KONS[l], NAMA_K[l] || l + 'a')).join('') + tile(A, 'a', 'huruf vokal');
  $('g-ngimbang').innerHTML = ['mb', 'ngg', 'nd', 'nj', 'mp', 'nt', 'nc', 'ngh', 'ngs'].map(l => tile(KONS[l], NAMA_K[l], `${l} di depan vokal`, NAMA_K[l])).join('');
  $('g-sandhangan').innerHTML = ['i', 'u', 'e', 'o'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/^tanda \S+ ?/, '').replace(/[()]/g, ''))).join('');
  $('g-akhir').innerHTML = ['ng', 'h'].map(f => tile(KONS.k + AKHIR[f], 'ka' + f, NAMA_AKHIR[f].replace(/^tanda \S+ ?/, '').replace(/[()]/g, ''))).join('')
    + tile(KONS.k + VIRAMA, 'k', 'virama');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin dengan kode aksara Rejang. Pasang font Tanjung Tanah agar tampil sebagai Incung, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Semboyan (pengganti paribasan) ----------------
SEMBOYAN_DATA = [
    {'l': 'Sakti Alam Kerinci', 'a': 'Semboyan Kabupaten Kerinci, Jambi.',
     's': 'Semboyan daerah'},
    {'l': 'Suhat Incoung', 'a': 'Surat incung dalam bahasa Kerinci. Incoung berarti miring, karena hurufnya ditulis condong.',
     's': 'Bahasa Kerinci'},
    {'l': 'Kenduri Sko', 'a': 'Upacara adat terbesar di Kerinci untuk mengukuhkan para pemangku adat dan membersihkan benda pusaka, biasanya diadakan sesudah panen.',
     's': 'Adat Kerinci'},
    {'l': 'Tari Rangguk', 'a': 'Tari tradisional Kerinci; para penari mengangguk-angguk sambil menabuh rebana.',
     's': 'Kesenian Kerinci'},
    {'l': 'Gunung Kerinci', 'a': 'Gunung api tertinggi di Indonesia (3.805 m), di dalam Taman Nasional Kerinci Seblat.',
     's': 'Alam Kerinci'},
    {'l': 'Danau Kerinci', 'a': 'Danau di lembah Kerinci, di kaki Bukit Barisan.',
     's': 'Alam Kerinci'},
]
for k in SEMBOYAN_DATA:
    k['x'] = incung(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="kvr">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(SEMBOYAN_DATA))
SEMBOYAN_HTML = f'''<section class="kt" id="semboyan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{SEMBOYAN}</span> Alam Kerinci</p>
    <h2>Kata-kata Kerinci</h2>
    <p class="isi">Semboyan, adat, kesenian, dan alam Kerinci, ditulis dalam aksara Incung. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', SEMBOYAN_HTML)

SEMBOYAN_CSS = '''
/* Kata-kata Kerinci */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.8;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', SEMBOYAN_CSS + '\n/* Arah & uraian */')

SEMBOYAN_JS = '''<script>
{
  // Kata-kata Kerinci: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraIncung;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(DATA[f.dataset.i], { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in SEMBOYAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', SEMBOYAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda aksara Incung</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf diambil dari font Incoung karya Ridwan Maulana (Writing Tradition Project). Kodenya kode Unicode Rejang, karena Incung belum ada di Unicode.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>18 huruf dasar yang berbunyi a, ditambah huruf a untuk vokal di awal suku kata</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf gugus <span class="aks" aria-hidden="true">{NGIMBANG_A}</span><small>bunyi sengau berpasangan di depan vokal, ditulis dengan satu huruf</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Tanda vokal <span class="aks" aria-hidden="true">{TANDA_A}</span><small>i di kanan, e di atas, u dan o di bawah</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda akhir dan virama <span class="aks" aria-hidden="true">{AKHIR_A}</span><small>ng dan h di akhir suku kata; konsonan lain dimatikan dengan virama</small></h3>
  <div class="grid" id="g-akhir"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: A. Pandey, <a href="https://www.unicode.org/L2/L2016/16074-kerinci.pdf">Preliminary proposal to encode the Kerinci script in Unicode</a> (L2/16-074, 2016); '
               'daftar Script Encoding Initiative Berkeley; <a href="https://id.wikipedia.org/wiki/Aksara_Incung">Aksara Incung</a> (Wikipedia).')
FAQ = [
    ('Apa itu aksara Incung?',
     'Aksara Incung, disebut juga surat incung atau dalam bahasa Kerinci suhat incoung, adalah aksara orang Kerinci di dataran tinggi Jambi (Kabupaten Kerinci dan Kota Sungai Penuh). Incung berarti miring, karena hurufnya ditulis condong. Aksara ini termasuk keluarga aksara Brahmi dan berkerabat dengan aksara Rejang dan Lampung (rumpun surat ulu). Naskah Incung ditulis pada tanduk kerbau, bambu, kulit kayu, dan kertas, berisi tembo (silsilah dan asal-usul), aturan adat, mantra, dan pantun. Incung tertua yang diketahui ada di dua halaman terakhir naskah Undang-Undang Tanjung Tanah.',
     f'Aksara Incung, disebut juga <b>surat incung</b> atau dalam bahasa Kerinci <b>suhat incoung</b>, adalah aksara orang Kerinci di dataran tinggi Jambi (Kabupaten Kerinci dan Kota Sungai Penuh). <i>Incung</i> berarti miring, karena hurufnya ditulis condong. Aksara ini termasuk keluarga aksara Brahmi dan berkerabat dengan aksara <a href="../rejang/">Rejang</a> dan Lampung (rumpun surat ulu). Naskah Incung ditulis pada tanduk kerbau, bambu, kulit kayu, dan kertas, berisi tembo (silsilah dan asal-usul), aturan adat, mantra, dan pantun. Incung tertua yang diketahui ada di dua halaman terakhir naskah Undang-Undang Tanjung Tanah.'),
    ('Kenapa aksara Incung belum ada di Unicode?',
     'Unicode adalah standar huruf komputer. Incung baru diajukan lewat proposal awal oleh Anshuman Pandey pada 2016 (dokumen L2/16-074), dan proposal lengkapnya sedang disiapkan oleh Script Encoding Initiative. Karena itu situs ini menulis Incung dengan kode Unicode Rejang, aksara saudaranya yang strukturnya sama: huruf dasar, huruf sengau mba, ngga, nda, nyja, tanda vokal, tanda akhir ng dan h, serta virama. Font Tanjung Tanah buatan situs ini menampilkan kode itu dengan bentuk huruf Incung, dan menggabungkan gugus mpa, nta, nyca, ngha, ngsa yang tidak ada di Rejang. Teks yang disalin ke tempat lain tampil sebagai aksara Rejang, jadi tetap terbaca.',
     'Unicode adalah standar huruf komputer. Incung baru diajukan lewat proposal awal oleh Anshuman Pandey pada 2016 (dokumen L2/16-074), dan proposal lengkapnya sedang disiapkan oleh Script Encoding Initiative. Karena itu situs ini menulis Incung dengan <b>kode Unicode Rejang</b>, aksara saudaranya yang strukturnya sama: huruf dasar, huruf sengau mba, ngga, nda, nyja, tanda vokal, tanda akhir ng dan h, serta virama. Font <b>Tanjung Tanah</b> buatan situs ini menampilkan kode itu dengan bentuk huruf Incung, dan menggabungkan gugus mpa, nta, nyca, ngha, ngsa yang tidak ada di Rejang. Teks yang disalin ke tempat lain tampil sebagai aksara Rejang, jadi tetap terbaca. Untuk dibagikan dengan bentuk Incung, jadikan gambar dengan <a href="#gambar">editor gambar</a>, atau <a href="fonts/TanjungTanah-Regular.ttf" download>unduh font Tanjung Tanah</a>.<br><small>' + SUMBER_HTML + '</small>'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Incung?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Incung langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya lak pada Siulak = la + ka mati + virama. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Incung langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>lak</i> pada <i>Siulak</i> {A_(C_SIULAK)} = la + ka mati + virama. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Bagaimana tanda vokal, tanda akhir, dan huruf gugus ditulis?',
     'Setiap huruf Incung berbunyi a. Tanda i ditulis di kanan huruf, tanda e di atas, tanda u dan o di bawah; e dan é memakai tanda yang sama, misalnya Kerinci. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal, misalnya ia. Bunyi ng dan h di akhir suku kata punya tanda sendiri, misalnya rumah; konsonan akhir lainnya dimatikan dengan virama. Bunyi sengau mb, ngg, nd, nj, mp, nt, nc, ngh, dan ngs di depan vokal ditulis dengan satu huruf gugus, misalnya mandi, tempat, dan lintas.',
     f'Setiap huruf Incung berbunyi a. Tanda <b>i</b> ditulis di kanan huruf, tanda <b>e</b> di atas, tanda <b>u</b> dan <b>o</b> di bawah; e dan é memakai tanda yang sama: <i>Kerinci</i> {A_(C_KERINCI)}. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal: <i>ia</i> {A_(C_IA)}. Bunyi <b>ng</b> dan <b>h</b> di akhir suku kata punya tanda sendiri: <i>rumah</i> {A_(C_RUMAH)}; konsonan akhir lainnya dimatikan dengan <b>virama</b>. Bunyi sengau <b>mb, ngg, nd, nj, mp, nt, nc, ngh, ngs</b> di depan vokal ditulis dengan satu <b>huruf gugus</b>: <i>mandi</i> {A_(C_MANDI)}, <i>tempat</i> {A_(C_TEMPAT)}, <i>lintas</i> {A_(C_LINTAS)}.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Bentuk hurufnya berasal dari font Incoung karya Ridwan Maulana (Writing Tradition Project), yang dirilis dengan lisensi SIL Open Font License 1.1. Bentuknya sama dengan tabel huruf dalam proposal awal Unicode (Pandey 2016), yang bersumber dari naskah (Voorhoeve 1970, Westenenk 1922). Font aslinya menaruh aksara di slot huruf Latin. Situs ini memindahkannya ke kode Unicode Rejang, menggabungkan gugus mpa, nta, nyca, ngha, dan ngsa lewat ligatur, dan menambahkan penempatan tanda vokal otomatis. Karena nama Incoung dicadangkan untuk font aslinya, font turunan ini diberi nama Tanjung Tanah. Bentuk huruf Incung beragam antarnaskah dan antardaerah, jadi bentuk di sini adalah salah satu versi. Font ini berlisensi SIL Open Font License 1.1.',
     'Bentuk hurufnya berasal dari <b>font Incoung karya Ridwan Maulana</b> (<a href="https://bit.ly/Font_MenulisTradisi">Writing Tradition Project</a>), yang dirilis dengan lisensi SIL Open Font License 1.1. Bentuknya sama dengan tabel huruf dalam proposal awal Unicode (Pandey 2016), yang bersumber dari naskah (Voorhoeve 1970, Westenenk 1922). Font aslinya menaruh aksara di slot huruf Latin. Situs ini memindahkannya ke kode Unicode Rejang, menggabungkan gugus mpa, nta, nyca, ngha, dan ngsa lewat ligatur, dan menambahkan penempatan tanda vokal otomatis. Karena nama <i>Incoung</i> dicadangkan untuk font aslinya, font turunan ini diberi nama <b>Tanjung Tanah</b>. Bentuk huruf Incung beragam antarnaskah dan antardaerah, jadi bentuk di sini adalah salah satu versi. Font ini berlisensi SIL Open Font License 1.1.'),
    ('Apakah aksara Incung punya angka dan tanda baca?',
     'Angka khusus Incung tidak dikenal, jadi angka di alat ini tetap 0–9. Koma, titik, dan tanda baca lain juga ditulis seperti biasa.',
     'Angka khusus Incung tidak dikenal, jadi angka di alat ini tetap 0–9. Koma, titik, dan tanda baca lain juga ditulis seperti biasa.'),
    ('Apakah alih aksara Incung ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Incung ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, dan Pallawa, serta font Sunda Pasangan, Tambo Alam, dan Yupa.'
'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, dan Batak, serta font Sunda Pasangan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, dan <a href="../pallawa/">Pallawa</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Incung</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/incung/'; node['image'] = 'https://aksara.terus.in/incung/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/incung/#aplikasi'; node['name'] = 'Alih Aksara Incung'
        node['url'] = 'https://aksara.terus.in/incung/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/incung/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Incung (Kerinci)', 'Alih aksara aksara Incung ke Latin', 'Tanda vokal, tanda akhir, dan virama',
                               'Huruf gugus mba, ngga, nda, nyja, mpa, nta, nyca, ngha, ngsa', 'Uraian tiap suku kata', 'Editor gambar aksara Incung', 'Kata-kata Kerinci', 'Font Tanjung Tanah (turunan font Incoung karya Ridwan Maulana)']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/incung/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Incung di halaman ini ditampilkan dengan font <a href="fonts/TanjungTanah-Regular.ttf" download>Tanjung Tanah</a>, turunan font Incoung karya Ridwan Maulana (SIL Open Font License 1.1), dengan kode Unicode Rejang.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../rejang/">Rejang</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Tanjung Tanah: turunan font Incoung © 2016–2023 Ridwan Maulana (Writing Tradition Project), diubah oleh Mahesa Muhammad Elba; Noto Sans Rejang (cadangan) © The Noto Project Authors. Keduanya SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Incung%2C%20aksara%20Kerinci')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fincung%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraIncung')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Di WhatsApp atau Instagram, teks yang disalin tampil sebagai aksara Rejang atau kotak-kotak. Agar tetap berbentuk Incung,')
rep('Agar tetap berbentuk Incung, Jadikan gambar saja:', 'Agar tetap berbentuk Incung, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraIncung.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Kerinci', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Kincai',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Sakti Alam\\nKerinci', jenis: 'dua', ukuran: 96, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ꤰꤱꤲꤳꤴꤵꤶꤷꤸꤹꤺꤻꤼꤽꤾꤿꥀꥁꥆ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Incung di aksara.terus.in/incung';")
rep("document.fonts.load('400 100px \"Aksara Incung\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Incung\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Incung\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Incung\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Incung').replace('alih aksara Jawa ini', 'alih aksara Incung ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/incung')
s = s.replace('aksara Jawa', 'aksara Incung').replace('Aksara Jawa', 'Aksara Incung')
s = s.replace('aksara <a href="../jawa/">Incung</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: konsonan bervirama menempel ke suku kata sebelumnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uA953/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian semboyan */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
# Motif Kerinci untuk pola editor dan latar bagian Huruf
import motif
# Di layar sempit keterangan judul tabel turun ke baris sendiri
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'incung', '#2e1f14')
rep('.lead{', '.lead a{color:var(--aksen)}\n.lead{')
# Metrik font Tanjung Tanah: huruf tidak setinggi Noto, baris boleh sedikit lebih rapat
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('Klik huruf untuk menambahkannya ke kotak Latin.</p>', 'Klik huruf untuk menambahkannya ke kotak Latin.</p>' + '\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">5 pelajaran aksara Incung</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
raise SystemExit
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))
