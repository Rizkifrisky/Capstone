# =====================================================
# CAPSTONE PROJECT MODULE 1
# SOCIAL MEDIA CONTENT MANAGEMENT SYSTEM
# Muhammad Rizki Rayagung
# =====================================================

daftarKonten = [
    {"ID": "C001", "Judul": "Brand Awareness", "Platform": "Instagram",
     "Format": "Feed", "Tanggal": "18-12-2026", "Status": "Published"},
    {"ID": "C002", "Judul": "Product Launch", "Platform": "TikTok",
     "Format": "Video", "Tanggal": "20-12-2026", "Status": "Draft"},
    {"ID": "C003", "Judul": "Company Profile", "Platform": "YouTube",
     "Format": "Video", "Tanggal": "22-12-2026", "Status": "Scheduled"},
    {"ID": "C004", "Judul": "Tips Komunikasi", "Platform": "Instagram",
     "Format": "Story", "Tanggal": "23-12-2026", "Status": "Draft"}
]

daftarPlatform = ["Instagram", "TikTok", "YouTube", "Facebook", "X"]
daftarFormat = ["Feed", "Carousel", "Story", "Video", "Text"]
daftarStatus = ["Draft", "Scheduled", "Published"]
daftarKolom = ["Judul", "Platform", "Format", "Tanggal", "Status"]


# =====================================================
# FUNCTION PENDUKUNG
# =====================================================

def tampilkanKonten(data):
    if len(data) == 0:
        print("Data konten tidak tersedia.")
    else:
        print("\n" + "=" * 100)
        print(f"{'ID':<6} | {'Judul Konten':<35} | {'Platform':<10} | {'Format':<9} | {'Tanggal':<12} | {'Status':<10}")
        print("-" * 100)

        for konten in data:
            print(f"{konten['ID']:<6} | {konten['Judul']:<35} | {konten['Platform']:<10} | {konten['Format']:<9} | {konten['Tanggal']:<12} | {konten['Status']:<10}")

        print("=" * 100)


def cariKonten(idKonten):
    # Mengembalikan index data, atau -1 jika tidak ditemukan.
    for i in range(len(daftarKonten)):
        if daftarKonten[i]["ID"] == idKonten:
            return i
    return -1


def konfirmasi(pesan):
    while True:
        pilihan = input(pesan + " (Y/N): ")

        if pilihan == "Y" or pilihan == "y":
            return True
        elif pilihan == "N" or pilihan == "n":
            return False
        else:
            print("Pilihan tidak valid. Masukkan Y atau N.")


def pilihOpsi(pesan, daftarOpsi):
    while True:
        print("\n" + pesan)
        for i in range(len(daftarOpsi)):
            print(f"{i + 1}. {daftarOpsi[i]}")

        pilihan = input("Masukkan pilihan: ")

        for i in range(len(daftarOpsi)):
            if pilihan == str(i + 1):
                return daftarOpsi[i]

        print("Pilihan tidak valid.")


def idValid(idKonten):
    # Format ID: huruf C diikuti tiga angka, misalnya C005.
    if len(idKonten) != 4:
        return False

    if idKonten[0] != "C":
        return False

    for karakter in idKonten[1:]:
        if karakter not in "0123456789":
            return False

    return True


def tanggalValid(tanggal):
    # Memeriksa format DD-MM-YYYY dan tanggal kalender.
    if len(tanggal) != 10:
        return False

    if tanggal[2] != "-" or tanggal[5] != "-":
        return False

    angka = tanggal[:2] + tanggal[3:5] + tanggal[6:]
    for karakter in angka:
        if karakter not in "0123456789":
            return False

    hari = int(tanggal[:2])
    bulan = int(tanggal[3:5])
    tahun = int(tanggal[6:])

    if tahun < 1 or bulan < 1 or bulan > 12:
        return False

    jumlahHari = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    # Februari memiliki 29 hari pada tahun kabisat.
    if tahun % 400 == 0 or (tahun % 4 == 0 and tahun % 100 != 0):
        jumlahHari[1] = 29

    return 1 <= hari <= jumlahHari[bulan - 1]


def inputNilai(kolom):
    if kolom == "Platform":
        return pilihOpsi("Pilih Platform", daftarPlatform)

    elif kolom == "Format":
        return pilihOpsi("Pilih Format Konten", daftarFormat)

    elif kolom == "Status":
        return pilihOpsi("Pilih Status Konten", daftarStatus)

    elif kolom == "Judul":
        while True:
            judul = input("Masukkan Judul Konten (maksimal 35 karakter): ")
            if 0 < len(judul) <= 35:
                return judul
            else:
                print("Judul tidak valid.")

    elif kolom == "Tanggal":
        while True:
            tanggal = input("Masukkan Tanggal Publikasi (DD-MM-YYYY): ")
            if tanggalValid(tanggal):
                return tanggal
            else:
                print("Format tanggal tidak valid.")


def ringkasanKonten():
    print("\nRingkasan Konten")
    print(f"Total Konten : {len(daftarKonten)}")

    for status in daftarStatus:
        jumlah = 0

        for konten in daftarKonten:
            if konten["Status"] == status:
                jumlah += 1

        print(f"{status:<12} : {jumlah}")

# =====================================================
# READ - MENAMPILKAN DATA
# =====================================================

def readMenu():
    while True:
        print("\n--- READ MENU ---")
        print("1. Tampilkan Semua Data Konten")
        print("2. Tampilkan Data Konten berdasarkan ID")
        print("3. Filter Data berdasarkan Status")
        print("4. Kembali ke Menu Utama")

        menu = input("Masukkan pilihan: ")

        if menu == "1":
            tampilkanKonten(daftarKonten)
            ringkasanKonten()

        elif menu == "2":
            if len(daftarKonten) == 0:
                print("Data konten tidak tersedia.")
            else:
                idKonten = input("Masukkan ID Konten: ")
                index = cariKonten(idKonten)

                if index == -1:
                    print("Data konten tidak ditemukan.")
                else:
                    tampilkanKonten([daftarKonten[index]])

        elif menu == "3":
            if len(daftarKonten) == 0:
                print("Data konten tidak tersedia.")
            else:
                status = pilihOpsi("Pilih Status yang Dicari", daftarStatus)
                hasil = []

                for konten in daftarKonten:
                    if konten["Status"] == status:
                        hasil.append(konten)

                tampilkanKonten(hasil)
                print(f"Jumlah konten berstatus {status}: {len(hasil)}")

        elif menu == "4":
            break

        else:
            print("Pilihan menu tidak valid.")


# =====================================================
# CREATE - MENAMBAHKAN DATA
# =====================================================

def createMenu():
    while True:
        print("\n--- CREATE MENU ---")
        print("1. Tambahkan Data Konten")
        print("2. Kembali ke Menu Utama")

        menu = input("Masukkan pilihan: ")

        if menu == "1":
            idKonten = input("Masukkan ID Konten baru (contoh C005): ")

            if not idValid(idKonten):
                print("ID tidak valid. Gunakan format C diikuti 3 angka.")
                continue

            if cariKonten(idKonten) != -1:
                print("ID Konten sudah terdaftar.")
                continue

            kontenBaru = {"ID": idKonten}

            for kolom in daftarKolom:
                kontenBaru[kolom] = inputNilai(kolom)

            print("\nData konten yang akan disimpan:")
            tampilkanKonten([kontenBaru])

            if konfirmasi("Apakah Anda ingin menyimpan data?"):
                daftarKonten.append(kontenBaru)
                print("Data konten berhasil disimpan.")
            else:
                print("Penyimpanan data dibatalkan.")

        elif menu == "2":
            break

        else:
            print("Pilihan menu tidak valid.")


# =====================================================
# UPDATE - MENGUBAH DATA
# =====================================================

def updateMenu():
    while True:
        print("\n--- UPDATE MENU ---")
        print("1. Ubah Data Konten")
        print("2. Kembali ke Menu Utama")

        menu = input("Masukkan pilihan: ")

        if menu == "1":
            if len(daftarKonten) == 0:
                print("Data konten tidak tersedia.")
                continue

            idKonten = input("Masukkan ID Konten yang ingin diubah: ")
            index = cariKonten(idKonten)

            if index == -1:
                print("Data konten tidak ditemukan.")
                continue

            tampilkanKonten([daftarKonten[index]])

            if konfirmasi("Apakah Anda ingin melanjutkan perubahan?"):
                kolom = pilihOpsi("Pilih kolom yang ingin diubah", daftarKolom)
                nilaiLama = daftarKonten[index][kolom]
                nilaiBaru = inputNilai(kolom)

                print(f"Kolom      : {kolom}")
                print(f"Nilai Lama : {nilaiLama}")
                print(f"Nilai Baru : {nilaiBaru}")

                if konfirmasi("Apakah Anda yakin ingin mengubah data?"):
                    daftarKonten[index][kolom] = nilaiBaru
                    print("Data konten berhasil diubah.")
                    tampilkanKonten([daftarKonten[index]])
                else:
                    print("Perubahan data dibatalkan.")
            else:
                print("Perubahan data dibatalkan.")

        elif menu == "2":
            break

        else:
            print("Pilihan menu tidak valid.")


# =====================================================
# DELETE - MENGHAPUS DATA
# =====================================================

def deleteMenu():
    while True:
        print("\n--- DELETE MENU ---")
        print("1. Hapus Data Konten")
        print("2. Kembali ke Menu Utama")

        menu = input("Masukkan pilihan: ")

        if menu == "1":
            if len(daftarKonten) == 0:
                print("Data konten tidak tersedia.")
                continue

            idKonten = input("Masukkan ID Konten yang ingin dihapus: ")
            index = cariKonten(idKonten)

            if index == -1:
                print("Data konten tidak ditemukan.")
                continue

            tampilkanKonten([daftarKonten[index]])

            if konfirmasi("Apakah Anda yakin ingin menghapus data?"):
                daftarKonten.pop(index)
                print("Data konten berhasil dihapus.")
            else:
                print("Penghapusan data dibatalkan.")

        elif menu == "2":
            break

        else:
            print("Pilihan menu tidak valid.")


# =====================================================
# MAIN MENU
# =====================================================

def menuUtama():
    while True:
        print("\n" + "=" * 43)
        print("   SOCIAL MEDIA CONTENT MANAGEMENT SYSTEM")
        print("=" * 43)
        print("1. Menampilkan Data Konten (Read)")
        print("2. Menambahkan Data Konten (Create)")
        print("3. Mengubah Data Konten (Update)")
        print("4. Menghapus Data Konten (Delete)")
        print("5. Exit Program")

        menu = input("Masukkan pilihan menu: ")

        if menu == "1":
            readMenu()
        elif menu == "2":
            createMenu()
        elif menu == "3":
            updateMenu()
        elif menu == "4":
            deleteMenu()
        elif menu == "5":
            print("Terima kasih telah menggunakan program ini.")
            break
        else:
            print("Pilihan menu tidak valid.")

# Menjalankan program
menuUtama()
