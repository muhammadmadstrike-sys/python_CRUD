# 📑 BAGIAN 1: KOTAK PENYIMPANAN DATA (Paling Atas)

data_siswa = []
id_terakhir = 1

# 🛠️ BAGIAN 2: TEMPAT MEMBUAT FUNGSI-FUNGSI (Di Tengah)

# 1. Fungsi Tambah Data
def tambah_data():
    global id_terakhir 
    print("\n--- MENU TAMBAH DATA ---")
    
    nama = input("Masukkan nama siswa : ")
    kelas = input("Masukkan kelas siswa: ")
    
    siswa_baru = {
        "id": id_terakhir,
        "nama": nama,
        "kelas": kelas
    }
    
    data_siswa.append(siswa_baru)
    print(f"✅ Berhasil menambah data {nama} dengan ID {id_terakhir}!")
    id_terakhir += 1

# 2. Fungsi Tampilkan Data
def tampilkan_data():
    print("\n--- DATA SISWA SAAT INI ---")
    
    # Cek jika kotak data masih kosong
    if len(data_siswa) == 0:
        print("ℹ️ Belum ada data siswa. Silakan tambah data terlebih dahulu.")
    else:
        # Menampilkan data satu per satu
        for siswa in data_siswa:
            print(f"ID: {siswa['id']} | Nama: {siswa['nama']} | Kelas: {siswa['kelas']}")

# 3. Fungsi Ubah Data
def ubah_data():
    print("\n--- MENU UBAH DATA ---")
    
    # Minta user masukkan ID yang mau diubah (diubah jadi angka/int)
    cari_id = int(input("Masukkan ID siswa yang ingin diubah: "))
    ketemu = False
    
    # Mencari data di dalam list
    for siswa in data_siswa:
        if siswa["id"] == cari_id:
            ketemu = True
            print(f"Data ditemukan: Nama: {siswa['nama']} | Kelas: {siswa['kelas']}")
            
            # Meminta input data baru
            nama_baru = input("Masukkan Nama Baru : ")
            kelas_baru = input("Masukkan Kelas Baru: ")
            
            # Mengganti data lama dengan data baru
            siswa["nama"] = nama_baru
            siswa["kelas"] = kelas_baru
            print("✅ Data berhasil diperbarui!")
            break # Berhenti mencari karena sudah ketemu
            
    if ketemu == False:
        print("❌ Data dengan ID tersebut tidak ditemukan.")            

# 4. Fungsi Hapus Data
def hapus_data():
    print("\n--- MENU HAPUS DATA ---")
    
    try:
        cari_id = int(input("Masukkan ID siswa yang ingin dihapus: "))
        ketemu = False
        
        for siswa in data_siswa:
            if siswa["id"] == cari_id:
                # Perintah untuk menghapus dictionary siswa ini dari list data_siswa
                data_siswa.remove(siswa)
                ketemu = True
                print("✅ Data berhasil dihapus!")
                break
                
        if ketemu == False:
            print("❌ Data dengan ID tersebut tidak ditemukan.")
    except ValueError:
        print("❌ Input tidak valid! ID harus berupa angka.")


#  BAGIAN 3: PERULANGAN MENU UTAMA (Paling Bawah)
while True:
    print("\n===  DATA SISWA ===")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Ubah Data")     # <-- Ditambahkan agar muncul di layar
    print("4. Hapus Data")    # <-- Ditambahkan agar muncul di layar
    print("0. Keluar")
    
    pilihan = input("Pilih menu (Masukkan angka): ")
    if pilihan == "1":
        tambah_data()      
    elif pilihan == "2":
        tampilkan_data()   
    elif pilihan == "3":
        ubah_data()       
    elif pilihan == "4":
        hapus_data()       
    elif pilihan == "0":
        print("Terima kasih telah menggunakan program ini!")
        break 
    else:
        print("Pilihan tidak ada. Silakan masukkan angka yang benar!")
