class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self._hadir_persen = 0.0 # protected (konvensi)

    @property
    def hadir_persen(self):
        return self._hadir_persen
    
    @hadir_persen.setter
    def hadir_persen(self, v):
        if v < 0 or v > 100:
            raise ValueError("hadir_persen harus 0..100")
        self._hadir_persen = float(v)

    def __repr__(self):
         return "<Mahasiswa {} {} hadir={:.2f}%>".format(self.nim,
self.nama, self.hadir_persen)