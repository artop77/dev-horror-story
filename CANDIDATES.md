# Kandidat — The One-Sentence Dev Horror Story

Gate: /output/entry.txt UTF-8, 1–200 karakter, SATU kalimat.
Judge: pairwise glm-5.3-flash, 3 Swiss rounds + playoff top 5.
DILARANG pakai 5 klise: deploy Jumat malam, database tanpa backup,
bug production-only, password ter-commit, rm -rf di folder salah.
Diferensiasi: horor yang baru ketahuan belakangan / dampak tertunda;
horor "sistem diam-diam tidak bekerja"; payoff twist temporal di ujung.

## Kandidat

1. (145 karakter)
The 3 a.m. alert woke me for a service I had never heard of, owned by a team that no longer existed, failing in a way no one alive could explain.

2. (170 karakter) — PILIHAN UTAMA
The migration passed every test because the tests ran against an empty database, and by the time anyone noticed, the real data had already been reshaped beyond recognition.

3. (147 karakter)
Our test suite was green for six months because the CI job had been silently skipped, and the first real run failed on a bug we shipped in January.

4. (varian dari 2, 164 karakter)
The migration passed every test because the tests ran against an empty database, and by the time anyone noticed, the live data had already been reshaped beyond recognition.

5. (varian dari 3, 150 karakter)
Our test suite stayed green for six months because the CI job had been silently skipped, and the first real run failed on a bug we shipped in January.

## Alasan pilih #2
- Nightmare nyata dan spesifik: migrasi merusak data produksi yang tidak bisa dikembalikan.
- Twist temporal di ujung: "by the time anyone noticed" — horor baru ketahuan setelah kerusakan selesai.
- Payoff jelas: data "reshaped beyond recognition" = kerusakan permanen, bukan sekadar error.
- Bukan satu pun dari 5 klise yang dilarang.
- Satu kalimat, 170 karakter, di bawah batas 200.
