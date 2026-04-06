#UI buriq
print("="*46)
print("Selamat datang di [VENDING MACHINE KEREN™] ദ്ദി")
print("="*46)
print("█▄ ▄█  █▀▀  █▄ █  █ █  ".center(45))
print("█ ▀ █  ██▄  █ ▀█  █▄█    ".center(45)) #italic dikit gangaruh :)
print("-"*46)
print("No| Kode Produk|  Nama Minuman   |   Harga    |")
print("-"*46)

#buatnanti
class Minuman():
    def _init_(self, id, kode, nama, harga, gambar):
        self.id = id
        self.kode = kode
        self.nama = nama
        self.harga = harga
        self.gambar = gambar 

daftar_minuman = [
    Minuman(1, "A1", "Fanta", 7000, "🍹"),
    Minuman(2, "A2", "Teh Pucuk", 5000, "🍵"),
    Minuman(3, "A3", "Air Aqua", 3000, "🫗"), #eits jangan buang buang air ya deks
    Minuman(4, "A4", "Nescafe", 10000,"☕️"),
    Minuman(5, "A5", "Indomilk", 7500,"🥛"),
]

for x in daftar_minuman:
    print(f"{x.id} | {x.kode.rjust(9)} | {x.nama.rjust(16)} | {str(x.harga).rjust(11)}|")


#VARIABEL yg DIHITUNG
saldo = 0
topup = 0
total_belanja = 0
setrukawawa = []



#TOPUP
print("-"*46)
print(f"\nSaldo kamu {saldo}!")
print("-"*46)

ayotopup = input("Mau topup gaks (y/n): ")
while ayotopup == "y":
    topup = float(input("Nilai topup: Rp. "))
    saldo += topup
    print(f"Berhasil! kamu topup senilai Rp. {topup}, saldomu sekarang Rp. {saldo}")
    ayotopup = input("Mau topup lagi (y/n): ")

saldoawal = saldo

#MULAI BELI
run = True

print("-"*46)
print("OK, skrg kamu beli yaw!!")
print("**")

while run == True:
    print("-"*46)
    ygdibeli = input("Masukkan kode minuman: ").upper()

    barang = [itm for itm in daftar_minuman if itm.kode == ygdibeli]

    if len(barang) <= 0:
        print("-"*46)
        print("baca yg bener!!!!!!!!")
        print("-"*46)
        continue
        
    
    else:
        print("-"*46)
        barang = barang[0]
        print(f"Berhasil pilih {barang.nama} seharga Rp. {barang.harga}")

        konfirmasi = input("Jadi beli? (y/n): ")
        print("-"*46)

        if konfirmasi == "y":
            if saldo >= barang.harga:
                print("-"*46)
                print(f"Sedang menggellundungkan botol {barang.nama}...")
                input("[Enter to claim!!]")
                print(f"Berhasil mendapatkan {barang.nama}!")
                print()
                print(". \ '' / .".center(26))
                print(f"˗ˏˋ{barang.gambar.center(20)}ˎˊ˗ ")
                print(" ' / .. \ ' ".center(26))
                print()
                print("█▀▀  █ █  █▄▀  █▀▀  █▀▀  █▀▀")
                print("▄██  █▄█  █ █  ▄██  ██▄  ▄██ ")
                print("-"*46)
                saldo -= barang.harga
                total_belanja += barang.harga
                setrukawawa.append(barang)
                print(f"Saldomu sekarang Rp. {saldo}!")
            else:
                print("alah boke lu")
                run = False
        else:
            print("Ok bye gajadi beli :(")

    lanjut = input("Mau beli lagi ga? (y/n): ")
    if lanjut != "y":
        run = False

print("-"*46)
print(f"Total belanja           : Rp. {total_belanja}") 
print(f"Sisa saldo              : Rp. {saldo}")
print(f"Saldo kamu sebelumnya   : Rp {saldoawal}")
if len(setrukawawa) > 0:
    print("Barang yang dibeli      :")
    for item in setrukawawa:
        print(f"- {item.nama} Rp. {item.harga}")
        print(f"(っ-,-)つ{item.gambar.center(10)}")
    print()
    input("[Enter untuk minum]")
    print()
    print("glukglukgluk")
    print("~~匸Pヽ(･ω･｀) ")
    input("[Enter untuk SELESAI minum]")
    print()
    print("segar")
    print("ദ്ദി(｡•̀ ,<)~✩‧₊")
    print()
    print("**")
    print("ok makasih")
else:
    print("Lu ga beli apa apa awok")
    print(".·°՞(っ-ᯅ-ς)՞°·.".center(10))







