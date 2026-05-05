from flask import Flask, render_template, request
import csv
import os
from datetime import datetime

app = Flask(__name__)

CSV_FILE = 'laporan_stock_fuel_oil.csv'

def save_to_csv(data):
    file_baru = not os.path.isfile(CSV_FILE)
    with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Menambahkan kolom Tinggi Tera dan mengganti nama Stok Aktual menjadi Stock Fisik
        if file_baru:
            writer.writerow(['Waktu Input Sistem', 'Tanggal Stock', 'Shift', 'ID Tangki', 'Tinggi Tera', 'Kategori', 'Deskripsi Barang', 'Stok Sistem', 'Stock Fisik', 'Selisih', 'Status'])
        writer.writerow(data)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/input/<kategori>', methods=['GET', 'POST'])
def input_data(kategori):
    nama_kategori = "Fuel (Bahan Bakar)" if kategori == 'fuel' else "Oil & Grease (Pelumas)"

    if request.method == 'POST':
        # Mengambil data dari form HTML
        tanggal = request.form['tanggal']
        shift = request.form['shift']
        tangki = request.form['tangki']
        tinggi_tera = float(request.form['tinggi_tera'])  # Kolom baru
        nama_barang = request.form['nama_barang']
        stok_sistem = float(request.form['stok_sistem'])
        stock_fisik = float(request.form['stock_fisik'])  # Pengganti stok_aktual

        # Menghitung selisih
        selisih = stock_fisik - stok_sistem
        if selisih == 0:
            status = "Balance"
        elif selisih > 0:
            status = "Surplus (Lebih)"
        else:
            status = "Losses (Kurang)"

        waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Urutan penyimpanan data sesuai dengan header CSV baru
        data_baru = [waktu_sekarang, tanggal, shift, tangki, tinggi_tera, nama_kategori, nama_barang, stok_sistem, stock_fisik, selisih, status]
        save_to_csv(data_baru)

        pesan_sukses = f"""
        <div style="font-family: Arial; text-align: center; margin-top: 50px;">
            <h2 style="color: green;">Data {tangki} ({nama_barang}) berhasil disimpan!</h2>
            <p>Tanggal: {tanggal} | {shift}</p>
            <p>Tinggi Tera: {tinggi_tera} | Selisih: <b>{selisih:.2f} ({status})</b></p>
            <br>
            <a href="/input/{kategori}" style="padding: 10px 20px; background: #007bff; color: white; text-decoration: none; border-radius: 5px;">Input Data Lagi</a>
            <a href="/" style="padding: 10px 20px; background: #6c757d; color: white; text-decoration: none; border-radius: 5px; margin-left: 10px;">Kembali ke Menu Awal</a>
        </div>
        """
        return pesan_sukses

    return render_template('form.html', kategori=kategori, nama_kategori=nama_kategori)

if __name__ == '__main__':
    app.run(debug=True, port=5000)