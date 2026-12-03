print("hello world")

# Operator is not
x = [1,5,9]
y = [1,5]
print(y is x)

# Operator Aritmatika
a = 7
b = 3
print(a+b)
print(a*b)
print(a%b)
print(a//b)

# Percabangan if
x = 15

if(x < 15):
    print("Mantap cuyy")

if(x < 15):
   print("Yahhh")

# # percabangan if else
Nama = "Rudi"
Pass = 514466

if(Nama == "Fathi", Pass == 514466):
    print("Akses diterima")
else:
    print("Akses ditolak")

# #Percabangan elif
hari_ini = "Kamis"

if(hari_ini == "Senin"):
    print("Masuk Kuliah")
elif(hari_ini == "Selasa"):
    print("Masuk Kuliah")
elif(hari_ini == "Rabu"):
    print("Masuk Kuliah")
elif(hari_ini == "Kamis"):
    print("Masuk Kuliah")
elif(hari_ini == "Jumat"):
    print("Masuk Kuliah")
else:
    print("Libur cuyy")

#Percabangan Match Case
def proses_command(command): # def itu untuk Mendefinisikan Fungsi yang kita buat
    match command.split(): #fungsi .split untuk memotong teks input berdasarkan spasi menjadi sebuah list kata.
        case ["quit"]:
            print("Keluar dari program")
        case ["hello", nama]:
            print(f"Halo, {nama}!")
        case ["tambah", x, y]:
            print(f"Hasil: {int(x) + int(y)}")
        case _:
            print("Command tidak dikenal")

proses_command("hello Budi")
proses_command("tambah 5 3")

suara = 7

if suara < 2:
    print("anjay")
elif suara > 6:
    print("mhm")
elif suara > 5:
    print("mantap")
elif suara > 4:
    print("rusak")
else:
    print("hihi")

my_string = "abcdef"
print(my_string[2:4:1])




