/*!
 * Alih aksara Incung: mesin alih aksara Latin ⇄ aksara Incung (Kerinci)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/incung
 */
// Aksara Incung belum ada di Unicode (proposal awal L2/16-074, Pandey 2016). Situs ini menulisnya dengan
// kode Unicode Rejang (U+A930–U+A95F), aksara saudaranya yang strukturnya sama; font Tanjung Tanah
// menampilkan kode itu dengan bentuk huruf Incung. Di tempat lain teksnya tampil sebagai aksara Rejang.
// Struktur (Pandey 2016): huruf dasar berbunyi a; suku kata = konsonan + tanda vokal + tanda akhir/virama.
// Tanda vokal i, u, e, o (e dan é sama-sama memakai tanda e). Tanda akhir hanya ng dan h; konsonan akhir lain
// dimatikan dengan virama. Gugus mb, ngg, nd, nj di depan vokal = huruf mba, ngga, nda, nyja (kode Rejang);
// gugus mp, nt, nc, ngh, ngs di depan vokal = huruf + virama + huruf, digabung font menjadi satu bentuk.
// Vokal di awal suku kata memakai huruf a + tanda vokal. Aksara Incung tidak punya angka: angka tetap 0–9.
(function (root) {
  const KONS = {
    k: 'ꤰ', g: 'ꤱ', ng: 'ꤲ', t: 'ꤳ', d: 'ꤴ', n: 'ꤵ', p: 'ꤶ', b: 'ꤷ', m: 'ꤸ',
    c: 'ꤹ', j: 'ꤺ', ny: 'ꤻ', s: 'ꤼ', r: 'ꤽ', l: 'ꤾ', y: 'ꤿ', w: 'ꥀ', h: 'ꥁ',
    mb: 'ꥂ', ngg: 'ꥃ', nd: 'ꥄ', nj: 'ꥅ'
  };
  const A = 'ꥆ', VIRAMA = '꥓';
  // Gugus tanpa kode sendiri: huruf + virama + huruf (font menggabungkannya)
  const GUGUS = { mp: ['m', 'p'], nt: ['n', 't'], nc: ['ny', 'c'], ngh: ['ng', 'h'], ngs: ['ng', 's'] };
  for (const [g, [x, y]] of Object.entries(GUGUS)) KONS[g] = KONS[x] + VIRAMA + KONS[y];
  const VOKAL = { i: 'ꥇ', u: 'ꥈ', e: 'ꥉ', 'é': 'ꥉ', o: 'ꥋ', a: '' };
  const AKHIR = { ng: 'ꥏ', h: 'ꥒ' };
  const NAMA_VOKAL = { i: 'tanda i (di kanan)', u: 'tanda u (di bawah)', e: 'tanda e (di atas)', 'é': 'tanda e (di atas)', o: 'tanda o (di bawah)' };
  const NAMA_AKHIR = { ng: 'tanda ng (di atas)', h: 'tanda h (di kanan)' };
  const NAMA_KONS = { ng: 'nga', ny: 'nya', mb: 'mba', ngg: 'ngga', nd: 'nda', nj: 'nyja', mp: 'mpa', nt: 'nta', nc: 'nyca', ngh: 'ngha', ngs: 'ngsa' };
  const namaKons = x => NAMA_KONS[x] || x + 'a';

  const TOKEN = /\^|ngg|ngh|ngs|ng|nyc|nyj|ny|mb|mp|nd|nt|nc|nj|[aiueéo]|[bcdfghjklmnpqrstvwxyz]|[0-9]+|[\s\S]/g;
  const PRENASAL = new Set(['mb', 'nd', 'ngg', 'nj', 'mp', 'nt', 'nc', 'ngh', 'ngs']);
  const PECAH = { ngg: ['ng', 'g'], ngh: ['ng', 'h'], ngs: ['ng', 's'], nj: ['n', 'j'], nc: ['n', 'c'] };
  const isV = x => x in VOKAL;
  const isK = x => x in KONS;

  function siapkan(teks) {
    return teks.normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')
      .replace(/[èêēëĕə]/g, 'e').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u')
      .replace(/x/g, 'ks').replace(/q/g, 'k').replace(/f/g, 'p').replace(/v/g, 'p').replace(/z/g, 's')
      .replace(/nyc/g, 'nc').replace(/nyj/g, 'nj').replace(/kh/g, 'k').replace(/sy/g, 's');
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Gugus hanya di depan vokal; selain itu dipecah menjadi konsonan akhir + awal suku kata berikutnya
  function rapikan(t) {
    const out = [];
    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (PRENASAL.has(x) && !isV(lanjut)) out.push(...(PECAH[x] || [x[0], x[1]]));
      else out.push(x);
    }
    return out;
  }

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisisInti(teks, { spasi = true } = {}) {
    let t = rapikan(siapkan(teks).match(TOKEN) || []);
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === ' ' || x === '-'));
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };
    const tutup = () => { if (mati) { tambah(VIRAMA, '', 'virama'); mati = false; } };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (x === '^') continue;

      if (isV(x)) {
        if (mati) {
          tambah(VOKAL[x], x, VOKAL[x] ? NAMA_VOKAL[x] : '');
          mati = false;
        } else {
          baru(A, x, x === 'a' ? 'huruf a' : `huruf a + ${NAMA_VOKAL[x]}`);
          cur.a += VOKAL[x];
        }
        sesudahVokal = true;
        continue;
      }

      if (isK(x)) {
        const lanjutVokal = isV(lanjut);
        if (sesudahVokal && cur && !lanjutVokal) {
          if (x in AKHIR) tambah(AKHIR[x], x, NAMA_AKHIR[x]);
          else { tambah(KONS[x], x, `${namaKons(x)} mati`); tambah(VIRAMA, '', 'virama'); }
          sesudahVokal = false;
          continue;
        }
        if (mati) tutup();
        baru(KONS[x], x, x in GUGUS ? `${namaKons(x)} (gugus)` : namaKons(x));
        mati = true; sesudahVokal = false;
        continue;
      }

      tutup();
      sesudahVokal = false;
      if (x !== "'") seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? ['angka (aksara Incung tidak punya angka sendiri)'] : [] });
      cur = null;
    }
    tutup();
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara (kode Rejang) → Latin. Tanda Rejang yang tidak dipakai Incung (ai, au, eu, ea, n, r) tetap dibaca.
  const BALIK_K = {}, BALIK_V = { 'ꥇ': 'i', 'ꥈ': 'u', 'ꥉ': 'e', 'ꥊ': 'ai', 'ꥋ': 'o', 'ꥌ': 'au', 'ꥍ': 'eu', 'ꥎ': 'ea' };
  for (const [l, a] of Object.entries(KONS)) if ([...a].length === 1) BALIK_K[a] = l;
  const BALIK_A = { 'ꥏ': 'ng', 'ꥐ': 'n', 'ꥑ': 'r', 'ꥒ': 'h' };
  function balik(teks) {
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku.c + suku.v + suku.f; suku = null; } };
    const lepasTunda = () => {
      if (!suku || !suku.tunda) return;
      const c = suku.tunda; delete suku.tunda; tutup(); suku = { c, v: 'a', f: '' };
    };
    for (const c of teks.normalize('NFC')) {
      if (c in BALIK_K) {
        lepasTunda();
        if (suku && suku.v && !suku.f) { suku.tunda = BALIK_K[c]; continue; }
        tutup(); suku = { c: BALIK_K[c], v: 'a', f: '' };
      } else if (c === A) {
        lepasTunda(); tutup(); suku = { c: '', v: 'a', f: '' };
      } else if (c in BALIK_V && suku) {
        lepasTunda(); suku.v = BALIK_V[c];
      } else if (c === VIRAMA && suku) {
        if (suku.tunda) { suku.f += suku.tunda; delete suku.tunda; } else suku.v = '';
      } else if (c in BALIK_A && suku) {
        lepasTunda(); suku.f += BALIK_A[c];
      } else if (c === '꥟') {
        lepasTunda(); tutup();
      } else {
        lepasTunda(); tutup(); out += c;
      }
    }
    lepasTunda(); tutup();
    return out.replace(/nyc/g, 'nc').replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Incung',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/incung',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraIncung = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, KONS, VOKAL, AKHIR, GUGUS, A, VIRAMA, NAMA_VOKAL, NAMA_AKHIR, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraIncung;
})(typeof window !== 'undefined' ? window : globalThis);
