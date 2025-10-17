# Quiz Game: CPU dan Penyimpanan Magnetik
# Dibuat oleh Dimas Aprian

score = 0

print("=== QUIZ GAME: CPU dan PENYIMPANAN MAGNETIK ===")
print("Jawab pertanyaan dengan mengetik A, B, C, atau D\n")

# Soal 1
print("1. Fungsi utama CPU dalam sistem komputer adalah...")
print("A. Mengatur aliran listrik ke seluruh komponen")
print("B. Menyimpan data dan program")
print("C. Melakukan pemrosesan data dan instruksi dari program")
print("D. Menghubungkan komputer ke jaringan internet")
jawaban = input("Jawaban kamu: ").upper()

if jawaban == "C":
    print("✅ Benar! CPU berfungsi sebagai otak komputer untuk memproses data.\n")
    score += 1
else:
    print("❌ Salah! Jawaban yang benar: C. Melakukan pemrosesan data dan instruksi.\n")

# Soal 2
print("2. Komponen CPU yang bertugas melakukan operasi aritmetika dan logika adalah...")
print("A. Control Unit")
print("B. Arithmetic Logic Unit (ALU)")
print("C. Register")
print("D. Bus Data")
jawaban = input("Jawaban kamu: ").upper()

if jawaban == "B":
    print("✅ Benar! ALU menjalankan perhitungan aritmetika dan logika.\n")
    score += 1
else:
    print("❌ Salah! Jawaban yang benar: B. Arithmetic Logic Unit (ALU).\n")

# Soal 3
print("3. Komponen CPU yang mengatur jalannya instruksi dan mengontrol kerja bagian lain adalah...")
print("A. Control Unit (CU)")
print("B. Register")
print("C. RAM")
print("D. Hard Disk")
jawaban = input("Jawaban kamu: ").upper()

if jawaban == "A":
    print("✅ Benar! Control Unit mengontrol jalannya instruksi di CPU.\n")
    score += 1
else:
    print("❌ Salah! Jawaban yang benar: A. Control Unit (CU).\n")

# Soal 4
print("4. Berikut ini yang termasuk ke dalam media penyimpanan magnetik adalah...")
print("A. SSD (Solid State Drive)")
print("B. CD-ROM")
print("C. Hard Disk Drive (HDD)")
print("D. Flashdisk")
jawaban = input("Jawaban kamu: ").upper()

if jawaban == "C":
    print("✅ Benar! Hard Disk Drive menggunakan piringan magnetik untuk menyimpan data.\n")
    score += 1
else:
    print("❌ Salah! Jawaban yang benar: C. Hard Disk Drive (HDD).\n")

# Soal 5
print("5. Di antara berikut ini, manakah yang BUKAN termasuk jenis penyimpanan magnetik?")
print("A. Floppy Disk")
print("B. Magnetic Tape")
print("C. Hard Disk")
print("D. CD/DVD")
jawaban = input("Jawaban kamu: ").upper()

if jawaban == "D":
    print("✅ Benar! CD/DVD menggunakan teknologi optik, bukan magnetik.\n")
    score += 1
else:
    print("❌ Salah! Jawaban yang benar: D. CD/DVD.\n")

# Soal 6
print("6. Pita magnetik (Magnetic Tape) paling sering digunakan untuk...")
print("A. Menyimpan data sementara saat komputer berjalan")
print("B. Backup dan arsip data dalam jumlah besar")
print("C. Menyimpan sistem operasi komputer")
print("D. Menjalankan program secara langsung")
jawaban = input("Jawaban kamu: ").upper()

if jawaban == "B":
    print("✅ Benar! Magnetic Tape banyak digunakan untuk backup data besar.\n")
    score += 1
else:
    print("❌ Salah! Jawaban yang benar: B. Backup dan arsip data besar.\n")

# Hasil akhir
print("=== HASIL AKHIR ===")
print(f"Skor kamu: {score}/6")

if score == 6:
    print("🎯 Sempurna! Kamu benar-benar paham konsep CPU dan penyimpanan magnetik!")
elif score >= 4:
    print("💪 Bagus! Kamu sudah paham dasar-dasarnya, tinggal sedikit lagi sempurna.")
elif score >= 2:
    print("🙂 Lumayan, tapi coba pelajari lagi fungsi tiap komponen CPU.")
else:
    print("😅 Wah, masih perlu belajar lagi tentang hardware komputer!")
