import threading
import time

# Saldo awal rekening bersama
saldo = 100

# Membuat lock agar hanya satu thread yang bisa mengakses saldo dalam satu waktu
saldo_lock = threading.Lock()

def tarik_uang(nama, jumlah):
    global saldo

    # Mengunci akses ke saldo agar tidak terjadi konflik dengan thread lain
    with saldo_lock:
        print(f"{nama} mencoba menarik {jumlah}...")

        # Mengecek apakah saldo mencukupi
        if saldo >= jumlah:
            print(f"{nama}: saldo cukup, proses penarikan...")
            time.sleep(1)  # Simulasi jeda proses
            saldo -= jumlah
            print(f"{nama} berhasil menarik. Sisa saldo: {saldo}")
        else:
            print(f"{nama} gagal, saldo tidak cukup. Sisa saldo: {saldo}")

# Membuat dua thread, yaitu Andi dan Budi
thread_andi = threading.Thread(target=tarik_uang, args=("Andi", 120))
thread_budi = threading.Thread(target=tarik_uang, args=("Budi", 80))

# Menjalankan kedua thread secara bersamaan
thread_andi.start()
thread_budi.start()

# Menunggu kedua thread selesai
thread_andi.join()
thread_budi.join()

# Menampilkan saldo akhir
print(f"\nSaldo akhir setelah transaksi: {saldo}")


