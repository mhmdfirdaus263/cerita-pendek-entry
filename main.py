"""Entry for 'Cerita Pendek Terbaik untuk Animasi AI' (make.fun).

Writes one short story (in Indonesian) to /output/entry.txt.
"""
import os

ENTRY = """Nara, penjaga mercusuar terakhir, sudah sepuluh tahun menyalakan lampu sendirian. Setiap malam ia menulis surat untuk laut, memasukkannya ke botol, lalu melemparkannya dari balkon. Suatu pagi, botolnya kembali — di dalamnya ada jawaban, ditulis tangan yang sama persis dengan tangannya. 'Terima kasih sudah menjaga cahaya,' begitu isinya. 'Sekarang giliranku.' Malam itu, untuk pertama kalinya, Nara mematikan lampu mercusuar. Dan dari ujung cakrawala, seribu cahaya kecil menjawab — perahu-perahu kertas yang ia kirim selama ini, pulang membawa bintang."""


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
