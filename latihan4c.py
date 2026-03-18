def kalkulator():
    print(" KALKULATOR SEDERHANA ")
    print("==============================================================")
    
    while True:
        print("\nPilih operasi:")
        print("1. Penjumlahan")
        print("2. Pengurangan") 
        print("3. Perkalian")
        print("4. Pembagian")
        print("5. Pangkat")
        print("0. Keluar")
        
        pilihan = input("\nMasukkan pilihan (0-5): ")
        
        if pilihan == '0':
            print(" Terima kasih!")
            break
        
        try:
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))
            
            if pilihan == '1':
                hasil = angka1 + angka2
                print(f"{angka1} + {angka2} = {hasil}")
                
            elif pilihan == '2':
                hasil = angka1 - angka2
                print(f"{angka1} - {angka2} = {hasil}")
                
            elif pilihan == '3':
                hasil = angka1 * angka2
                print(f"{angka1} × {angka2} = {hasil}")
                
            elif pilihan == '4':
                if angka2 == 0:
                    print("Error: Tidak bisa dibagi 0!")
                else:
                    hasil = angka1 / angka2
                    print(f"{angka1} ÷ {angka2} = {hasil}")
                    
            elif pilihan == '5':
                hasil = angka1 ** angka2
                print(f"{angka1}^{angka2} = {hasil}")
                
            else:
                print("Pilihan tidak valid!")
                
        except ValueError:
            print("Masukkan angka yang valid!")
        except KeyboardInterrupt:
            print("\n\n Keluar...")
            break

# Jalankan kalkulator
if __name__ == "__main__":
    kalkulator()