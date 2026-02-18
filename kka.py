# Program Kasir Sederhana

# 1. Input nama pembeli
nama = input("Masukkan nama pembeli: ")

# 2. Input total belanja
total_belanja = float(input("Masukkan total belanja: "))

# 3. Input status member
status = input("Apakah pembeli member? (ya/tidak): ")

# 4 & 5. Proses perhitungan
if status.lower() == "ya":
    diskon = 0.4 * total_belanja
    total_bayar = total_belanja - diskon
else:
    total_bayar = total_belanja

# 6. Output
print("\n--- Struk Pembayaran ---")
print("Nama Pembeli :", nama)
print("Total Belanja :", total_belanja)
print("Status Member :", status)
print("Total yang harus dibayar :", total_bayar)