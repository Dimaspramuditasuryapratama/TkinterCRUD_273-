import tkinter as tk
from tkinter import messagebox
import sqlite3


def connect_db():
    """Membuat koneksi ke database dan memastikan tabel 'nilai_siswa' ada."""
    conn = sqlite3.connect('prediksi_prodi.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY,
            nama_siswa TEXT NOT NULL,
            biologi INTEGER,
            fisika INTEGER,
            inggris INTEGER,
            prediksi_fakultas TEXT
        )
    ''')
    conn.commit()
    return conn

# --- 2. Logika Prediksi ---
def prediksi_fakultas(biologi, fisika, inggris):
    """Menentukan prediksi fakultas berdasarkan nilai tertinggi."""
    
    # Membuat dictionary untuk memudahkan perbandingan
    nilai_map = {
        'Kedokteran': biologi,
        'Teknik': fisika,
        'Bahasa': inggris
    }
    
    # Mendapatkan nilai maksimum
    nilai_max = max(biologi, fisika, inggris)
    
    # Mencari kunci (fakultas) yang memiliki nilai maksimum
    for fakultas, nilai in nilai_map.items():
        if nilai == nilai_max:
            return fakultas
            
    # Kasus jika semua nilai sama (secara teori ini harusnya tidak tercapai jika perbandingan di atas benar)
    return "Umum"

# --- 3. Fungsi Aksi Tombol Submit ---
def submit_nilai():
    """Mengambil data dari entry, melakukan prediksi, dan menyimpan ke DB."""
    try:
        # Ambil data dari Entry
        nama = entry_nama.get()
        biologi = int(entry_biologi.get())
        fisika = int(entry_fisika.get())
        inggris = int(entry_inggris.get())
        
        # Validasi sederhana: pastikan nilai antara 0-100
        if not (0 <= biologi <= 100 and 0 <= fisika <= 100 and 0 <= inggris <= 100):
            messagebox.showerror("Input Error", "Nilai harus dalam rentang 0 hingga 100.")
            return

        # Lakukan Prediksi
        hasil_prediksi = prediksi_fakultas(biologi, fisika, inggris)
        
        # Tampilkan Hasil Prediksi
        label_hasil.config(text=f"Prediksi Fakultas: {hasil_prediksi}")

        # Simpan ke Database
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
            VALUES (?, ?, ?, ?, ?)
        ''', (nama, biologi, fisika, inggris, hasil_prediksi))
        conn.commit()
        conn.close()
        
        messagebox.showinfo("Sukses", f"Data {nama} berhasil disimpan dengan prediksi **{hasil_prediksi}**.")
        
        # Bersihkan Entry setelah sukses
        entry_nama.delete(0, tk.END)
        entry_biologi.delete(0, tk.END)
        entry_fisika.delete(0, tk.END)
        entry_inggris.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Input Error", "Pastikan semua kolom nilai diisi dengan angka bulat.")
    except Exception as e:
        messagebox.showerror("Error Database", f"Terjadi kesalahan saat menyimpan data: {e}")

# --- 4. Konfigurasi Jendela Utama Tkinter ---
root = tk.Tk()
root.title("Prediksi Fakultas Mahasiswa")
root.geometry("400x300") # Mengatur ukuran jendela

# Menginisialisasi koneksi DB saat aplikasi dimulai
connect_db().close()

# --- 5. Membuat Widget Input (Label dan Entry) ---

# Label Judul
label_judul = tk.Label(root, text="Sistem Prediksi Prodi", font=('Arial', 14, 'bold'))
label_judul.pack(pady=10)

# Nama Siswa
label_nama = tk.Label(root, text="Nama Siswa:")
label_nama.pack()
entry_nama = tk.Entry(root)
entry_nama.pack()

# Nilai Biologi
label_biologi = tk.Label(root, text="Nilai Biologi:")
label_biologi.pack()
entry_biologi = tk.Entry(root)
entry_biologi.pack()

# Nilai Fisika
label_fisika = tk.Label(root, text="Nilai Fisika:")
label_fisika.pack()
entry_fisika = tk.Entry(root)
entry_fisika.pack()

# Nilai Inggris
label_inggris = tk.Label(root, text="Nilai Inggris:")
label_inggris.pack()
entry_inggris = tk.Entry(root)
entry_inggris.pack()

# --- 6. Tombol Submit ---
button_submit = tk.Button(root, text="Submit Nilai & Prediksi", command=submit_nilai, bg='lightblue', fg='black')
button_submit.pack(pady=15)

# --- 7. Label Hasil Prediksi ---
label_hasil = tk.Label(root, text="Prediksi Fakultas: -", font=('Arial', 12, 'bold'))
label_hasil.pack()

# --- 8. Memulai Event Loop ---
root.mainloop()