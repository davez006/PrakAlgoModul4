while True:
    
    bulan = int(input("Masukkan nomor bulan (1-12): "))
    tahun = int(input("Masukkan tahun: "))

    
    if 1 <= bulan <= 12:
        
        if bulan in [1, 3, 5, 7, 8, 10, 12]:
            hari = 31
        elif bulan in [4, 6, 9, 11]:
            hari = 30
        elif bulan == 2:
            
            if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
                hari = 29
            else:
                hari = 28
        
        print(f"Jumlah hari pada bulan {bulan} tahun {tahun} adalah {hari} hari.\n")
    else:
        print("Nomor bulan tidak valid! Harus antara 1 sampai 12.\n")

    
    ulang = input("Ingin cek lagi? (y/n): ").lower()
    if ulang != 'y':
        print("Program selesai.")
        break