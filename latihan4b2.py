# SOAL 2

print("=== KALKULATOR PENJUMLAHAN (UNLIMITED TRIES) ===")
print("Ketik 'keluar' kapan saja untuk exit\n")

while True:
    try:
        # Input angka dengan validasi 'keluar'
        input1 = input("Angka pertama: ").strip()
        if input1.lower() == 'keluar':
            print("Selamat tinggal!")
            break
            
        input2 = input("Angka kedua: ").strip()
        if input2.lower() == 'keluar':
            print("Selamat tinggal!")
            break
        
        # Konversi ke float
        angka1 = float(input1)
        angka2 = float(input2)
        
        # Hitung dan tampilkan
        hasil = angka1 + angka2
        print(f"{angka1} + {angka2} = {hasil}")
        print("-------------------------------------------------------------------------------")
        
    except ValueError:
        print(" Oops! Itu bukan angka yang valid ")
        print(" Coba lagi dengan angka seperti: 123, -45.67, 0")
        print(" Atau ketik 'keluar' untuk berhenti\n")
    
    except KeyboardInterrupt:
        print("\n\n Program dihentikan. Terima kasih!")
        break

print("Program selesai ")