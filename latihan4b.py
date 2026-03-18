# SOAL 1

print("=== PENJUMLAHAN DUA ANGKA ===")

try:
    # Input dua angka
    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))
    
    # Jumlahkan dan tampilkan hasil
    hasil = angka1 + angka2
    print(f"\n Hasil: {angka1} + {angka2} = {hasil}")
    
except ValueError:
    print("\n Maaf! Input yang Anda masukkan bukan angka yang valid.")
    print("   Mohon masukkan angka saja (contoh: 123, 45.6, -7)")