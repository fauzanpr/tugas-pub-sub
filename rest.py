import requests

import json

REST_URL = "http://10.34.100.103:8080"

def cek(label, kondisi):

    status = "✅ LULUS" if kondisi else "❌ GAGAL"

    print(f" {status} — {label}")

print("=" * 60)

print(" MULAI MENGERJAKAN TUGAS (REST ONLY)")

print("=" * 60)

# ════════════════════════════════════════════════════════════════

# SOAL 1 — REST: Ambil data mahasiswa

# ════════════════════════════════════════════════════════════════

print("\n📌 SOAL 1: Ambil data semua mahasiswa menggunakan REST")

r = requests.get(f"{REST_URL}/mahasiswa")

data = r.json()

cek("Status HTTP adalah 200", r.status_code == 200)

cek("Response berisi key 'data'", "data" in data)

cek("Ada minimal 1 mahasiswa", len(data.get("data", [])) > 0)

print(f" Data diterima: {json.dumps(data, indent=4, ensure_ascii=False)}")

# ════════════════════════════════════════════════════════════════

# SOAL 2 — REST: Tambah mahasiswa

# ════════════════════════════════════════════════════════════════

print("\n📌 SOAL 2: Tambah mahasiswa baru menggunakan REST POST")

NIM_ANDA   = "12345678"

NAMA_ANDA  = "Nama Anda"

JURUSAN    = "Informatika"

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

# ════════════════════════════════════════════════════════════════

# SOAL 3 — REST: Verifikasi data

# ════════════════════════════════════════════════════════════════

print("\n📌 SOAL 3: Verifikasi data berdasarkan NIM")

r3 = requests.get(f"{REST_URL}/mahasiswa/{NIM_ANDA}")

cek("Status HTTP adalah 200", r3.status_code == 200)

cek(f"Nama sesuai ({NAMA_ANDA})", NAMA_ANDA in r3.text)

# ════════════════════════════════════════════════════════════════

# SOAL 4 — REST: Update data

# ════════════════════════════════════════════════════════════════

print("\n📌 SOAL 4: Update jurusan mahasiswa")

JURUSAN_BARU = "Sistem Informasi"

r4 = requests.put(

    f"{REST_URL}/mahasiswa/{NIM_ANDA}",

    json={"jurusan": JURUSAN_BARU}

)

cek("Status HTTP adalah 200", r4.status_code == 200)

cek("Jurusan berhasil diupdate", JURUSAN_BARU in r4.text)

# ════════════════════════════════════════════════════════════════

# SOAL 5 — (OPSIONAL) Endpoint tambahan

# ════════════════════════════════════════════════════════════════

print("\n📌 SOAL 5 (OPSIONAL): Cari berdasarkan jurusan")

try:

    r5 = requests.get(f"{REST_URL}/mahasiswa/cari?jurusan=Informatika")

    print(f" Response: {r5.json()}")

    cek("Endpoint berfungsi", r5.status_code == 200)

except:

    print(" ⚠️ Endpoint belum dibuat (opsional)")

# ════════════════════════════════════════════════════════════════

# RINGKASAN

# ════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)

print(" SELESAI — REST ONLY")

print("=" * 60)

print("""

Checklist:

[ ] GET data mahasiswa

[ ] POST tambah mahasiswa

[ ] GET by NIM

[ ] PUT update data

[ ] (Opsional) Endpoint filter jurusan

""")