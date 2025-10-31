from tracker.penilaian import Penilaian
from tracker.mahasiswa import Mahasiswa


class RekapKelas:
    """Kelas untuk merekap data mahasiswa dan nilai mereka."""

    def __init__(self):
        """Inisialisasi struktur data penyimpanan mahasiswa per NIM."""
        self._by_nim = {}  # nim -> dict { 'mhs': Mahasiswa, 'nilai': Penilaian }

    def tambah_mahasiswa(self, mhs):
        """Menambahkan objek Mahasiswa baru ke dalam rekap."""
        self._by_nim[mhs.nim] = {'mhs': mhs, 'nilai': Penilaian()}

    def set_hadir(self, nim, persen):
        """Mengatur persentase kehadiran mahasiswa berdasarkan NIM."""
        item = self._by_nim.get(nim)
        if not item:
            raise KeyError("NIM tidak ditemukan")
        item['mhs'].hadir_persen = persen

    def set_penilaian(self, nim, quiz=None, tugas=None, uts=None, uas=None):
        """Mengatur nilai quiz, tugas, UTS, dan UAS mahasiswa berdasarkan NIM."""
        item = self._by_nim.get(nim)
        if not item:
            raise KeyError("NIM tidak ditemukan")

        p = item['nilai']
        if quiz is not None:
            p.quiz = quiz
        if tugas is not None:
            p.tugas = tugas
        if uts is not None:
            p.uts = uts
        if uas is not None:
            p.uas = uas

    def predikat(self, skor):
        """Mengembalikan huruf predikat (A–E) berdasarkan skor akhir."""
        if skor >= 85:
            return "A"
        elif skor >= 75:
            return "B"
        elif skor >= 65:
            return "C"
        elif skor >= 50:
            return "D"
        else:
            return "E"

    def rekap(self):
        """Membuat daftar rekap nilai seluruh mahasiswa."""
        rows = []
        for nim, d in self._by_nim.items():
            m = d['mhs']
            p = d['nilai']
            akhir = p.nilai_akhir()
            rows.append({
                'nim': nim,
                'nama': m.nama,
                'hadir': m.hadir_persen,
                'akhir': akhir,
                'predikat': self.predikat(akhir),
            })
        return rows
