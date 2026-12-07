# Program CLI untuk menyimpan dan membaca data nilai mahasiswa

NAMA_FILE = "data_nilai.txt"


def tambah_data():
    """Fitur 1: menambahkan data mahasiswa ke file (mode append)."""
    print("\n--- Tambah Data ---")
    nim = input("Masukkan NIM   : ").strip()
    nama = input("Masukkan Nama  : ").strip()

    # Koma dipakai sebagai pemisah, jadi tidak boleh ada di NIM atau Nama
    if not nim or not nama or "," in nim or "," in nama:
        print("NIM dan Nama tidak boleh kosong atau mengandung koma!")
        return

    # Ulangi sampai nilai yang dimasukkan benar
    while True:
        try:
            nilai = float(input("Masukkan Nilai : "))
            if 0 <= nilai <= 100:
                break
            print("Nilai harus di antara 0 sampai 100!")
        except ValueError:
            print("Nilai harus berupa angka! (desimal pakai titik)")

    with open(NAMA_FILE, "a", encoding="utf-8") as file:
        file.write(f"{nim},{nama},{nilai}\n")

    print("Data berhasil disimpan!")


def lihat_data():
    """Fitur 2: membaca file, menampilkan tabel, dan menghitung rata-rata."""
    print("\n--- Data Nilai Mahasiswa ---")
    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as file:
            data = []
            for baris in file:
                baris = baris.strip()
                if baris:  # lewati baris kosong
                    nim, nama, nilai = baris.split(",")
                    data.append((nim, nama, float(nilai)))
    except FileNotFoundError:
        print("File belum ada. Silakan tambah data terlebih dahulu.")
        return

    if not data:
        print("Data masih kosong.")
        return

    garis = "=" * 56
    print(garis)
    print(f"{'No':<4}| {'NIM':<12}| {'Nama':<25}| {'Nilai':>6}")
    print(garis)

    total = 0
    for nomor, (nim, nama, nilai) in enumerate(data, start=1):
        print(f"{nomor:<4}| {nim:<12}| {nama:<25}| {nilai:>6.2f}")
        total += nilai

    print(garis)
    print(f"Jumlah mahasiswa : {len(data)}")
    print(f"Rata-rata nilai  : {total / len(data):.2f}")


def main():
    """Menu utama program."""
    while True:
        print("\n===== DATA NILAI MAHASISWA AI104 =====")
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Keluar")
        pilihan = input("Pilih menu (1-3): ").strip()

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_data()
        elif pilihan == "3":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak valid! Masukkan 1, 2, atau 3.")


if __name__ == "__main__":
    main()