# KELOMPOK 4 :
# MOH.RAYHAN PRATAMA TAHIR (266250108)
# MALIKUZZAMAN ( 266250107 )
# MUH.REZKY MAULANA.PUTRA (266250105)
# AHMAD NUR AFANDY (266250106)

## rayhan

def anggota1_proses_jalangkote(nama_menu, harga_menu, stok_menu):

    subtotal = 0
    total_porsi = 0

    while True:

        print("\n===== MENU WARKOP WALIKOTA =====")
        print("4.", nama_menu[0])
        print("Harga: Rp", harga_menu[0])
        print("Stok:", stok_menu[0])
        print("0. Selesai memesan")

        pilihan = input("Pilih menu: ")

        if pilihan == "0":
            break

        if pilihan != "4":
            print("Menu tidak tersedia!")
            continue

        jumlah = input("Masukkan jumlah porsi: ")

        if not jumlah.isdigit():
            print("Masukkan angka yang benar!")
            continue

        jumlah = int(jumlah)

        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
            continue

        if jumlah > stok_menu[0]:
            print("Stok tidak mencukupi!")
            print("Stok tersedia:", stok_menu[0])
            continue

        konfirmasi = input("Konfirmasi pesanan? (y/n): ")

        if konfirmasi.lower() == "y":

            stok_menu[0] = stok_menu[0] - jumlah

            subtotal = subtotal + (jumlah * harga_menu[0])

            total_porsi = total_porsi + jumlah

            print("Pesanan berhasil ditambahkan!")

        else:
            print("Pesanan dibatalkan!")

    return [subtotal, total_porsi]

##malik

def anggota2_hitung_diskon_biaya(subtotal, total_porsi):

    diskon = 0
    biaya_layanan = 3000

    if subtotal > 60000:
        diskon = 10000

    if total_porsi >= 5:
        biaya_layanan = 0

    return [diskon, biaya_layanan]

##putra

def anggota3_cek_voucher(kode):

    vokal = "AIUEO"

    if len(kode) == 9 and kode[0].upper() in vokal and kode[-1].upper() in vokal:
        return True
    else:
        return False


