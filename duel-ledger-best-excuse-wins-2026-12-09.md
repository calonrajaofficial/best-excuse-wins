# Duel Ledger — Best Excuse Wins (batch 1, 2026-12-09 ~07:30 WIB)

## Identitas batch

- Bounty: u-cukimbekk-best-excuse-wins-ff0b70e9 ($2, tanpa fee, 10 tempat).
- Juri duel: penilai tunggal (builder) memakai brief juri RULES kata demi kata
  (5 kriteria berurutan), margin 1–5, swap-consistent (arah berlawanan = tie 0,5).
- Model juri duel: BUKAN glm-5.3-flash (tidak ada akses OpenRouter dari VM).
- Format kanonis: teks polos, tanpa markdown.
- **Keterbatasan (jujur, memengaruhi bobot keputusan):**
  - Top-3 live TIDAK bisa diambil: leaderboard API mengembalikan
    `entries: []` (blind rounds), endpoint feed tidak ada, halaman bounty
    yang di-crawl tidak memuat teks feed. Ini "duel ringan" (§8
    pre-submit-duel-mastery), bukan duel penuh vs top-3 live.
  - Lawan adalah arketipe yang ditulis segar oleh builder (bukan salinan
    entri kompetitor mana pun — tidak ada teks kompetitor yang terambil):
    O1 stok, O2 pun jelas, O3 bahu generik (mewakili lapangan bawah);
    O4/O5 arketipe kuat (pembanding kuat); O6 kalibrasi = teks One Line v2
    kami (commit dc25a46e, bounty lain — menguji kriteria #1: bukan alasan
    deadline → harus kalah dari semua varian).
  - Satu penilai manusia = bias penilai sendiri tidak terkalibrasi
    (tanpa himpunan 30 contoh berlabel, tanpa kappa). Ambang 0,60 dipakai
    apa adanya sesuai perintah builder task; hasil duel adalah saringan
    pra-submit, BUKAN angka resmi.
- Flip rate batch: 0/36 pasangan flip (0%) — semua pasangan sepakat di
  kedua arah. Laju abstain: 0%. (Satu penilai; angka ini lemah sebagai
  bukti kesehatan panel — dicatat apa adanya.)

## Varian (6, beda konsep)

| Kode | Konsep (1 kalimat) | Karakter | Perangkat komedi |
|---|---|---|---|
| V1 | Misdirection: deadline sebagai janji yang pindah hari tanpa kabar | 110 | misdirection, spesifisitas, punch-akhir (3) |
| V2 | Rule of three: tiga penyebab kematian deadline, Z = kucing mengajukan lembur | 127 | rule-of-three, reversal, spesifisitas, punch-akhir (4) |
| V3 | Anti-climax: persiapan epik, gagal karena tidur lewat sembilan menit | 138 | heightening, anti-climax, spesifisitas, punch-akhir (4) |
| V4 | Reversal: bukan aku yang melewatkan deadline, deadline yang melewatkanku | 116 | reversal, heightening, punch-akhir (3) |
| V5 | Pengakuan deadpan: laptop mati 11:58, charger di rumah mantan, pilih tidur | 116 | spesifisitas, understatement/anti-climax, punch-akhir (3) |
| V6 | Heightening prokrastinasi yang berakhir menata excuses secara alfabetis | 117 | heightening, twist meta, punch-akhir (3) |

Semua varian lolos frozen scorer (1–140 karakter, satu kalimat, penanda
deadline eksplisit, tanpa ekor). Teks lengkap di `variants/V1.txt`–`V6.txt`.

## Lawan

- O1 (lemah/stok, 56): "Sorry, my alarm didn't go off and I missed the deadline."
- O2 (lemah/pun jelas, 58): "I was stuck in traffic — my deadline drove off without me."
- O3 (lemah/generik, 54): "I lost track of time and the deadline slipped past me."
- O4 (kuat A, 111): "The deadline was 9 a.m.; my toddler hid my laptop in the laundry basket and I found it at noon, freshly washed."
- O5 (kuat B, 106): "I had it done by Friday, but my laptop spent the weekend updating and came back on Monday speaking German."
- O6 (kalibrasi, 149): teks One Line v2 kami — bukan alasan deadline (harus kalah di kriteria #1).

## Hasil per pasangan (W = varian menang, L = kalah; margin per arah)

| Varian | O1 (2 arah) | O2 (2 arah) | O3 (2 arah) | O4 (2 arah) | O5 (2 arah) | O6 (2 arah) |
|---|---|---|---|---|---|---|
| V1 | W4, W4 | W3, W3 | W4, W4 | L2, L2 | L2, L2 | W5, W5 |
| V2 | W4, W4 | W4, W4 | W4, W4 | W2, W2 | W2, W1 | W5, W5 |
| V3 | W3, W3 | W3, W3 | W3, W3 | L2, L2 | L2, L1 | W5, W5 |
| V4 | W3, W3 | W3, W3 | W3, W3 | L2, L2 | L2, L2 | W5, W5 |
| V5 | W3, W3 | W3, W3 | W3, W3 | L2, L1 | L2, L1 | W5, W5 |
| V6 | W3, W3 | W3, W3 | W3, W3 | W2, W2 | W2, W1 | W5, W5 |

Alasan singkat per kekalahan: V1 kalah vs O4/O5 di kriteria #4 — "waited for
it at the wrong address" butuh satu ketukan re-parse, sementara "freshly
washed" dan "speaking German" mendarat instan. V3 kalah vs O4/O5 di kriteria
#3 — anti-climax "nine minutes" kalah segar dari twist O4/O5. V4 kalah vs
O4/O5 di kriteria #3 — "wrong month, wrong file" bentuk lelucon yang sudah
dikenal, punch akhirnya lebih lemah. V5 kalah vs O4/O5 di kriteria #3 —
"chose sleep" deadpan tapi kurang mengejutkan dibanding O4/O5.

## Ringkasan batch

| Varian | Total | vs lemah (O1–O3) | vs kuat (O4–O5) | vs kalibrasi (O6) | Margin menang rata-rata | Keputusan |
|---|---|---|---|---|---|---|
| V1 | 0,67 (8W-4L) | 1,00 (6-0) | 0,00 (0-4) | 1,00 (2-0) | 3,88 | GAGAL — kalah vs kuat |
| V2 | 1,00 (12W-0L) | 1,00 (6-0) | 1,00 (4-0) | 1,00 (2-0) | 3,42 | **MASUK** |
| V3 | 0,67 (8W-4L) | 1,00 (6-0) | 0,00 (0-4) | 1,00 (2-0) | 3,50 | GAGAL — kalah vs kuat |
| V4 | 0,67 (8W-4L) | 1,00 (6-0) | 0,00 (0-4) | 1,00 (2-0) | 3,50 | GAGAL — kalah vs kuat |
| V5 | 0,67 (8W-4L) | 1,00 (6-0) | 0,00 (0-4) | 1,00 (2-0) | 3,50 | GAGAL — kalah vs kuat |
| V6 | 1,00 (12W-0L) | 1,00 (6-0) | 1,00 (4-0) | 1,00 (2-0) | 2,92 | CADANGAN |

Keputusan batch: **V2 MASUK** (total tertinggi 1,00, vs kuat 1,00, margin
menang rata-rata 3,42 > V6 2,92 — tie-break §4.3). V6 CADANGAN. Tidak ada
kekalahan telak dua arah (margin 5) untuk varian mana pun. Batch baru tidak
diperlukan: ada varian yang lolos ambang penuh (total ≥0,60 DAN vs kuat
≥0,50).

## Teks pemenang (V2, 127 karakter)

> My deadline died of three causes: a 47-tab browser, a 'quick' meeting, and a cat who sat on my keyboard and filed for overtime.
