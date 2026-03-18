# SOAL 1

# Meminta nama pengguna
nama = input("Silakan masukkan nama Anda: ").strip()

# Menulis nama ke file guest.txt
with open('guest.txt', 'w') as file:
    file.write(f"Nama tamu: {nama}")

print(f"Nama '{nama}' telah disimpan ke guest.txt")