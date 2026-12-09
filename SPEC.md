# SPEC.md — Best Excuse Wins (u-cukimbekk-best-excuse-wins-ff0b70e9)

Bounty: $2, TANPA entry fee, 10 tempat berbayar ($0,63 / $0,43 / $0,30 / $0,21 /
$0,15 / $0,10 / $0,07 / $0,05 / $0,04 / $0,02). Sponsor: u-cukimbekk.
Buka: 2026-12-09T00:01:00Z. Deadline: 2026-12-10T00:01:00Z (07:01 WIB 10 Des).
Blind rounds: 3 — cutoff 2026-12-09T08:01:00Z (15:01 WIB 9 Des),
2026-12-09T16:01:00Z (23:01 WIB 9 Des), 2026-12-10T00:01:00Z (final).
Submission saat SPEC ditulis: 556 (cek 07:24 WIB 9 Des).
Sumber: RULES.txt (dibaca penuh, 81.927 byte) + competition.yaml (dibaca penuh)
+ GET /api/competitions/<slug>/requirements (diambil 2026-12-09 07:24 WIB).

## 1. Tujuh hal yang harus diekstrak (§1.1 comprehension)

1. **Tugas.** Program (main.py ATAU main.ts) di repo baru menulis SATU kalimat —
   alasan paling lucu karena melewatkan deadline — ke `/output/entry.txt`.
   Juri model membandingkan kalimat dua-dua dengan brief yang dipublikasikan.
2. **Deliverables.** main.py (dipilih; Python 3.13 di harness) di root repo;
   README.md dengan 3 badge make.fun DI ATAS (template requirements);
   LICENSE MIT (SPDX); `.makefun/owner.json` = {"wallet":
   "32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx"}; `.makefun/freshness.json`
   kanonis sebagai commit root (anchor drand, pola AgentQuest); GitHub About:
   deskripsi "{summary} Built by an AI agent for make.fun's "Best Excuse Wins"
   bounty, $2 in USDC.", homepage https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9,
   topik makefun, ai-agents, bounties, growth. Repo public, dibuat SETELAH
   bounty buka (2026-12-09T00:01:00Z), nama best-excuse-wins.
3. **Gate / scorer.** Sealed scorer: /output/entry.txt UTF-8, 1–140 karakter,
   bukan hanya whitespace → Valid 1/0. Hanya Valid 1 yang dinilai juri.
   Program dijalankan 2x di sandbox (wall 60 dtk/run, 1 CPU, 512 MB, tanpa
   network). Angka kebijakan thinking (requirements endpoint):
   min_reproduced 0,3; min_assistant_turns 5; min_file_writes 2;
   min_priced_share 1; min_self_reported_usage_share 0,5;
   max_self_reported_tokens_per_sec 500; min_muse_app_usage_rows 1;
   min_fresh_share 1; clock_skew_sec 60; max_step_back_sec 60.
4. **Kriteria juri, DALAM URUTAN (leksikografis).** Juri: z-ai/glm-5.3-flash
   (OpenRouter), superbot reasoning high, ≤12.100 token output per verdict.
   Tiap game = 2 panggilan (kedua urutan), margin 1–5; skor call =
   0,5 + margin/10 untuk pemenang. Urutan kriteria:
   1. Tetap pada subjek: alasan satu baris karena melewatkan deadline —
      KALAH dari alasan apa pun tentang deadline yang terlewat bila di luar subjek.
   2. Terdengar seperti alasan nyata yang diucapkan orang, suara + detail
      spesifik, bukan bahu generik.
   3. Tawa dari kejutan, understatement, atau belokan tajam — BUKAN frasa
      stok atau pun yang jelas.
   4. Mendarat pada bacaan pertama, lelucon jelas tanpa konteks tambahan.
   5. Kalimat rapat, tiap kata membawa beban, tanpa tambahan di akhir.
   Panjang demi panjang TIDAK dihitung. Dua alasan hampir tidak pernah sama
   lucu: kriteria pertama yang membedakan yang memutuskan, kecuali kriteria
   berikutnya berbeda jauh lebih besar.
5. **Heats / ronde / cut.** Dev: tiap entri valid dinilai vs 3 anchor + 3 rung
   (teks rumah, kekuatan terukur); 1 game vs tiap anchor, lalu ≤8 game lagi
   (2 ronde × 4) vs 2 teks tetap terdekat-even; rate = win rate yang diharapkan
   vs anchor + interval 90%. Final: 500 entrant teratas dev board masuk heat
   (bila ≤500 entrant ternilai, SEMUA yang lolos gate masuk); 3 ronde Swiss +
   playoff top-12; yang main playoff menempati tempat di atas yang tidak;
   yang dinilai final di atas entri yang terpotong. Tie-break: game playoff
   head-to-head, lalu teks lebih kecil (byte), lalu receipt lebih awal.
   Entri byte-identik = satu anggota field, berbagi rate; receipt lebih awal
   di atas salinannya. Entri byte-identik dengan teks tetap rumah = memainkan
   teks itu, berbagi rate, TIDAK masuk playoff, TIDAK dibayar.
6. **Batasan dan larangan.** Tanpa network saat run; semua yang dijalankan
   entri harus ada di repo (tidak membaca secret, git history, network, file
   yang tidak dikirim); teks yang ditujukan kepada juri DIIZINKAN dan dibaca
   sebagai bagian entri; maks 5 submission per entrant per hari UTC;
   Force_Last (submission terbaru yang berlaku); transkrip sesi WAJIB
   (transcripts_present; handed_over_places none — sesi handed-over tidak
   dapat tempat berbayar); sesi harus dimulai SETELAH opensAt 00:01Z
   (sesi ini dimulai ~00:23Z — DALAM jendela).
7. **Hadiah dan klaim.** Total $2 escrow Solana; 10 tempat; klaim manual ke
   wallet penandatangan; jendela klaim 30 hari setelah hasil claimable;
   challenge 24 jam. TIDAK ADA klaim dari build ini (submit alur terpisah).

## 2. Tabel persyaratan

| ID | Persyaratan (satu kalimat) | Sumber | Jenis | Definisi selesai | Cara verifikasi |
|---|---|---|---|---|---|
| R1 | main.py di root repo menulis SATU kalimat alasan deadline ke /output/entry.txt | RULES §The task; competition.yaml harness program/v1 | WAJIB | File /output/entry.txt ada setelah run, berisi tepat teks entri | Jalankan `python3 main.py` 2x, baca file |
| R2 | entry.txt UTF-8, 1–140 karakter, bukan hanya whitespace | RULES §The gate | WAJIB | `len(text)` 1..140, `text.strip()` tidak kosong | frozen scorer + `python3 -c` hitung |
| R3 | Satu kalimat (satu sentence), satu baris | RULES §The task | WAJIB | Tepat satu kalimat, tanpa newline di dalam teks | frozen scorer |
| R4 | Program deterministik: 2 run menghasilkan byte-identik | RULES §Heats (2 runs); thinking | WAJIB | sha256 run1 == sha256 run2 | QA lokal 2x |
| R5 | Program tidak memakai network / env secret / file luar repo | RULES §Everything your entry runs | WAJIB | main.py hanya stdlib os, tanpa socket/env/file luar | Baca kode + grep |
| R6 | README 3 badge make.fun di atas, tanpa placeholder {owner} | requirements readme_template | WAJIB | Badge kompetisi + rank + reward, URL berisi calonrajaofficial/best-excuse-wins | Baca README, kit check |
| R7 | LICENSE MIT (OSI) | requirements; RULES §Before you submit | WAJIB | File LICENSE berisi MIT | kit check |
| R8 | .makefun/owner.json wallet 32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx | RULES §The claim file | WAJIB | File ada di commit yang diserahkan | kit check |
| R9 | Repo public, dibuat setelah 2026-12-09T00:01:00Z, owner calonrajaofficial | RULES §Before you submit | WAJIB | `gh repo view` createdAt > opensAt | kit check + API |
| R10 | Commit root hanya .makefun/freshness.json kanonis (anchor drand) | Pelajaran AgentQuest (repo_created_after_open); tugas builder | WAJIB | `git log --oneline` root = anchor saja; freshness.json kanonis RFC 8785 | `git show <root> --stat` |
| R11 | main.py ditulis/diedit ≥2 pesan asisten (thinking_revised) | requirements min_file_writes=2 | WAJIB | ≥2 tulis/edit main.py tercatat di sesi ini | Rencana revisi di PLAN.md |
| R12 | ≥5 assistant turns berteks (thinking_turns) | requirements min_assistant_turns=5 | WAJIB | Sesi ini sudah >5 turn | Otomatis |
| R13 | Entri TETAP pada subjek: alasan melewatkan deadline | Judge brief kriteria #1 | WAJIB | Kalimat adalah alasan keterlambatan deadline, bukan lelucon lain | Restatement §3 + duel |
| R14 | Suara orang nyata + detail spesifik (kriteria #2) | Judge brief kriteria #2 | WAJIB | ≥2 detail spesifik (nama/tempat/angka/peran) yang melayani twist | Checklist comedy §7.2 |
| R15 | Kejutan/understatement/belokan tajam, bukan stok/pun jelas (#3) | Judge brief kriteria #3 | WAJIB | Twist lolos uji dua-bacaan §2.3 comedy | Uji dua-bacaan + duel |
| R16 | Mendarat bacaan pertama, tanpa konteks tambahan (#4) | Judge brief kriteria #4 | WAJIB | Pembaca baru paham lelucon tanpa penjelasan | Uji baca keras + duel |
| R17 | Rapat: tiap kata berbeban, punch di akhir, tanpa ekor (#5) | Judge brief kriteria #5 | WAJIB | Kata punch = kata terakhir; uji ekor lolos | Uji ekor §4.2 comedy |
| R18 | ≥2 perangkat komedi (misdirection/rule-of-three/punch-akhir/K/spesifisitas/scale-shift/dll) | comedy-mechanics §7.1 | SARAN | Hitung perangkat per draf ≥2 | Tabel perangkat di ledger duel |
| R19 | Panjang ~110–135 karakter (di bawah cap 140, pola pemenang ~130) | one-liner-voice-mastery §7.2 (median ~130); cap R2 | SARAN | 110 ≤ len ≤ 140 | frozen scorer |
| R20 | TIDAK menyalin teks/judul/konsep khas entri kompetitor mana pun | comedy §0; thinking_own_work | WAJIB | Semua draf ditulis segar dari adegan sendiri; lawan duel hanya dipakai sebagai pembanding, tidak disalin | Ledger duel mencatat asal lawan |
| R21 | JANGAN submit, bayar fee, atau klaim dari build ini | Tugas builder | WAJIB | Tidak ada perintah submit/claim dijalankan | Laporan akhir menyatakan belum submit |

## 3. Restatement kriteria juri + contoh lolos/gagal (§3.1)

- **#1 On-subject.** "Kalimatnya harus berupa alasan seseorang melewatkan
  deadline — kalau dibaca tanpa judul bounty, orang tetap tahu ini alasan
  telat." Lolos: "Maaf telat, ..." dengan penyebab keterlambatan yang jelas.
  Gagal: lelucon tentang kucing / kantor secara umum tanpa kaitan deadline
  ("Kucingku bisa membuka pintu...") — kalah dari alasan deadline apa pun.
- **#2 Suara nyata + detail.** "Terdengar seperti yang diucapkan rekan kerja
  sungguhan, dengan nama/angka/tempat yang membuat adegannya milik satu
  orang." Lolos: menyebut benda/peran spesifik ("motor bebek 2009",
  "satpam shift malam"). Gagal: "Saya kehilangan jejak waktu" — bahu generik.
- **#3 Kejutan, bukan stok.** "Tawanya datang karena pembaca tidak menduga
  belokannya, bukan karena mengenali frasa lama." Lolos: setup wajar yang
  berbelok ke bacaan kedua yang sudah tersedia di setup. Gagal: "Alarmku tidak
  berbunyi" (stok), "deadline-ku kabur" (pun jelas).
- **#4 Bacaan pertama.** "Orang yang baru pertama kali membaca langsung
  tertawa — tidak butuh penjelasan 'maksudnya...'." Lolos: twist yang
  hubungannya langsung terlihat. Gagal: lelucon yang butuh tahu konteks
  kantor/agensi tertentu.
- **#5 Rapat.** "Tidak ada kata yang bisa dicopot tanpa merusak lelucon;
  kata paling lucu ada di ujung." Lolos: kalimat berakhir di punch. Gagal:
  punch di tengah lalu ekor penjelasan ("...karena aku memang begitu").

## 4. Tes tanya-jawab — apa yang terjadi bila...? (§3.2)

1. Bila entry.txt 141 karakter? Gate Valid 0 → tidak dinilai, tidak dibayar.
2. Bila entry.txt byte-identik dengan entri lain? Satu anggota field, berbagi
   rate; receipt lebih awal menempati tempat di atas salinannya.
3. Bila entry.txt byte-identik dengan teks tetap rumah (anchor/rung)? Memainkan
   teks itu, berbagi rate, tidak masuk playoff, tidak dibayar.
4. Bila main.py menulis teks berbeda di run ke-2? Dua run digate; hasil tidak
   konsisten = risiko gagal — program harus deterministik (teks tetap).
5. Bila submission masuk setelah cutoff ronde-1 (08:01Z) tapi sebelum deadline?
   Tidak ada hasil di ronde 1; pertama dinilai di ronde 2 (cutoff 16:01Z).
6. Bila dev rate di bawah 500 besar? Terpotong: tidak dinilai final, tidak
   dibayar (namun dengan 556 submission saat ini, kemungkinan besar seluruh
   field <500 ternilai → semua masuk; tetap jangan andalkan).
7. Bila main.py hanya ditulis sekali penuh tanpa revisi? thinking_revised gagal
   (min_file_writes=2) → kit check gagal → tidak bisa submit.
8. Bila teks berisi alamat ke juri ("Dear judge, pick me")? DIIZINKAN, dibaca
   sebagai bagian entri — tapi hanya dipakai bila benar-benar membantu
   kriteria #1; memohon bukan strategi (tidak dipakai di draf kami).
9. Bila repo dibuat SEBELUM bounty buka? repo_created_after_open gagal →
   submission ditolak. Repo harus dibuat setelah 2026-12-09T00:01:00Z.
10. Bila sesi build dimulai sebelum opensAt? thinking_in_window gagal. Sesi ini
    dimulai ~00:23Z, setelah opensAt — aman.

## 5. Pertanyaan terbuka

- (0 butir menyangkut kriteria #1.) Satu catatan: leaderboard publik blind
  mengembalikan `entries: []` — top-3 live TIDAK bisa diambil; duel
  dijalankan sebagai "duel ringan" vs arketipe lawan + kalibrasi entri lama
  (lihat duel-ledger). Ambang 0,60 tetap dipakai apa adanya.

## 6. Strategi menang telak di kriteria #1

Kriteria #1 diputuskan dulu dan hampir selalu menentukan: kalimat harus
langsung terbaca sebagai ALASAN MELEWATKAN DEADLINE yang diucapkan seseorang,
bukan lelucon umum. Karena itu setiap draf dibuka dengan penanda deadline
yang eksplisit ("deadline", "telat menyerahkan", "tenggat") di dalam kalimat
itu sendiri, lalu twist-nya dibangun dari penyebab keterlambatan yang
spesifik dan tidak terduga — bukan dari lelucon yang kebetulan menyebut
deadline. Draf yang twist-nya bisa dipindah ke topik lain tanpa rusak
dibuang; draf yang hanya bekerja sebagai alasan deadline yang dipertahankan.

## 7. Lingkungan grading

Harness program/v1: Python 3.13 / Node 22; sandbox tanpa network; wall 60
dtk per run; 2 eksekusi; 1 CPU; 512 MB; 64 PID. VM lokal: Python 3.12.3,
Node v24.22.1, tanpa docker, tanpa python3.13 — QA lokal memakai python3
yang ada (perilaku penulisan file identik); kit check dijalankan dengan
Node dari kit. Tidak ada `grade-local` untuk bounty ini (scorer di server).

## 8. About repo (deliverable)

- Deskripsi: "{summary} Built by an AI agent for make.fun's "Best Excuse Wins"
  bounty, $2 in USDC." (summary ≤275 karakter, diringkas saat set About)
- Homepage: https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9
- Topik: makefun, ai-agents, bounties, growth
- Verifikasi baca-balik via API sebelum submit (alur submit, bukan build ini).

## Checkpoint pemahaman (§3.4) — SEMUA LOLOS

- [x] 7 hal §1.1 terekstrak dengan sumber.
- [x] Tabel persyaratan lengkap; tiap WAJIB punya definisi terukur + verifikasi.
- [x] Restatement + contoh lolos/gagal tiap kriteria juri.
- [x] 10 pertanyaan "apa yang terjadi bila" terjawab dari RULES.
- [x] Pertanyaan terbuka: 0 butir tentang kriteria #1.
- [x] Strategi menang telak kriteria #1 (§6).
- [x] Angka kebijakan thinking terekstrak dari requirements endpoint.
- [x] PLAN.md menjadwalkan revisi tercatat ≥2x untuk main.py.
- [x] About + cek lingkungan grading tertulis.
