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

## Arif

def anggota4_laporan_harian(pilihan, nama="",
                            jumlah=0, subtotal=0,
                            diskon=0, voucher=0,
                            layanan=0, total=0):

    if pilihan == "TRANSAKSI":

        print("\n================================")
        print("       WARKOP WALIKOTA")
        print("          STRUK KASIR")
        print("================================")

        print("Nama pelanggan :", nama)
        print("Menu           : Jalangkote (isi 3)")
        print("Jumlah porsi   :", jumlah)
        print("Harga satuan   : Rp 10000")
        print("Subtotal       : Rp", subtotal)
        print("Diskon         : Rp", diskon)
        print("Voucher        : Rp", voucher)
        print("Biaya layanan  : Rp", layanan)

        print("--------------------------------")
        print("TOTAL BAYAR    : Rp", total)
        print("================================")

        file = open("laporan_warkop_walikota.txt", "a")

        file.write(
            nama + "|" +
            str(subtotal) + "|" +
            str(diskon) + "|" +
            str(voucher) + "|" +
            str(layanan) + "|" +
            str(total) + "\n"
        )

        file.close()

        print("Transaksi berhasil disimpan!")

    elif pilihan == "TUTUP":

        file = open("laporan_warkop_walikota.txt", "r")

        data = file.readlines()

        file.close()

        pendapatan = 0

        for transaksi in data:

            bagian = transaksi.strip().split("|")

            pendapatan = pendapatan + int(bagian[5])

        print("\n================================")
        print("        LAPORAN HARIAN")
        print("================================")
        print("Jumlah transaksi :", len(data))
        print("Total pendapatan : Rp", pendapatan)
        print("================================")


file = open("laporan_warkop_walikota.txt", "a")
file.close()


while True:

    print("\n================================")
    print("       WARKOP WALIKOTA")
    print("================================")
    print("1. TRANSAKSI JALANGKOTE")
    print("2. TUTUP KASIR")
    print("================================")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":

        nama = input("\nNama pelanggan: ")

        hasil = anggota1_proses_jalangkote(
            nama_menu,
            harga_menu,
            stok_menu
        )

        subtotal = hasil[0]
        total_porsi = hasil[1]

        if total_porsi == 0:
            print("Tidak ada pesanan!")
            continue

        kode = input("\nMasukkan kode voucher: ")

        voucher = 0

        if anggota3_cek_voucher(kode):
            voucher = 5000
            print("Voucher valid!")
        else:
            print("Voucher tidak valid!")

        hasil_biaya = anggota2_hitung_diskon_biaya(
            subtotal,
            total_porsi
        )

        diskon = hasil_biaya[0]
        layanan = hasil_biaya[1]

        total = subtotal - diskon - voucher + layanan

        anggota4_laporan_harian(
            "TRANSAKSI",
            nama,
            total_porsi,
            subtotal,
            diskon,
            voucher,
            layanan,
            total
        )

    elif pilihan == "2":

        anggota4_laporan_harian("TUTUP")

        print("Kasir telah ditutup!")
        break

    else:
        print("Pilihan tidak tersedia!")


