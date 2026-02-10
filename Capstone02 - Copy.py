from prettytable import PrettyTable
import math

# Database Stock Gudang
Storage = [
    {'ID': 'B001', 'Nama': 'Semen', 'Harga': 50000, 'Stok': 100, 'Satuan': 'Sack', 'Kategori': 'Bahan Bangunan'},
    {'ID': 'B002', 'Nama': 'Cat Tembok', 'Harga': 75000, 'Stok': 50, 'Satuan': 'Galon', 'Kategori': 'Bahan Bangunan'},
    {'ID': 'B003', 'Nama': 'Paku', 'Harga': 20000, 'Stok': 200, 'Satuan': 'Kg', 'Kategori': 'Perkakas'},
]

def display_storage(data):
    if not data:
        print("\n--- Gudang Kosong ---")
        return
    table = PrettyTable()
    table.field_names = ["ID Barang", "Nama Barang", "Harga Barang", "Stok Barang", "Satuan", "Kategori Barang"]
    for item in data:
        table.add_row([item["ID"], item["Nama"], item["Harga"], item["Stok"], item["Satuan"], item["Kategori"]])
    print(table)

# Fitur Create
def create_item():
    print("\nTambah Barang Baru")
    print("(Ketik '0' pada ID Barang untuk membatalkan)")
    
    ID = input("Masukkan ID Barang Baru: ")
    
    # Fitur Cancel: Jika input '0', langsung keluar dari fungsi
    if ID == '0':
        print("Input dibatalkan.")
        return 

    # Cek apakah ID sudah ada (Unique Key Validation)
    for item in Storage:
        if item['ID'] == ID:
            print("Gagal: ID barang sudah ada di sistem!")
            return
            
    Nama = input("Nama Barang: ")
    if Nama == '0': return # Opsi cancel di tiap field
    
    try:    
        Harga = int(input("Harga Barang: "))
        if Harga == '0': return
    except ValueError:
        print("Gagal: Harga harus berupa angka!")
        return
    
    try:
        Stok = int(input("Jumlah Stok: "))
        if Stok == '0': return
    except ValueError:
        print("Gagal: Stok harus berupa angka!")
        return

    Satuan = input("Satuan (Sack/Batang/Pail/Kg/Galon/Unit): ")
    if Satuan == '0': return
    
    Kategori = input("Kategori: ")
    if Kategori == '0': return
    
    # Konfirmasi Akhir
    print(f"\nData yang akan disimpan: {Nama} (ID: {ID})")
    confirm = input("Simpan data? (y/n): ").lower()
    if confirm == 'y':
        Storage.append({
            'ID': ID,
            'Nama': Nama,
            'Harga': Harga,
            'Stok': Stok,
            'Satuan': Satuan,
            'Kategori': Kategori
        })
        print("Data berhasil disimpan.")
    else:
        print("Input dibatalkan.")

# Fitur Read
def read_items():
    while True:
        print("\nMenu Laporan Stok")
        print("1. Tampilkan Semua Barang")
        print("2. Cari Barang Spesifik")
        print("3. Kembali ke Menu Utama")
        pilih = input("Pilih menu: ")
        
        if pilih == '1':
            display_storage(Storage)
        elif pilih == '2':
            ID = input("Masukkan ID Barang: ")
            hasil = [i for i in Storage if i['ID'] == ID]
            display_storage(hasil)
        elif pilih == '3':
            break

# Fitur Update
def update_item():
    display_storage(Storage)
    ID = input("\nMasukkan ID Barang yang akan diubah: ")
    for item in Storage:
        if item['ID'] == ID:
            print(f"Ubah data untuk Barang ID: {ID} (Ketik '0' untuk membatalkan pada setiap field)")
            column = input("Kolom yang akan diubah (Nama/Harga/Stok/Satuan/Kategori): ").capitalize()
            if column in item and column != 'ID':
                newvalue = input(f"Masukkan nilai baru untuk {column}: ")
                if column == 'Stok': newvalue = int(newvalue)
                if column == 'Harga': newvalue = int(newvalue)

                confirm = input("Simpan perubahan? (y/n): ").lower()
                if confirm == 'y':
                    item[column] = newvalue
                    print("Data berhasil diubah.")
    print("ID Barang tidak ditemukan.")

# Fitur Delete
def delete_item():
    display_storage(Storage)
    ID = input("\nMasukkan ID Barang yang akan dihapus: ")
    for i in range(len(Storage)):
        if Storage[i]['ID'] == ID:
            confirm = input(f"Apakah Anda yakin ingin menghapus Barang ID: {ID}? (y/n): ").lower()
            if confirm == 'y':
                del Storage[i]
                print("Data berhasil dihapus.")
            else:
                print("Penghapusan dibatalkan.")
            return
    print("ID Barang tidak ditemukan.")

# Main Menu
def main_menu():
    while True:
        print("\n=== SISTEM MANAJEMEN GUDANG ===")
        print("1. Lihat Stok Barang")
        print("2. Tambah Barang Baru")
        print("3. Ubah Data Barang")
        print("4. Hapus Barang")
        print("5. Keluar")
        option = input("Pilih menu: ")
        
        if option == '1':
            read_items()
        elif option == '2':
            create_item()
        elif option == '3':
            update_item()
        elif option == '4':
            delete_item()
        elif option == '5':
            print("Keluar dari sistem.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")

if __name__ == "__main__":
    main_menu()
