# Tugas Melengkapi Script Python
# Instruksi:
# Lengkapilah bagian kode yang masih kosong, yaitu bagian yang ditandai dengan __________.


# Soal 1
# Program untuk menghitung keliling persegi
sisi = float(input("Masukkan panjang sisi persegi: "))

# Hitung keliling persegi
keliling = 4 * sisi  # Lengkapi kode ini

# Cetak hasil keliling
print("Keliling persegi adalah:", keliling)


# Soal 2
# Program untuk menghitung luas persegi panjang
panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))

# Hitung luas persegi panjang
luas = panjang * lebar  # Lengkapi kode ini

# Cetak hasil luas
print("Luas persegi panjang adalah:", luas)


# Soal 3
# Program untuk menghitung keliling segitiga
a = float(input("Masukkan sisi pertama: "))
b = float(input("Masukkan sisi kedua: "))
c = float(input("Masukkan sisi ketiga: "))

# Hitung keliling segitiga
keliling = a + b + c  # Lengkapi kode ini

# Cetak hasil keliling
print("Keliling segitiga adalah:", keliling)


# Soal 4
# Program untuk mengubah suhu Celsius ke Fahrenheit
celsius = float(input("Masukkan suhu dalam Celsius: "))

# Hitung suhu Fahrenheit
fahrenheit = (celsius * 9/5) + 32  # Lengkapi kode ini

# Cetak hasil konversi suhu
print("Suhu dalam Fahrenheit adalah:", fahrenheit)


# Soal 5
# Program untuk mengecek apakah nilai siswa lulus atau tidak
nilai = int(input("Masukkan nilai siswa: "))

# Cek apakah siswa lulus
if nilai >= 60:  # Lengkapi kode ini
    print("Siswa dinyatakan lulus")
else:
    print("Siswa dinyatakan tidak lulus")


# Soal 6
# Program untuk mengecek apakah umur sudah termasuk dewasa
umur = int(input("Masukkan umur: "))

# Cek kategori umur
if umur >= 18:  # Lengkapi kode ini
    print("Sudah termasuk dewasa")
else:
    print("Belum termasuk dewasa")


# Soal 7
# Program untuk menentukan apakah angka lebih besar dari 100
angka = int(input("Masukkan angka: "))

# Cek apakah angka lebih besar dari 100
if angka > 100:  # Lengkapi kode ini
    print("Angka lebih besar dari 100")
else:
    print("Angka tidak lebih besar dari 100")


# Soal 8
# Program untuk menentukan angka positif, negatif, atau nol
angka = int(input("Masukkan angka: "))

# Cek jenis angka
if angka > 0:  # Lengkapi kode ini
    print("Angka positif")
elif angka < 0:  # Lengkapi kode ini
    print("Angka negatif")
else:
    print("Angka nol")


# Soal 9
# Program untuk menghitung total belanja setelah diskon
harga = float(input("Masukkan harga barang: "))
diskon = float(input("Masukkan diskon dalam persen: "))

# Hitung harga setelah diskon
harga_akhir = harga - (harga * diskon / 100)  # Lengkapi kode ini

# Cetak harga akhir
print("Harga setelah diskon adalah:", harga_akhir)


# Soal 10
# Program untuk membuat daftar nama siswa
nama_siswa = ["Ani", "Budi", "Citra", "Doni"]  # Lengkapi kode ini

# Cetak daftar nama siswa
print("Daftar nama siswa:", nama_siswa)


# Soal 11
# Program untuk menampilkan elemen pertama dari sebuah daftar
buah = ["apel", "jeruk", "mangga", "pisang"]

# Ambil elemen pertama
buah_pertama = buah[0]  # Lengkapi kode ini

# Cetak elemen pertama
print("Buah pertama adalah:", buah_pertama)


# Soal 12
# Program untuk menambahkan data ke dalam daftar
angka = [1, 2, 3, 4]

# Tambahkan angka 5 ke dalam daftar
angka.append(5)  # Lengkapi kode ini

# Cetak daftar angka
print(angka)


# Soal 13
# Program untuk menghitung jumlah seluruh angka dalam daftar
angka = [5, 10, 15, 20, 25]

# Hitung jumlah seluruh angka
jumlah = sum(angka)  # Lengkapi kode ini

# Cetak hasil jumlah
print("Jumlah seluruh angka adalah:", jumlah)


# Soal 14
# Program untuk menghitung banyak data dalam daftar
nilai = [80, 75, 90, 85, 70]

# Hitung banyak data
banyak_data = len(nilai)  # Lengkapi kode ini

# Cetak banyak data
print("Banyak data adalah:", banyak_data)


# Soal 15
# Program untuk mencari angka terkecil
angka = [12, 7, 25, 3, 18]

# Tentukan angka terkecil
terkecil = min(angka)  # Lengkapi kode ini

# Cetak angka terkecil
print("Angka terkecil adalah:", terkecil)


# Soal 16
# Program untuk menampilkan angka 1 sampai 5
# Gunakan perulangan for

for i in range(1, 6):  # Lengkapi kode ini
    print(i)


# Soal 17
# Program untuk menampilkan setiap nama dalam daftar
nama = ["Ani", "Budi", "Citra", "Doni"]

# Tampilkan setiap nama
for siswa in nama:  # Lengkapi kode ini
    print(siswa)


# Soal 18
# Program untuk menghitung jumlah angka dari 1 sampai 10
jumlah = 0

# Gunakan perulangan untuk menjumlahkan angka
for i in range(1, 11):
    jumlah += i  # Lengkapi kode ini

# Cetak hasil jumlah
print("Jumlah angka dari 1 sampai 10 adalah:", jumlah)


# Soal 19
# Program untuk membuat fungsi penjumlahan dua angka
def tambah(a, b):
    hasil = a + b  # Lengkapi kode ini
    return hasil

# Panggil fungsi
print("Hasil penjumlahan adalah:", tambah(5, 3))


# Soal 20
# Program untuk membuat fungsi menghitung luas persegi
def luas_persegi(sisi):
    luas = sisi ** 2  # Lengkapi kode ini
    return luas

# Panggil fungsi
print("Luas persegi adalah:", luas_persegi(6))
