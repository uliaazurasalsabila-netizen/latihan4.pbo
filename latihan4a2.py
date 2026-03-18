#SOAL 2

print("=== GUEST BOOK ===")
print("Masukkan nama tamu (ketik 'selesai' untuk berhenti)\n")

# List untuk menyimpan semua nama
daftar_nama = []

# Perulangan while untuk input nama
while True:
    nama = input("Nama tamu: ").strip()
    
    # Kondisi keluar
    if nama.lower() == 'selesai' or nama.lower() == 'selesai':
        break
    
    # Validasi nama tidak kosong
    if nama:
        daftar_nama.append(nama)
        print(f" '{nama}' ditambahkan")
    else:
        print("Nama tidak boleh kosong!")

# Menulis semua nama ke file guest_book.txt
if daftar_nama:
    with open('guest_book.txt', 'w') as file:
        file.write("DAFTAR TAMU:\n")
        file.write("===========" + "\n\n")
        
        for i, nama in enumerate(daftar_nama, 1):
            file.write(f"{i}. {nama}\n")
    
    print(f"\n {len(daftar_nama)} nama tamu disimpan ke guest_book.txt")
else:
    print("\n Tidak ada nama yang disimpan.")

print("Isi guest_book.txt:")
try:
    with open('guest_book.txt', 'r') as file:
        print(file.read())

except FileNotFoundError:
    print("File belum dibuat.")
