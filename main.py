import os

daftar_sewa = []

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def login():
    print("=== LOGIN ADMIN RENTAL ===")
    username = input("username: ")
    password = input("password: ")
    if username == "ridzy" and password == "123":
        return True
    else:
        print("login gagal! coba lagi.")
        return False

def tambah_sewa():
    clear_screen()
    print("--- TAMBAH DATA PENYEWA ---")
    nama = input("nama penyewa: ")
    konsol = input("tipe konsol (ps5/switch): ")
    durasi = input("durasi (jam): ")
    
    data = {
        "nama": nama,
        "konsol": konsol,
        "durasi": durasi
    }
    daftar_sewa.append(data)
    print("\ndata berhasil ditambahkan!")

def lihat_sewa():
    clear_screen()
    print("--- DAFTAR PENYEWA AKTIF ---")
    if not daftar_sewa:
        print("tidak ada data.")
    else:
        for i, data in enumerate(daftar_sewa):
            print(f"{i+1}. {data['nama']} | {data['konsol']} | {data['durasi']} jam")
    input("\ntekan enter untuk kembali...")

def update_sewa():
    lihat_sewa()
    if daftar_sewa:
        index = int(input("pilih nomor data yang mau diupdate: ")) - 1
        if 0 <= index < len(daftar_sewa):
            daftar_sewa[index]['durasi'] = input("masukkan durasi baru (jam): ")
            print("durasi berhasil diperbarui!")
        else:
            print("nomor tidak valid.")

def hapus_sewa():
    lihat_sewa()
    if daftar_sewa:
        index = int(input("pilih nomor data yang mau dihapus: ")) - 1
        if 0 <= index < len(daftar_sewa):
            daftar_sewa.pop(index)
            print("data berhasil dihapus!")

def main_menu():
    while True:
        clear_screen()
        print("=== RENTAL STATION MENU ===")
        print("1. tambah penyewa")
        print("2. lihat daftar")
        print("3. update durasi")
        print("4. hapus data")
        print("5. keluar")
        pilih = input("pilih menu (1-5): ")
        
        if pilih == "1": tambah_sewa()
        elif pilih == "2": lihat_sewa()
        elif pilih == "3": update_sewa()
        elif pilih == "4": hapus_sewa()
        elif pilih == "5": break

# program utama
if login():
    main_menu()