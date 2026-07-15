import os
import time
import getpass
import sys

lebar = 80
    
WARNA_MERAH = "\033[91m"
WARNA_KUNING = "\033[93m"
WARNA_HIJAU = "\033[92m"
WARNA_RESET = "\033[0m"

databaseAkun = {
    "admin" : "admin123"
}

daftarOlahraga = {
    1: {"nama": "Lari (Jogging)", "met": 10},
    2: {"nama": "Berenang", "met": 12},
    3: {"nama": "Bersepeda", "met": 8},
    4: {"nama": "Angkat Beban", "met": 5},
    5: {"nama": "Lompat Tali (Skipping)", "met": 11},
    6: {"nama": "Futsal / Sepak Bola", "met": 9},
    7: {"nama": "Bulu Tangkis", "met": 7},
    8: {"nama": "Tenis Meja", "met": 4},
    9: {"nama": "Senam Aerobik / Zumba", "met": 7},
    10: {"nama": "Jalan Cepat", "met": 6},
    11: {"nama": "Bermain Basket", "met": 8},
    12: {"nama": "Yoga / Pilates", "met": 3},
    13: {"nama": "Bela Diri", "met": 10}
}

profilUser = {
    "nama" : "",
    "umur" : "",
    "tinggi_badan" : "",
    "berat_badan" : "",
    "target_kalori" : 0,
    "kalori_terbakar" : 0,
}



def header() :
    print("""                                               
           ██████ ▄▄ ▄▄▄▄▄▄ ██████ ▄▄▄▄   ▄▄▄   ▄▄▄▄ ▄▄ ▄▄ ▄▄▄▄▄ ▄▄▄▄  
           ██▄▄   ██   ██     ██   ██▄█▄ ██▀██ ██▀▀▀ ██▄█▀ ██▄▄  ██▄█▄ 
           ██     ██   ██     ██   ██ ██ ██▀██ ▀████ ██ ██ ██▄▄▄ ██ ██""")

def subHeader() :
    print("=" * lebar)
    print(("Kalkulator kalori harian dan pencatat log olahraga berbasis data diri user").center(lebar))
    print(("Log Workouts Get Stronger Stay Motivated").center(lebar))
    # print(("by Nabil 'Ariq").center(lebar))
    print("=" * lebar)

def animasiTyping(teks, lebarTerminal=lebar, kecepatan=0.05):
    HIJAU = "\033[92m"
    RESET = "\033[0m"

    if len(teks) < lebarTerminal:
        spasi_kiri = (lebarTerminal - len(teks)) // 2
    else:
        spasi_kiri = 0
        
    sys.stdout.write(" " * spasi_kiri)
    sys.stdout.flush()

    sys.stdout.write(HIJAU)
    sys.stdout.flush()

    for karakter in teks:
        sys.stdout.write(karakter)
        sys.stdout.flush()
        time.sleep(kecepatan)

    print(RESET)

def hitungBmr(berat_badan, tinggi_badan, umur):
    return (10 * berat_badan) + (6.25 * tinggi_badan) - (5 * umur) - 78

def hitungKaloriOlahraga(met, durasi_menit, bmr):
    kalori_per_menit = (met * bmr) / (24 * 60)
    return round(kalori_per_menit * durasi_menit)

def hitungPersentase(kalori_terbakar, target_kalori):
    if target_kalori <= 0:
        return 0
    persentase = (kalori_terbakar / target_kalori) * 100
    return min(persentase, 100)

def progressBarCreator(persentase, panjang_bar):
    jumlah_terisi = int(panjang_bar * persentase / 100)
    jumlah_kosong = panjang_bar - jumlah_terisi
    if persentase < 40:
        warna = WARNA_MERAH
    elif persentase < 75:
        warna = WARNA_KUNING
    else:
        warna = WARNA_HIJAU
 
    return f"   <{warna}{'█' * jumlah_terisi}{WARNA_RESET}{'█' * jumlah_kosong}>"

def pesan_motivasi(persentase):
    if persentase >= 100:
        return "Target tercapai! Kerja bagus!"
    elif persentase >= 75:
        return "Sedikit lagi mencapai target!"
    elif persentase >= 50:
        return "Luar biasa, sudah lebih dari separuh!"
    elif persentase >= 25:
        return "Terus lanjutkan, kamu bisa!"
    else:
        return "Ayo semangat, baru mulai!"

def opsi(teks) :
    print("=" * lebar)
    print(teks.center(lebar))
    print("=" * lebar)

def tampilkanVarianOlahraga() :
    for nomor, olahraga in daftarOlahraga.items() :
        print(f"\t\t\t\t{nomor}. {olahraga['nama']}")

def welcomePage() :   
    os.system("cls")
    header()
    subHeader()

    print("\n")
    animasiTyping(f"Menghubungkan ke server FitTraker...")
    time.sleep(1)
    animasiTyping(f"Kalahkan malasmu, catat kemajuanmu, stay motivated!")
    time.sleep(1)
    animasiTyping(f"Sistem Siap. Silahkan masukkan akun Anda di bawah ini")
    time.sleep(1)
    print("\n")

    opsi("(N) Buat Akun Baru  (L) Login")

    inputUser = input("\n\t\t\t\tOpsi : ").upper()

    if inputUser == "N" :
        registerPage()
    elif inputUser == "L" :
        if loginPage() :
            pass
    

def registerPage() :
    os.system("cls")
    header()
    subHeader()

    print("")
    print(("Buat Akun Baru").center(lebar))
    print(("-" * 40).center(lebar))
    

    username = input("\n\t\t\t\tUsername : ")
    password = input("\t\t\t\tPassword : ")

    databaseAkun[username] = password
    print("")
    print((f"Username : {username}\tPassword : {password}").center(lebar))
    print(("Akun Berhasil Dibuat").center(lebar))
    time.sleep(3)
    welcomePage()

def loginPage() :
    os.system("cls")
    header()
    subHeader()
    maxAttempt = 3
    attempt = 0

    while attempt < maxAttempt :
        username = input("\n\t\t\t\tUsername : ")
        password = getpass.getpass("\t\t\t\tPassword : ")

        if username in databaseAkun and databaseAkun[username] == password :
            print("")
            print((f"Login Berhasil, Selamat datang {username}").center(lebar))
            time.sleep(1)
            inisialisasiProfile()   
            return True    
        else :
            attempt += 1
            attemptsRemaining = maxAttempt - attempt

            if attempt > 0 and attempt < maxAttempt:
                print("")
                print("-" * lebar)
                print(("Login Gagal Silahkan Coba Lagi").center(lebar))
                print((f"Percobaan Login sisa {attemptsRemaining} kali").center(lebar))
                print("-" * lebar)
                time.sleep(1)
    
    print("")
    print("-" * lebar)
    print("Percobaan Login Anda Habis. Program dihentikan...".center(lebar))
    print("-" * lebar)
    time.sleep(2)
    return False

def inisialisasiProfile() :
    os.system("cls")
    header()
    subHeader()

    print("")
    print(("Inisialisasi Profil").center(lebar))
    print(("-" * 40).center(lebar))

    profilUser["nama"] = input("\n\t\t\tNama \t\t\t: ")
    profilUser["umur"] = int(input("\t\t\tUmur \t\t\t: "))
    profilUser["tinggi_badan"] = int(input("\t\t\tTinggi Badan (cm) \t: "))
    profilUser["berat_badan"] = int(input("\t\t\tBerat Badan (kg) \t: "))
    profilUser["target_kalori"] = int(input("\t\t\tTarget Kalori (kcal) \t: "))

    print("")
    print(("Profil Berhasil Dibuat").center(lebar))
    time.sleep(2)
    menuUtama()

def lihatProfil() :
    os.system("cls")
    header()
    subHeader()

    print("")
    print(("Lihat Profil").center(lebar))
    print(("-" * 40).center(lebar))
    print("")

    print(f"\t\t\t   Nama\t\t  : {profilUser['nama']}")
    print(f"\t\t\t   Umur\t\t  : {profilUser['umur']}")
    print(f"\t\t\t   Tinggi Badan\t  : {profilUser['tinggi_badan']} cm")
    print(f"\t\t\t   Berat Badan\t  : {profilUser['berat_badan']} kg")
    print(f"\t\t\t   Target Kalori  : {profilUser['target_kalori']} kcal\n")   

    opsi("(M) Menu Utama  (E) Keluar")

    while True :
        inputUser = input("\n\t\t\t\tOpsi : ").upper()
        if inputUser == "M" :
            menuUtama()
        elif inputUser == "E" :
            interaksiKeluar()
        else :
            print("\t\t\t\tinput tidak valid")
            time.sleep(1)


def lihatStatusKalori() :
    os.system("cls")
    header()
    subHeader()

    print("")
    print(((f"STATUS KALORI - {profilUser['nama']}").upper()).center(lebar))
    print(("-" * 40).center(lebar))
    print("")

    panjangBar = lebar - 8
    targetKalori = profilUser["target_kalori"]
    kaloriTerbakar = profilUser["kalori_terbakar"]
    sisaKalori = max(targetKalori - kaloriTerbakar, 0)
    persentase = hitungPersentase(kaloriTerbakar, targetKalori)
    progressBar = progressBarCreator(persentase, panjangBar)

    print(f"\t\t\t  Target Kalori   : {targetKalori} kcal")
    print(f"\t\t\t  Kalori Terbakar : {kaloriTerbakar} kcal")
    print(f"\t\t\t  Sisa Kalori     : {sisaKalori} kcal\n")

    print("-" * lebar)
    print((progressBar).center(lebar))
    print("-" * lebar)
    print((f"{persentase:.1f}% tercapai").center(lebar))
    print((pesan_motivasi(persentase)).center(lebar))

    opsi("(M) Menu Utama  (E) Keluar")

    inputUser = input("\n\t\t\t\tOpsi : ").upper()
    if inputUser == "M" :
        menuUtama()
    elif inputUser == "E" :
        interaksiKeluar()


def catatLogOlahraga() :
    os.system("cls")
    header()
    subHeader()

    bmr = hitungBmr(profilUser["berat_badan"], profilUser["tinggi_badan"], profilUser["umur"])
    
    print("")
    print(("Catat Log Olahraga").center(lebar))
    print(("-" * 40).center(lebar))
    print("")

    tampilkanVarianOlahraga()
    print("\t\t\t\t0. Kembali ke Menu Utama")

    inputUser = int(input("\n\t\t\t\tPilih ID Olahraga : "))

    if inputUser not in daftarOlahraga :
        print("ID olahraga tidak valid")
        time.sleep(1)
        return
    elif inputUser == 0 :
        menuUtama()
        return

    try :
        durasiMenit = int(input("\t\t\tMasukkan Durasi Olahraga (menit) : "))
    except ValueError :
        print("Durasi harus berupa angka")
        time.sleep(1)
        return
    
    dataOlahrga = daftarOlahraga[inputUser]
    kalori = hitungKaloriOlahraga(dataOlahrga["met"], durasiMenit, bmr)

    profilUser["kalori_terbakar"] += kalori

    print("")
    print("-" * lebar)
    print("[!]LOG OLAHRAGA BERHASIL DITAMBAHKAN".center(lebar))
    print(f"\n\t\t\tJenis Olahraga : {dataOlahrga['nama']}")
    print(f"\t\t\tDurasi Olahraga : {durasiMenit} menit")
    print(f"\t\t\tKalori Dibakar : {kalori} kkal")

    opsi(("(A) Catat Lagi  (M) Menu Utama  (E) Keluar").center(lebar))

    while True :
        inputUser = input("\n\t\t\t\tOpsi : ").upper()
        if inputUser == "A":
            tambahVarianOlahraga()
        elif inputUser == "M":
            menuUtama()
        elif inputUser == "E":
            interaksiKeluar()
        else :
            print("\t\t\t\tinput tidak valid")
            time.sleep(1)


def tambahVarianOlahraga() :
    os.system("cls")
    header()
    subHeader()

    print("")
    print(("Tambah Varian Olahraga").center(lebar))
    print(("-" * 40).center(lebar))
    print("")

    namaOlahragaBaru = input("\t\t\tNama Olahraga Baru : ").strip()
    
    try:
        metOlahragaBaru = float(input("\t\t\tNilai MET (kalori/menit) : "))
        if metOlahragaBaru <= 0:
            print(f"{WARNA_MERAH}\n\t\t\tNilai MET harus lebih dari 0.{WARNA_RESET}")
            time.sleep(2)
            tambahVarianOlahraga()
            return
    except ValueError:
        print(f"{WARNA_MERAH}\n\t\t\tNilai MET harus berupa angka.{WARNA_RESET}")
        time.sleep(2)
        tambahVarianOlahraga()
        return
    # Menentukan ID berikutnya
    next_id = max(daftarOlahraga.keys()) + 1 if daftarOlahraga else 1
    daftarOlahraga[next_id] = {"nama": namaOlahragaBaru, "met": metOlahragaBaru}

    print("")
    print("-" * lebar)
    print(f"{WARNA_HIJAU}\t\t\t'{namaOlahragaBaru}' berhasil ditambahkan!{WARNA_RESET}")
    time.sleep(2)

    opsi("(A) Tambah Lagi  (M) Menu Utama  (E) Keluar")
    while True :
        inputUser = input("\n\t\t\t\tOpsi : ").upper()
        if inputUser == "A":
            tambahVarianOlahraga()
        elif inputUser == "M":
            menuUtama()
        elif inputUser == "E":
            interaksiKeluar()
        else :
            print("\t\t\t\tinput tidak valid")
            time.sleep(1)


def interaksiKeluar() :
    os.system("cls")
    header()
    subHeader()

    print("\n")
    animasiTyping("Terima kasih telah menggunakan FitTraker!")
    animasiTyping("Jaga kesehatan dan tetap semangat berolahraga!")
    animasiTyping("[!]System Shutdown...", kecepatan=0.10)
    print("\n")
    time.sleep(2)
    print("=" * lebar)
    sys.exit()
    


def menuUtama() :
    os.system("cls")
    header()
    subHeader()

    print("")
    print(("Menu Utama").center(lebar))
    print(("-" * 40).center(lebar))

    print("\n\t\t\t\t1. Lihat Profil")
    print("\t\t\t\t2. Catat Log Olahraga")
    print("\t\t\t\t3. Lihat Status Kalori")
    print("\t\t\t\t4. Tambah Varian Olahraga")
    print("\t\t\t\t5. Keluar")


    try :
        inputUser = int(input("\n\t\t\t\tOpsi : "))

        if inputUser == 1 :
            lihatProfil()
        elif inputUser == 2 :
            catatLogOlahraga()
        elif inputUser == 3 :
            lihatStatusKalori()
        elif inputUser == 4 :
            tambahVarianOlahraga()
        elif inputUser == 5 :
            interaksiKeluar()
    
    except ValueError :
        print(f"{WARNA_MERAH}\t\t\t\tinput tidak valid{WARNA_RESET}")
        time.sleep(1)
        menuUtama()

    
def main() :
    welcomePage()


if __name__ == "__main__" :
    main()