import json
import requests

REST_URL = "http://10.34.100.103:8080"


def cek(label, kondisi):
    status = "✅ LULUS" if kondisi else "❌ GAGAL"
    print(f" {status} — {label}")


print("=" * 60)

print(" MULAI MENGERJAKAN TUGAS (REST ONLY)")

print("=" * 60)

# Verifikasi Data
print("\n📌 SOAL 2: Tambah mahasiswa baru menggunakan REST POST")
NIM_ANDA   = "256150100011004"
NAMA_ANDA  = "Fauzan Pradana"
JURUSAN    = "Teknik Informatika"
r2 = requests.post(
    f"{REST_URL}/mahasiswa",
    json={
        "nim": NIM_ANDA,
        "nama": NAMA_ANDA,
        "jurusan": JURUSAN
    }
)
cek("Status HTTP adalah 201 (Created)", r2.status_code == 201)
cek("NIM ada di response", NIM_ANDA in r2.text)
