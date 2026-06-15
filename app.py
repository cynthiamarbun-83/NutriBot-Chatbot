import database

def main():
    # Inisialisasi database saat aplikasi pertama kali berjalan
    database.init_db()
    
    print("=========================================")
    print("      Selamat Datang di NutriBot V1      ")
    print("=========================================")
    print("Halo! Aku adalah asisten kesehatanmu.")
    
    # Menu Chatbot sederhana
    while True:
        print("\nAda yang bisa aku bantu?")
        print("1. Daftarkan Profil Saya (Nama, BB, TB)")
        print("2. Catat Kalori Makanan Baru")
        print("3. Cek Total Kalori Hari Ini")
        print("4. Keluar")
        
        pilihan = input("Masukkan pilihan (1/2/3/4): ")
        
        if pilihan == '1':
            nama = input("Masukkan nama kamu: ")
            bb = float(input("Berat badan (kg): "))
            tb = float(input("Tinggi badan (cm): "))
            # Rumus kasar target kalori harian sederhana
            target = bb * 30 
            database.tambah_user(nama, bb, tb, target)
            print(f"\n[NutriBot]: Profil berhasil disimpan! Target kalori harianmu adalah sekitar {target} kkal.")
            
        elif pilihan == '2':
            makanan = input("Nama makanan/minuman: ")
            kalori = float(input("Estimasi kalori (kkal): "))
            database.tambah_log_makan(makanan, kalori)
            print(f"\n[NutriBot]: Berhasil mencatat {makanan} ({kalori} kkal) ke database!")
            
        elif pilihan == '3':
            total = database.ambil_total_kalori_hari_ini()
            print(f"\n[NutriBot]: Total konsumsi kalorimu hari ini adalah {total} kkal.")
            if total > 2000:
                print("[NutriBot]: Peringatan! Konsumsi kamu sudah mendekati batas harian rata-rata.")
                
        elif pilihan == '4':
            print("\n[NutriBot]: Terima kasih sudah menjaga kesehatan bersama NutriBot. Sampai jumpa!")
            break
        else:
            print("\n[NutriBot]: Pilihan tidak valid, silakan coba lagi.")

if __name__ == '__main__':
    main()