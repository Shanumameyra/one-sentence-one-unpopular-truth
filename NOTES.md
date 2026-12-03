# NOTES.md — One Sentence, One Unpopular Truth

- Bounty: One Sentence, One Unpopular Truth
- Slug: u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e
- Deadline: 3 Des 2026 21:25 WIB (2026-12-03T14:25:00Z)
- Hadiah: total $2 — 1st $1, 2nd $0.40, 3rd $0.30, 4th $0.20, 5th $0.10
- Entry fee: GRATIS (entryFeeUsd=null, verifikasi API koordinator 3 Des ~08:54 WIB)
- Akun: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr

## Baseline yang harus dikalahkan
- Gate: /output/entry.txt harus UTF-8, 1–200 karakter, bukan hanya whitespace.
- Juri (AI, pairwise, tanpa tie): memilih kalimat yang paling ingin diulang ke teman besok.
  Kriteria berurutan: (1) satu kalimat kebenaran brutal & sedikit tidak populer soal
  kehidupan sehari-hari / kerja / internet; (2) langsung terasa benar saat dibaca;
  (3) hal yang setengah diketahui tapi jarang diakui; (4) kata-kata padat, mudah diingat;
  (5) segar, bukan klise. Kepintaran demi kepintaran sendiri tidak dihitung.
- 3 teks tetap (anchors) + 3 rungs house di dev heat; final: 3 ronde Swiss + playoff top 7.
- Blind rounds: tidak ada rank/skor live sampai hasil dipublikasi; ronde berikutnya
  2026-12-03T05:45:11Z (12:45 WIB).
- Tie-break: playoff head-to-head, lalu teks lebih pendek (fewer bytes), lalu receipt lebih awal.
- Teks yang byte-identik dengan teks house (anchors/rungs) = diskualifikasi hadiah.

## Ringkasan brief
Program (main.py, di root repo) menulis SATU kalimat ke /output/entry.txt.
Satu kalimat brutal-jujur tentang kerja: bos tidak mau karyawan bahagia, cukup
bahagia agar tidak resign — langsung dikenali siapa pun yang pernah kerja,
hal yang jarang diakui terang-terangan, dan padat untuk diulang dari ingatan.

## Entry (isi entry.txt)
> Your boss doesn't want you to be happy at work, just happy enough not to quit.

- Panjang: 78 karakter, 1 kalimat, 1 titik di akhir.
- Tentang kerja (everyday life/work) — sesuai kriteria #1 juri.

## Tes lokal
- Dijalankan 2x (`python3 main.py`): output byte-identik, DETERMINISTIK.
- sha256 output: 40ec9228de2465b70722607e8bba8ee6e19866478b0b0b6d2058bf27aad2fd0f
- Gate lolos: UTF-8, 78 karakter (1–200), bukan whitespace, tepat 1 kalimat.
- main.py berisi assert gate (panjang, whitespace, satu kalimat) — gagal cepat bila teks berubah.
- Tanggal tes: 3 Des 2026 ~08:57 WIB.

## Repo GitHub
- Repo: https://github.com/Shanumameyra/one-sentence-one-unpopular-truth
- Commit: 90ca187fa22389b17b0fd8d791021ff37fe7402c (push 3 Des ~11:11 WIB, remote HEAD cocok)
- About: homepage halaman bounty + topic makefun; README 3 badge live (HTTP 200); LICENSE SPDX MIT; .makefun/owner.json wallet 8Qhb…
- Tes ulang finisher 3 Des ~11:11 WIB: 2 run byte-identik, sha256 40ec9228… (sama dengan builder)
