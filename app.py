from flask import Flask, render_template, request
import csv
import os
from datetime import datetime

# 1. INISIALISASI APLIKASI
app = Flask(__name__)
CSV_FILE = 'laporan_stock_fuel_oil.csv'

# 2. FUNGSI UNTUK MENYIMPAN KE CSV
def save_to_csv(data):
    # Cek apakah file CSV sudah ada atau belum
    file_baru = not os.path.isfile(CSV_FILE)
    
    with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Jika file baru dibuat, tuliskan Judul Kolom (Header) terlebih dahulu
        # Kolom 'Nama Fuelman' saya letakkan setelah Shift
        if file_baru:
            writer.writerow(['Waktu Input Sistem', 'Tanggal Stock', 'Shift', 'Nama Fuelman', 'ID Tangki', 'Tinggi Tera', 'Kategori', 'Deskripsi Barang', 'Stok Sistem', 'Stock Fisik', 'Selisih', 'Status'])
        # Setelah judul kolom dibuat (atau jika file sudah ada), simpan datanya
        writer.writerow(data)

# 3. MENGATUR HALAMAN AWAL (MENU)
@app.route('/')
def index():
    # Menampilkan file index.html saat web pertama kali dibuka
    return render_template('index.html')

# 4. MENGATUR HALAMAN INPUT DATA
@app.route('/input/<kategori>', methods=['GET', 'POST'])
def input_data(kategori):
    # Menentukan judul kategori di halaman web agar rapi
    nama_kategori = "Fuel (Bahan Bakar)" if kategori == 'fuel' else "Oil & Grease (Pelumas)"

    # JIKA USER MENEKAN TOMBOL "SIMPAN SEMUA DATA" (Metode POST)
    if request.method == 'POST':
        # Mengambil data Tanggal dan Shift yang cuma ada 1 di form
        tanggal = request.form['tanggal']
        shift = request.form['shift']

        # Mengambil data dari Tabel (karena banyak, bentuknya menjadi List / Array)
        tangki_list = request.form.getlist('tangki[]')
        nama_fuelman_list = request.form.getlist('nama_fuelman[]') # Ini data baru kita
        nama_barang_list = request.form.getlist('nama_barang[]')
        stok_sistem_list = request.form.getlist('stok_sistem[]')
        tinggi_tera_list = request.form.getlist('tinggi_tera[]')
        stock_fisik_list = request.form.getlist('stock_fisik[]')

        waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        jumlah_disimpan = 0

        # PROSES LOOPING (Memeriksa baris tabel satu per satu)
        # len(tangki_list) artinya menghitung ada berapa total baris tangki di HTML
        for i in range(len(tangki_list)):
            
            # Cek: Apakah kolom 'Stock Fisik' di baris ini diisi angka?
            # Jika tidak kosong, berarti tangki ini dicek, mari kita simpan!
            if stock_fisik_list[i].strip() != "":
                
                # Mengambil data sesuai urutan baris ke-[i]
                tangki = tangki_list[i]
                nama_fuelman = nama_fuelman_list[i]
                nama_barang = nama_barang_list[i]
                
                # Mengubah teks angka menjadi desimal (float). Jika kosong, anggap 0.
                try:
                    stok_sistem = float(stok_sistem_list[i]) if stok_sistem_list[i] else 0.0
                    tinggi_tera = float(tinggi_tera_list[i]) if tinggi_tera_list[i] else 0.0
                    stock_fisik = float(stock_fisik_list[i])
                except ValueError:
                    continue # Kalau ada salah ketik huruf di kolom angka, abaikan baris ini

                # Menghitung selisih dan menentukan status
                selisih = stock_fisik - stok_sistem
                if selisih == 0:
                    status = "Balance"
                elif selisih > 0:
                    status = "Surplus (Lebih)"
                else:
                    status = "Losses (Kurang)"

                # Menyusun data secara berurutan persis seperti susunan kolom CSV di atas
                data_baru = [waktu_sekarang, tanggal, shift, nama_fuelman, tangki, tinggi_tera, nama_kategori, nama_barang, stok_sistem, stock_fisik, selisih, status]
                
                # Simpan ke CSV
                save_to_csv(data_baru)
                jumlah_disimpan += 1 # Tambah angka penghitung keberhasilan

        # Menampilkan pesan setelah berhasil menyimpan
        pesan_sukses = f"""
        <div style="font-family: Arial; text-align: center; margin-top: 50px;">
            <h2 style="color: green;">{jumlah_disimpan} Data Tangki berhasil disimpan!</h2>
            <p>Tanggal: {tanggal} | {shift}</p>
            <br>
            <a href="/input/{kategori}" style="padding: 10px 20px; background: #007bff; color: white; text-decoration: none; border-radius: 5px;">Input Data Lagi</a>
            <a href="/" style="padding: 10px 20px; background: #6c757d; color: white; text-decoration: none; border-radius: 5px; margin-left: 10px;">Kembali ke Menu Awal</a>
        </div>
        """
        return pesan_sukses

    # JIKA USER BARU MEMBUKA HALAMAN (Metode GET), tampilkan form-nya
    return render_template('form.html', kategori=kategori, nama_kategori=nama_kategori)

# 5. PERINTAH MENJALANKAN SERVER
if __name__ == '__main__':
    app.run(debug=True, port=5000)