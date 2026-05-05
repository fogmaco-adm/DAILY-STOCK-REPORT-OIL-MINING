import csv
import os
from datetime import datetime

def input_stock_fuel_oil():
    # Nama file penyimpanan
    nama_file = 'laporan_stock_fuel_oil.csv'
    file_baru = not os.path.isfile(nama_file)

    # Membuka file CSV untuk menambahkan data
    with open(nama_file, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        
        # Header tabel khusus Fuel & Oil
        if file_baru:
            writer.writerow(['Waktu Input', 'Shift', 'ID Tangki/Lokasi', 'Kategori', 'Deskripsi Barang', 'Stok Sistem (Liter)', 'Stok Aktual (Liter)', 'Selisih (Liter)', 'Status'])

        print("="*55)
        print("     PROGRAM STOCK TAKING FUEL & OIL (SOUNDING)")
        print("="*55)
        
        # Input shift biasanya berlaku untuk satu sesi pendataan penuh
        shift = input("Masukkan Shift Saat Ini (Siang/Malam) : ")
        print("\n* Ketik 'exit' pada ID Tangki untuk mengakhiri sesi.\n")

        while True:
            tangki = input("Masukkan ID Tangki / Lokasi : ")
            
            if tangki.lower() == 'exit':
                break

            # Memilih kategori
            print("  [1] Fuel (Bahan Bakar)   [2] Oil (Pelumas)")
            pilihan_kat = input("  Pilih Kategori (1/2)      : ")
            kategori = "Fuel" if pilihan_kat == '1' else "Oil"

            nama_barang = input(f"Masukkan Jenis {kategori} (misal: Biosolar, Meditran) : ")
            
            # Memastikan input berupa angka (menggunakan float untuk mengakomodasi desimal)
            try:
                stok_sistem = float(input("Stok di Sistem (Liter)      : "))
                # Stok aktual untuk fuel biasanya didapat dari hasil konversi sounding (dipstick)
                stok_aktual = float(input("Stok Aktual / Sounding (L)  : "))
            except ValueError:
                print("-> ERROR: Masukkan angka yang valid! (Gunakan tanda titik '.' untuk desimal)\n")
                continue

            # Menghitung selisih (Losses / Surplus)
            selisih = stok_aktual - stok_sistem
            
            if selisih == 0:
                status = "Balance"
            elif selisih > 0:
                status = "Surplus (Lebih)"
            else:
                status = "Losses (Kurang)"

            # Mengambil waktu saat ini
            waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Menyimpan data ke CSV
            writer.writerow([waktu_sekarang, shift, tangki, kategori, nama_barang, stok_sistem, stok_aktual, selisih, status])
            
            print(f"[*] Berhasil disimpan! -> {tangki} | {nama_barang}")
            # Format angka dibatasi 2 angka di belakang koma (.2f)
            print(f"    Selisih: {selisih:.2f} Liter ({status})\n")

    print("="*55)
    print("Sesi Stock Taking Fuel & Oil Selesai.")
    print(f"Laporan tersimpan di: {nama_file}")
    print("="*55)

# Menjalankan program utama
if __name__ == "__main__":
    input_stock_fuel_oil()
