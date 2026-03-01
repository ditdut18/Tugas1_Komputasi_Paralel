from multiprocessing import Process, Queue
import time

def kalikan_baris(indeks_baris, nilai_baris, matriks_b, antrean):
    jumlah_kolom_b = len(matriks_b[0])
    baris_hasil = []

    for j in range(jumlah_kolom_b):
        nilai_sementara = 0
        for k in range(len(nilai_baris)):
            nilai_sementara += nilai_baris[k] * matriks_b[k][j]
        baris_hasil.append(nilai_sementara)

    
    antrean.put((indeks_baris, baris_hasil))

if __name__ == "__main__":
    
    matriks_a = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    matriks_b = [
        [7, 8, 9],
        [9, 10, 11],
        [11, 12, 13]
    ]

    print("=== Program Perkalian Matriks Paralel ===")
    
    waktu_mulai = time.time()

    antrean_hasil = Queue()
    daftar_proses = []

    
    for i, baris in enumerate(matriks_a):
        proses = Process(target=kalikan_baris, args=(i, baris, matriks_b, antrean_hasil))
        daftar_proses.append(proses)
        proses.start()

    for proses in daftar_proses:
        proses.join()

    
    hasil_akhir = [None] * len(matriks_a)
    while not antrean_hasil.empty():
        indeks, hasil_baris = antrean_hasil.get()
        hasil_akhir[indeks] = hasil_baris
        
    waktu_selesai = time.time()

    print("\nHasil Perkalian:")
    for baris in hasil_akhir:
        print(baris)
        
    print(f"\nWaktu komputasi: {waktu_selesai - waktu_mulai:.5f} detik")