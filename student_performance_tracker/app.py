"""
Program utama untuk rekap nilai dan kehadiran mahasiswa.
Memuat data CSV, menambah data manual, serta menyimpan laporan ke Markdown.
"""

from tracker.mahasiswa import Mahasiswa
from tracker.rekap_kelas import RekapKelas
from tracker.report import build_markdown_report, save_text, letter_grade
from pathlib import Path


def tampilkan_rekap(rows):
    """Menampilkan hasil rekap nilai ke terminal."""
    print("\nNIM        | Nama         | Hadir% | Akhir  | Pred")
    print("----------------------------------------------------")
    for r in rows:
        print("{:<10} | {:<12} | {:>6.2f} | {:>6.2f} | {}".format(
            r['nim'], r['nama'], r['hadir'], r['akhir'], r['predikat']
        ))
    print()


def menu():
    """Menampilkan menu utama untuk mengelola data nilai dan presensi."""
    r = RekapKelas()
    BASE_DIR = Path(__file__).resolve().parent
    data_dir = BASE_DIR / "data"

    while True:
        print("=== Student Performance Tracker ===")
        print("1) Muat data dari CSV")
        print("2) Tambah mahasiswa")
        print("3) Ubah presensi")
        print("4) Ubah nilai")
        print("5) Lihat rekap")
        print("6) Simpan laporan Markdown")
        print("7) Keluar")

        pilih = input("Pilih: ").strip()
        try:
            if pilih == "1":
                # Muat data presensi dan nilai dari CSV
                from tracker.attendance import load_attendance
                from tracker.grades import load_grades
                att = load_attendance(data_dir / "attendance.csv")
                grd = load_grades(data_dir / "grades.csv")

                idx_grades = {g["student_id"]: g for g in grd}
                for row in att:
                    m = Mahasiswa(row["student_id"], row["name"])
                    r.tambah_mahasiswa(m)
                    weeks = [k for k in row.keys() if k.startswith("week")]
                    if weeks:
                        total = len(weeks)
                        hadir = sum(int(row[w].strip() or 0) for w in weeks if row[w].strip() != "")
                        r.set_hadir(m.nim, round(hadir / total * 100.0, 2))

                for nim in list(r._by_nim.keys()):
                    g = idx_grades.get(nim)
                    if g:
                        r.set_penilaian(
                            nim,
                            quiz=float(g.get("quiz", 0) or 0),
                            tugas=float(g.get("assignment", 0) or 0),
                            uts=float(g.get("mid", 0) or 0),
                            uas=float(g.get("final", 0) or 0),
                        )
                print(" Data dimuat dari CSV.")

            elif pilih == "2":
                """Tambah mahasiswa baru secara manual."""
                nim = input("NIM: ").strip()
                nama = input("Nama: ").strip()
                m = Mahasiswa(nim, nama)
                r.tambah_mahasiswa(m)
                print(" Mahasiswa ditambahkan.")

            elif pilih == "3":
                """Ubah persentase kehadiran mahasiswa."""
                nim = input("NIM: ").strip()
                hadir = float(input("Hadir %: ").strip())
                r.set_hadir(nim, hadir)
                print(" Hadir diset.")

            elif pilih == "4":
                """Ubah nilai mahasiswa (quiz, tugas, UTS, UAS)."""
                nim = input("NIM: ").strip()
                q = float(input("Quiz: ").strip())
                t = float(input("Tugas: ").strip())
                u = float(input("UTS: ").strip())
                a = float(input("UAS: ").strip())
                r.set_penilaian(nim, quiz=q, tugas=t, uts=u, uas=a)
                print(" Nilai diset.")

            elif pilih == "5":
                """Tampilkan hasil rekap nilai di terminal."""
                tampilkan_rekap(r.rekap())

            elif pilih == "6":
                """Simpan hasil rekap ke file Markdown."""
                rows = []
                for item in r.rekap():
                    rows.append({
                        "student_id": item["nim"],
                        "name": item["nama"],
                        "attendance_rate": item["hadir"],
                        "final_score": item["akhir"],
                    })
                md = build_markdown_report(rows)
                save_text(BASE_DIR / "out.md", md)
                print(" Laporan Markdown tersimpan sebagai out.md")

            elif pilih == "7":
                """Keluar dari program."""
                print("Bye.")
                break

            else:
                print("Pilihan tidak dikenal.")

        except Exception as e:
            print(" Error:", e)


if __name__ == '__main__':
    menu()
