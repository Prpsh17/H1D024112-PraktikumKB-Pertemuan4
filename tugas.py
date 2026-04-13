import tkinter as tk
from tkinter import messagebox

# DATA KERUSAKAN & GEJALA
# Struktur: "Nama Kerusakan": ["Gejala1", "Gejala2", ...]
database_kerusakan = {
    "RAM Rusak": ["blue_screen", "restart_sendiri", "program_crash"],
    "Overheat Prosesor": ["panas_berlebih", "restart_sendiri", "kipas_berisik"],
    "Hardisk Corrupt": ["loading_lambat", "file_hilang", "bunyi_klik"],
    "VGA Bermasalah": ["layar_artefak", "no_display", "game_crash"],
    "PSU Lemah": ["komputer_mati_tiba", "restart_sendiri", "komponen_tidak_terdeteksi"]
}

# DATA SOLUSI
# Struktur: "Nama Kerusakan": "Solusi singkat"
database_solusi = {
    "RAM Rusak": "Coba bersihkan pin RAM dengan penghapus karet, lalu pasang kembali dengan benar.",
    "Overheat Prosesor": "Bersihkan debu pada heatsink dan kipas, lalu ganti thermal paste yang mengering.",
    "Hardisk Corrupt": "Jalankan perintah 'chkdsk /f /r' dan segera backup data penting Anda.",
    "VGA Bermasalah": "Bersihkan slot VGA dan update/reinstall driver GPU dari situs resmi.",
    "PSU Lemah": "Cek tegangan output PSU dengan multimeter, pertimbangkan ganti PSU berdaya lebih besar."
}

# DAFTAR SEMUA GEJALA UNTUK PERTANYAAN
semua_gejala = [
    ("blue_screen",               "Apakah komputer sering mengalami Blue Screen (BSOD)?"),
    ("restart_sendiri",           "Apakah perangkat sering restart sendiri tanpa sebab?"),
    ("program_crash",             "Apakah program sering crash atau not responding?"),
    ("panas_berlebih",            "Apakah bagian bawah laptop / casing PC terasa sangat panas?"),
    ("kipas_berisik",             "Apakah kipas pendingin mengeluarkan suara keras?"),
    ("loading_lambat",            "Apakah proses membuka file atau program sangat lambat?"),
    ("file_hilang",               "Apakah ada file yang tiba-tiba hilang atau tidak bisa dibuka?"),
    ("bunyi_klik",                "Apakah terdengar bunyi klik-klik dari dalam perangkat?"),
    ("layar_artefak",             "Apakah layar menampilkan kotak, garis, atau warna aneh?"),
    ("no_display",                "Apakah layar / monitor tidak menampilkan gambar sama sekali?"),
    ("game_crash",                "Apakah game atau aplikasi berat sering crash atau keluar sendiri?"),
    ("komputer_mati_tiba",        "Apakah komputer mendadak mati total saat sedang digunakan?"),
    ("komponen_tidak_terdeteksi", "Apakah ada komponen (USB/hardisk/RAM) yang tidak terdeteksi?"),
]

class AplikasiPakar:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Kerusakan Komputer")
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Label Pertanyaan
        self.label_tanya = tk.Label(root, text="Selamat Datang di Sistem Pakar", font=("Arial", 12))
        self.label_tanya.pack(pady=20)

        # Tombol Mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya)
        self.btn_mulai.pack(pady=10)

        # Frame Tombol Jawaban (Disembunyikan di awal)
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=10, command=lambda: self.jawab('y'))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=10, command=lambda: self.jawab('t'))

        self.btn_ya.pack(side=tk.LEFT, padx=10)
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget()  # Sembunyikan tombol mulai
        self.frame_jawaban.pack(pady=20)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=teks)
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)

        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil = []
        for kerusakan, syarat in database_kerusakan.items():
            # Cek apakah gejala_terpilih mengandung semua syarat kerusakan
            if all(s in self.gejala_terpilih for s in syarat):
                solusi = database_solusi[kerusakan]
                hasil.append(f"- {kerusakan}\n  Solusi: {solusi}")

        if hasil:
            kesimpulan = "\n\n".join(hasil)
        else:
            kesimpulan = "Tidak terdeteksi kerusakan yang cocok."

        messagebox.showinfo("Hasil Diagnosa", f"Berdasarkan gejala Anda:\n\n{kesimpulan}")

        # Reset ke awal
        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=10)
        self.label_tanya.config(text="Diagnosa Selesai. Ingin mengulang?")

# Menjalankan Aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x250")
    app = AplikasiPakar(root)
    root.mainloop()