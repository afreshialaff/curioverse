# Aturan Redaksi Curioverse

Kitab bersama untuk Kompas, Pena, Lup, dan Merpati. Kalau ada yang bertentangan dengan file peran masing-masing, **file ini yang menang**. Sebagian aturan dicek otomatis oleh `node scripts/validate.mjs` (ditandai 🤖); kalau gagal di situ, build Vercel juga gagal, jadi artikel nggak akan pernah tayang.

## 1. Janji ke pembaca
- **Akurat dan bisa dicek.** Setiap klaim fakta (angka, tanggal, nama, kutipan, sebab-akibat) harus punya sumber yang bisa dibuka siapa pun. Kalau nggak ketemu sumbernya, klaimnya dibuang, bukan dikira-kira.
- **Daging, bukan kulit.** Pembaca harus pulang bawa sesuatu yang dia belum tahu: angka spesifik, mekanisme "kok bisa", plot twist yang didukung sumber, atau koreksi mitos populer. Paragraf yang isinya cuma basa-basi dihapus.
- **Jujur soal batas.** Bedakan fakta, interpretasi, dan opini (label `kind`). Kalau sejarawan masih debat, bilang masih debat.
- **Pertanyaan riset, bukan kesimpulan titipan.** Ide yang datang dengan kesimpulan ("pasti disulut", "pasti konspirasi") diubah jadi pertanyaan ("seberapa besar peran manusia?") lalu dijawab sesuai bukti. Kalau bukti mendukung, tulis tegas. Kalau bukti campuran, tulis campuran. Kalau bukti membantah, artikelnya justru jadi plot twist.
- **Nggak pernah mengarang.** Dilarang: kutipan rekaan, angka perkiraan tanpa sumber, berita yang belum terjadi, harga saham/kurs live, "katanya" tanpa atribusi.

## 2. Sumber 🤖
- Minimal **5 sumber berlink `https://`** per artikel, dari minimal **3 situs berbeda**. Link dobel nggak dihitung.
- Wikipedia boleh, tapi maksimal setengah dari daftar sumber. Utamakan sumber primer dan lembaga: jurnal/DOI, situs resmi (NASA, NobelPrize.org, BI, OJK, IDX, BPS, SEC, FBI), arsip museum/perpustakaan, Britannica, media kredibel (Reuters, AP, BBC, Kompas, Tempo, The Guardian, NYT), Smithsonian, History.com hanya sebagai pelengkap.
- Setiap link **harus benar-benar dibuka** (WebFetch) dan isinya **mendukung** klaim yang ditempelkan ke situ. Halaman 404, paywall total, halaman beranda generik, atau hasil pencarian = bukan sumber.
- Judul sumber (`t`) ditulis jelas: `Penerbit/Situs: Judul halaman`. Contoh: `NobelPrize.org: Marie Curie, Facts`.
- Sumber harus bisa dibuka **oleh agent** lewat WebFetch, bukan cuma oleh manusia. Situs yang memblokir bot (per Oktober 2026: Investopedia, Britannica, sebagian halaman Nature/NIH) jangan dipakai sebagai salah satu dari 5 sumber wajib, karena Lup nggak bisa memverifikasinya. Boleh ditambahkan sebagai sumber ke-6 dan seterusnya.
- Kalau dua sumber kredibel menyebut angka berbeda, tulis rentangnya dan sebut bahwa sumbernya berbeda. Jangan pilih salah satu diam-diam.
- Dilarang: blog anonim, konten AI, forum, situs clickbait, video tanpa transkrip, situs judi/pinjol.

## 3. Struktur artikel 🤖
Format file: satu JSON per artikel (lihat `pipeline/templates/story.json`).
- `id`: huruf kecil-strip, unik, deskriptif (`victor-lustig`, bukan `artikel1`).
- `cat`: salah satu id di `content/categories.json`. `also` opsional untuk kategori kedua. Kategori baru boleh ditambahkan Kompas di file itu (label, desc, warna light/dark yang kontras dengan kertas krem dan tinta gelap).
- `title` ≤ 95 karakter, `dek` ≤ 240 karakter, `hook` ≤ 170 karakter (satu fakta mengejutkan yang bisa dicek, tampil acak di beranda).
- Minimal **4 bagian** (`sections`) dan **700 kata**. Target ideal 900–1.400 kata. Lebih panjang boleh kalau tetap padat.
- Bagian yang isinya analisis diberi `"kind":"interpretasi"`, pendapat kita diberi `"kind":"opini"`. Default fakta.
- **Gambar wajib** 🤖: `image` = gambar utama, yaitu **sampul**, dan sampul wajib berupa **foto asli** (lihat bagian 3b, perintah pemilik 2026-11-08). Opsional `img` di 1–2 bagian. Semua gambar berlisensi terbuka (lihat bagian 3b). Kalau tulisan memakai perumpamaan atau menjelaskan proses, bagian itu **harus** punya `img` ilustrasi yang menggambarkannya, boleh beranimasi (revisi pemilik 2026-10-23; aturan di `skills/narasi-artikel.md` bagian 13–14).
- Alur yang disarankan: **hook** (kenapa harus peduli) → **konteks** → **inti/mekanisme** (bagian paling daging) → **plot twist / mitos vs fakta** → **so what** (relevansi buat pembaca hari ini).

## 3b. Gambar 🤖
- **Sampul wajib foto asli (perintah pemilik 2026-11-08).** `image` harus foto nyata dari sumber mana pun yang lisensinya terbuka: Wikimedia Commons (Public domain, CC0, CC BY, CC BY-SA), foto domain publik lembaga pemerintah (FEMA, NASA, NOAA, USGS, Library of Congress, NARA), arsip museum/perpustakaan dengan lisensi terbuka, atau bank foto berlisensi terbuka. Ilustrasi buatan sendiri **tidak boleh** jadi sampul; tempatnya di `img` bagian, dan artikel boleh punya keduanya.
- Fotonya harus benar-benar memperlihatkan hal yang dibahas (tempat, tokoh, benda, atau peristiwanya). Foto peristiwa lain yang "mirip" tetap dilarang, lihat aturan kejujuran gambar di bawah.
- Kalau topiknya abstrak dan **tidak ada** foto jujur yang relevan (konsep psikologi, diagram keuangan), jangan diam-diam memakai ilustrasi sebagai sampul: tanya pemilik dulu dan tunggu keputusannya. `validate.mjs` menandai sampul ilustrasi sebagai peringatan, bukan error, supaya artikel lama tidak menjatuhkan build.
- Sumber yang boleh: **Wikimedia Commons** (Public domain, CC0, CC BY, CC BY-SA), foto domain publik pemerintah AS (NASA, NOAA, USGS, Library of Congress tanpa batasan), atau ilustrasi yang kita buat sendiri (SVG di repo, credit "Curioverse").
- Field: `{ "src": "https://upload.wikimedia.org/...", "alt": "deskripsi isi gambar", "caption": "opsional", "credit": "nama pembuat", "license": "CC BY-SA 4.0", "page": "https://commons.wikimedia.org/wiki/File:..." }`.
- Cara dapat `src`: WebFetch halaman `File:` di Commons, ambil URL `upload.wikimedia.org` versi thumbnail lebar ±1280px (pola `/thumb/.../1280px-Nama.jpg`) atau file aslinya kalau lebih kecil. Pastikan URL itu benar-benar ada di halaman.
- Gambar harus relevan dan **jujur**: jangan pakai foto peristiwa lain seolah-olah peristiwa yang dibahas, jangan pakai foto orang lain sebagai tokoh artikel. Caption menyebut tahun/tempat kalau diketahui.
- Ilustrasi sendiri: file SVG di `assets/illustrations/<id>-v1.svg` (dibuat lewat `scripts/illustrations.mjs`), `src` = `/assets/illustrations/<id>-v1.svg`, `credit` = "Curioverse", `license` = "Ilustrasi sendiri (Curioverse)", `page` = link file di GitHub. Cocok untuk konsep (finance, diagram sains, perumpamaan). Boleh beranimasi dengan CSS/SMIL tanpa skrip, wajib punya frame diam yang lengkap dan blok `prefers-reduced-motion`, di bawah 150 KB. Jangan dipakai untuk wajah tokoh asli atau meniru foto peristiwa. Ganti isi gambar → naikkan versi nama file (cache /assets 1 tahun).
- Dilarang: gambar dari Google Images, Getty, Shutterstock, situs berita (hak cipta media), poster film, logo merek, dan gambar AI yang meniru foto peristiwa nyata.

## 4. Suara
- Bahasa Indonesia santai campur Inggris secukupnya, register Gen Z yang hangat: "jujurly", "plot twist", "bestie", "relate" boleh. Untuk **artikel web**, sampai sekitar 5–8 ungkapan Gen Z per artikel (maksimal dua per bagian, nol di kalimat berangka; revisi pemilik 2026-10-23, rincian di `skills/narasi-artikel.md` bagian 10–14). Slide, Reels, dan caption tetap 1 per slide/paragraf. Isi tetap serius dan akurat.
- Artikel diajak ngobrol dengan pembaca: pembuka boleh berupa pertanyaan yang memuat topik (satu per artikel). Istilah atau nama yang terjemahannya aneh dibiarkan dalam bahasa Inggris, ditulis miring dan dijelaskan sekali (contoh: *Occam's razor*). Topik berat dijelaskan dengan perumpamaan yang jelas pemetaannya.
- **Penjelasan ilmiah wajib dianalogikan** ke hal yang mudah banget dipahami, tingkat kalimat, lengkap dengan "Bedanya, ..." (aturan di `skills/narasi-artikel.md` bagian 13b; perintah pemilik 2026-11-03).
- **Pakar disebut "beliau"** saat kata ganti dipakai (aturan di `skills/bahasa.md` bagian 9). Penipu atau pelaku kejahatan tetap "dia".
- Kalimat pendek, satu ide per kalimat. Paragraf 2–5 kalimat.
- Angka besar dikasih pembanding ("setara 4.800 km, kira-kira Jakarta ke Tokyo").
- Hindari: em dash berlebihan, kalimat motivasi kosong, "di era digital ini", "tidak bisa dipungkiri", "mari kita", pembuka berbentuk pertanyaan yang sama berturut-turut di banyak artikel (pertanyaan pembuka yang spesifik dan berganti-ganti boleh).

## 5. Topik sensitif
- **Finance/market/saham**: build otomatis menambah catatan "bukan saran investasi". Tetap dilarang menyuruh beli/jual aset tertentu, menjanjikan return, atau menyebut harga terkini.
- **Scam Files**: fokus ke *psikologi* dan *red flag* yang bikin orang ketipu, plus apa akibat hukumnya. **Dilarang** menulis langkah teknis yang bisa ditiru (skrip penipuan, cara memalsukan dokumen, cara mencuci uang). Setiap artikel scam wajib punya bagian "Red flag yang bisa kamu pakai hari ini".
- **Orang yang masih hidup / kasus hukum**: pakai kata yang tepat sesuai status (diduga, didakwa, divonis, dibebaskan). Wajib sumber dari dokumen pengadilan atau media kredibel. Nggak boleh ada tuduhan baru dari kita.
- **Global news**: hanya peristiwa yang sudah terjadi dan tercatat di minimal 2 media kredibel. Sebutkan tanggal kejadian. Hindari framing partisan; sajikan posisi pihak-pihak secara adil.
- Nggak ada konten kekerasan grafis, kebencian, atau info yang membahayakan.

## 6. Rubrik Lup (skor 1–5)
| Aspek | Yang dicek |
|---|---|
| Akurasi | Semua klaim cocok dengan sumber. Satu klaim salah = skor maksimal 2 |
| Sumber | ≥5 link hidup, relevan, kredibel, beragam |
| Daging | Ada minimal 3 "eh baru tau" yang spesifik dan bersumber |
| Alur & hook | Pembuka bikin penasaran, transisi enak, penutup berkesan sesuai `skills/gaya-pemilik.md` |
| Suara | Sesuai bagian 4, nggak lebay, nggak kaku |
| Keamanan | Sesuai bagian 5 |
| Gambar | Lisensi terbuka terverifikasi di halaman sumbernya, relevan, alt dan caption akurat (masuk must-fix, bukan skor terpisah) |

**Keputusan:**
- `TERBIT`: Akurasi 5, Sumber 5, aspek lain ≥4.
- `REVISI`: ada masalah yang bisa dibenerin Pena dalam satu putaran. Tulis daftar *must-fix* bernomor.
- `TOLAK`: fakta inti salah/nggak bisa diverifikasi, sumber nggak cukup, atau topik melanggar bagian 5.

## 7. Kuota harian
**Tepat satu artikel per hari, tanpa pengecualian** (`max_per_day` = 1). Antrean jalan FIFO: Merpati menerbitkan isi `pipeline/reserve/` yang paling lama dulu, dan Kompas berhenti bikin ide baru selama reserve berisi 2 artikel atau lebih. Ide dari inbox nggak menambah kuota: kalau user menitipkan beberapa ide sekaligus, Kompas mengambil satu dan sisanya antre di `inbox.md` untuk hari-hari berikutnya, satu per hari. Kalau hari itu nggak ada yang lolos, Merpati menerbitkan satu artikel dari `pipeline/reserve/` (cadangan yang sudah lolos review). Kualitas > kuantitas: lebih baik terbit 1 yang mantap daripada 3 yang setengah matang.

## 8. Instagram (Kanvas, Layar, Lup sosial)
- Satu post = satu artikel yang **sudah terbit** di web. Nggak boleh ada angka, nama, atau klaim yang nggak ada di artikel itu.
- **Tepat satu post per hari** (`social.max_posts_per_day` = 1), bergantian: tanggal ganjil carousel (Kanvas), tanggal genap Reels (Layar).
- **Standar bahasa: `pipeline/skills/bahasa.md`. Standar struktur, visual & caption: `pipeline/skills/social-copy.md` (acuannya feed @bbcindonesia).** Post harus bisa dipahami utuh tanpa membuka web. Caption ditulis Corong sesuai bagian 8 skill itu.
- Topik sensitif (RULES bagian 5) berlaku sama: status hukum tepat, tanpa tuduhan baru, tanpa langkah teknis penipuan.
- Desain/video: gaya Curioverse (parchment, tinta, moss, sepia gold, bintang empat sudut), teks besar dan terbaca di HP, tanpa foto stok orang, tanpa logo merek, tanpa gambar AI yang meniru foto nyata. **Reels: setiap adegan wajib punya gambar** (foto Commons/domain publik, ilustrasi Curioverse, atau ilustrasi AI Gemini/Flow berlabel; keputusan pemilik 2026-10-28, detail di `skills/reels-hook.md` bagian 5).
- Format: carousel 7–9 slide JPEG 4:5 (1080×1350, dipotong otomatis dari 3:4), Reels MP4 H.264 + AAC 9:16 1080×1920, 35–55 detik.

### Corong (16.40 WIB)
Editor kejelasan + penulis caption. Lihat `pipeline/agents/corong.md`.

### Lup sosial (17.38 WIB)
Untuk setiap `social/<tgl>/*/post.json` dengan `review.status: "pending"` (yang sudah diedit Corong; kalau belum ada `editor`, nilai juga kejelasannya pakai rubrik `social-copy.md`):
0. **Kejelasan dulu (perintah pemilik 2026-10-23):** istilah sulit yang belum diganti bahasa sehari-hari (termasuk istilah Inggris yang dibiarkan, misal *Occam's razor*) atau hook sampul yang nggak langsung dikenali penonton = `ditolak`, walau faktanya benar. Lihat `social-copy.md` aturan istilah sulit dan hook sampul.
1. Bandingkan setiap teks di slide (`read-design` di Canva) atau di `naskah.md`/`source/index.html` (Reels) dan setiap kalimat caption dengan artikelnya. Satu angka beda = `ditolak`.
2. Lihat visualnya: slide (thumbnail Canva / file JPG yang sudah diunduh) atau `snaps`/frame dari `reel.mp4` (`ffmpeg -ss <t> -i reel.mp4 -frames:v 1 x.jpg`). Teks terpotong, tumpang tindih, glyph kosong, atau salah ketik = `ditolak` (kecuali bisa dibetulkan di caption).
3. Cek media sudah ada di repo (`slide-*.jpg` / `reel.mp4`) dan bukan cuma `remote`. Kalau masih `remote`/`fetch_error`, tulis di notes.
4. Tulis `review: { status: "lolos" | "ditolak", by: "lup", notes: "<alasan singkat>" }`. Commit + push. Hanya yang `lolos` yang diposting jam 19.00.
5. **Wajib ada post setiap hari.** `ditolak` bukan akhir: begitu keputusan revisi di-push, **langsung** panggil agent yang bertanggung jawab lewat `fire_trigger` dengan daftar must-fix bernomor (desain carousel → Kanvas `trig_01WN127A3ob8rzm6WituMcGb`; Reels → Layar `trig_01Nj5TNP1gbnbHqV4tGbhJ7g`; caption/kejelasan yang tak bisa Lup betulkan sendiri → Corong `trig_018gaPTfH4k8Yv3uEA8R3wB3`). Isi teks fire: tanggal, folder post, must-fix, "jangan bikin post baru", dan perintah untuk fire balik Lup sosial (`trig_01PgudxNzeP14iZkeWdcsLut`) setelah media baru terunduh. Catat di notes siapa yang dipanggil dan jam berapa.

### Putaran revisi sosial
- Agent yang dipanggil hanya memperbaiki must-fix (bagian "Sesi revisi" di file agent-nya), push, lalu fire Lup sosial dengan teks "Re-review revisi <agent> <tgl>".
- Lup sosial yang di-fire untuk re-review: cek ulang **seluruh** post (bukan cuma slide yang diubah). Kalau masih salah, panggil lagi agent terkait (putaran berikutnya). Kalau `lolos` dan workflow "Posting Instagram" hari ini sudah lewat (post.status `skipped`, atau jam sudah lewat 18.50 WIB), jalankan ulang workflow `instagram-post.yml` lewat GitHub `actions_run_trigger` (workflow_dispatch, input `date` = <tgl>) supaya post tetap naik hari itu.
- Kalau sampai 23.00 WIB belum ada yang lolos, kabari pemilik lewat ringkasan dengan baris pertama "⚠ PERLU MANUSIA".

## 9. Hari Minggu libur
- Setiap hari Minggu (Asia/Jakarta), Curioverse dan Titi World libur total. Tidak ada agen yang dijalankan, tidak ada posting Instagram, Facebook, atau Threads, dan tidak ada upload YouTube.
- Hope dan penjaga jadwal tidak memicu agen, tidak memantau rantai, dan tidak mengirim laporan pada hari Minggu. Kalau sebuah run tetap sempat jalan di hari Minggu, ia berhenti dan menulis satu baris "Minggu libur, tidak ada yang dikerjakan".
- Mandor (Titi World) tidak berpatroli pada hari Minggu.
- Yang sudah terjadwal Sabtu tetap terbit Sabtu. Tidak ada yang disiapkan untuk Minggu.
- Senin kembali normal, mulai dari jadwal Senin pagi.

## Video TITIK PENASARAN (aturan pemilik 16 Des 2026)
Untuk video rakitan TITIK PENASARAN yang juga tayang di akun Curioverse, ikuti `docs/IDENTITAS-VIDEO-TITIK-PENASARAN.md` dan `docs/ATURAN-RAKIT-EFEK-REFERENCE.md` di repo `afreshialaff/titi-world`: tiap video dirancang dari ceritanya (musik, style tulisan, efek, penyampaian berbeda), efek harus empatik, pop-up hanya informasi tambahan bersumber, dan tidak ada subtitle dobel.
