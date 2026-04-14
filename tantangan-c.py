import paho.mqtt.client as mqtt
import json, time, threading
from datetime import datetime

# ── Ubah nilai ini sesuai lingkungan Anda ──────────────────────────────
BROKER_HOST = "10.34.100.103"   # ganti dengan IP server jika broker di mesin lain
BROKER_PORT = 1883

# SUBSCRIBER
TOPIK_A   = "gedung/lantai1/#"
durasi_detik = 1000

pesan_diterima = []

def saat_terhubung(client, userdata, flags, rc, props):
    print(f"✓ Terhubung ke broker (rc={rc})")
    client.subscribe(TOPIK_A, qos=1)
    print(f"  Berlangganan topik: '{TOPIK_A}'")

def saat_pesan_masuk(client, userdata, msg):
    isi_pesan_string = msg.payload.decode()
    pesan_diterima.append(isi_pesan_string)
    print(f"  📨 [{msg.topic}]  {isi_pesan_string}")

sub1 = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="tantangan-c-lwt-fauzan")
sub1.on_connect = saat_terhubung
sub1.on_message = saat_pesan_masuk

sub1.connect(BROKER_HOST, BROKER_PORT, keepalive=60)
sub1.loop_start()

print(f"Mendengarkan selama {durasi_detik} detik … dimulai pada {datetime.now()}")
time.sleep(durasi_detik)
sub1.loop_stop()
sub1.disconnect()
print(f"\nSelesai. Total pesan diterima: {len(pesan_diterima)}")