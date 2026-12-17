import os
import json
import uuid

from flask import Flask, jsonify, request, send_from_directory

file = "dreams.txt"
DATA_FILE = "dreams.json"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

kamus_tafsir = {
    #MIMPI INDAH
    "bayi": ("Pertanda awal yang baru dan menyenangkan.", "indah"),
    "menikah": ("Kehidupanmu akan lebih bahagia dan harmonis.", "indah"),
    "uang": ("Akan mendapat rezeki tak terduga.", "indah"),
    "terbang": ("Ambisimu besar untuk meraih impian.", "indah"),
    "bunga": ("Mendapat perhatian dan cinta.", "indah"),
    "laut": ("Ketenangan batin dan kedamaian dalam hidup.", "indah"),
    "pelangi": ("Akan datang kebahagiaan setelah masa sulit.", "indah"),
    "makan": ("Menandakan kepuasan dan kebersamaan.", "indah"),
    "matahari": ("Harapan baru dan keberuntungan yang cerah.", "indah"),
    "pelukan": ("Kehangatan dan kasih sayang dari orang terdekat.", "indah"),
    "pohon": ("Pertumbuhan dan kestabilan dalam hidup.", "indah"),
    "burung": ("Kebebasan dan harapan yang tinggi.", "indah"),
    "emas": ("Kekayaan dan keberuntungan yang akan datang.", "indah"),
    "air": ("Ketenangan dan keseimbangan batin.", "indah"),
    "senyum": ("Tanda kebahagiaan dan keberhasilan kecil.", "indah"),
    "mandi": ("Pembersihan diri dari energi negatif.", "indah"),
    "tangga": ("Kemajuan atau perjuangan menuju tujuan.", "indah"),
    "berdoa": ("Ketenangan batin dan harapan baru.", "indah"),
    "mendaki": ("Perjuangan keras akan segera membuahkan hasil.", "indah"),
    "jatuh cinta": ("Kebahagiaan baru dan semangat hidup.", "indah"),
    "menangis": ("Lepasnya beban hati dan kelegaan batin.", "indah"),
    "tertawa": ("Keceriaan dan energi positif di sekitarmu.", "indah"),
    "pesawat": ("Akan ada perjalanan jauh atau peningkatan status.", "indah"),
    "menyapu": ("Membersihkan hal-hal negatif dalam hidup.", "indah"),
    "membaca buku": ("Tanda kebijaksanaan dan ilmu baru.", "indah"),
    "naik sepeda": ("Kemandirian dan keseimbangan hidup.", "indah"),
    "berenang": ("Kemampuan mengendalikan emosi dan situasi.", "indah"),
    "makan nasi": ("Rezeki yang cukup dan ketenangan hati.", "indah"),
    "melihat anak kecil": ("Keceriaan dan kebahagiaan sederhana.", "indah"),
    "melihat ikan": ("Rezeki dan peluang yang datang tiba-tiba.", "indah"),
    "melihat ayam": ("Tanda awal keberhasilan kecil.", "indah"),
    "melihat sapi": ("Kemakmuran dan ketenangan dalam hidup.", "indah"),
    "melihat naga": ("Pertanda kekuatan besar dalam diri sendiri.", "indah"),
    "melihat lebah": ("Kerja kerasmu akan segera membuahkan hasil.", "indah"),
    "melihat kupu-kupu": ("Pertanda transformasi dan keindahan hidup.", "indah"),
    "melihat bintang": ("Impian besar yang bisa tercapai.", "indah"),

    #MIMPI BURUK
    "tenggelam": ("Sedang merasa kewalahan dengan masalah.", "buruk"),
    "hantu": ("Ada ketakutan yang belum terselesaikan.", "buruk"),
    "ular": ("Ada ancaman atau pengkhianatan dari sekitar.", "buruk"),
    "jatuh": ("Kurang percaya diri dan takut gagal.", "buruk"),
    "gelap": ("Kebingungan dan rasa tidak aman.", "buruk"),
    "darah": ("Pertanda kehilangan energi atau semangat.", "buruk"),
    "kematian": ("Akhir dari suatu fase, bukan selalu berarti buruk.", "buruk"),
    "dikejar": ("Ada tekanan atau tanggung jawab yang belum terselesaikan.", "buruk"),
    "banjir": ("Emosi yang meluap dan sulit dikendalikan.", "buruk"),
    "kecelakaan": ("Pertanda kehati-hatian dalam bertindak.", "buruk"),
    "gelas pecah": ("Hubungan atau harapan yang retak.", "buruk"),
    "kebakaran": ("Emosi kuat atau peringatan akan bahaya.", "buruk"),
    "dicuri": ("Kehilangan sesuatu yang berharga, bisa perasaan atau benda.", "buruk"),
    "disakiti": ("Ada luka batin yang belum pulih.", "buruk"),
    "berdarah": ("Pertanda kelelahan fisik atau emosional.", "buruk"),
    "bayangan": ("Bagian diri yang belum kamu terima.", "buruk"),
    "gigi copot": ("Tanda kecemasan atau kehilangan seseorang.", "buruk"),
    "petir": ("Perubahan mendadak yang akan terjadi.", "buruk"),
    "tas hilang": ("Kehilangan tanggung jawab atau rahasia pribadi.", "buruk"),
    "diserang": ("Rasa tidak aman terhadap lingkungan sekitar.", "buruk"),
    "melihat ular besar": ("Ancaman besar yang perlu diwaspadai.", "buruk"),
    "melihat mayat": ("Akhir dari suatu hal yang lama.", "buruk"),
    "melihat buaya": ("Ada orang licik di sekitarmu.", "buruk"),
    "melihat tikus": ("Masalah kecil yang bisa membesar jika diabaikan.", "buruk"),
    "melihat pisau": ("Pertanda konflik atau keputusan sulit.", "buruk"),
    "melihat polisi": ("Rasa bersalah atau takut dihakimi.", "buruk"),
    "melihat bunga layu": ("Hubungan atau harapan yang memudar.", "buruk"),

    #MIMPI BIASA
    "kendaraan": ("Arah hidupmu sedang berubah.", "biasa"),
    "sekolah": ("Memiliki beban tanggung jawab yang meningkat.", "biasa"),
    "teman": ("Butuh dukungan orang-orang terdekat.", "biasa"),
    "rumah": ("Tentang kenyamanan dan kehidupan pribadi.", "biasa"),
    "jalan": ("Sedang mencari arah dan tujuan hidup.", "biasa"),
    "hujan": ("Penyucian diri dan pembaruan emosi.", "biasa"),
    "gunung": ("Tantangan besar yang harus dihadapi.", "biasa"),
    "kucing": ("Simbol intuisi dan kelembutan hati.", "biasa"),
    "anjing": ("Kesetiaan dan perlindungan.", "biasa"),
    "cermin": ("Refleksi diri dan pencarian jati diri.", "biasa"),
    "api": ("Gairah, amarah, atau semangat yang membara.", "biasa"),
    "tidur": ("Butuh istirahat dan menenangkan diri.", "biasa"),
    "berlari": ("Keinginan untuk lari dari masalah atau mencapai tujuan.", "biasa"),
    "senjata": ("Perlindungan diri dan kesiapan menghadapi konflik.", "biasa"),
    "kapal": ("Perjalanan hidup atau perubahan besar.", "biasa"),
    "dimarahi": ("Tanda introspeksi diri agar lebih berhati-hati.", "biasa"),
    "kereta": ("Perjalanan menuju perubahan besar.", "biasa"),
    "motor": ("Ambisi dan arah tujuan hidup yang cepat.", "biasa"),
    "mendengar musik": ("Kedamaian batin dan suasana hati yang cerah.", "biasa"),
    "melihat api": ("Semangat dan kekuatan batin sedang meningkat.", "biasa"),
    "melihat jam": ("Waktu penting semakin dekat, jangan sia-siakan.", "biasa"),
    "melihat jembatan": ("Akan melewati masa transisi hidup.", "biasa"),
    "melihat hujan deras": ("Emosi sedang meluap, tapi akan berakhir damai.", "biasa"),
    "melihat harimau": ("Simbol kekuatan dan tantangan besar.", "biasa"),
    "duduk di kursi": ("Stabilitas dan rasa aman dalam posisi sekarang.", "biasa"),
    "melihat artis": ("Keinginan untuk diperhatikan atau diakui.", "biasa"),
    "bertemu orang mati": ("Pertanda rindu atau pesan dari masa lalu.", "biasa")
}

app = Flask(__name__)


def load_dreams():
    """Load JSON records, migrating the older pipe-delimited journal once."""
    path = os.path.join(BASE_DIR, DATA_FILE)
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []
    legacy = os.path.join(BASE_DIR, file)
    records = []
    if os.path.exists(legacy):
        with open(legacy, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.rstrip("\n").split("|", 2)
                if len(parts) == 3:
                    name, date, story = parts
                    records.append({"id": str(uuid.uuid4()), "name": name,
                                    "date": date, "story": story})
    if records:
        save_dreams(records)
    return records


def save_dreams(records):
    with open(os.path.join(BASE_DIR, DATA_FILE), "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def interpret(story):
    text = story.lower()
    for word in sorted(kamus_tafsir, key=len, reverse=True):
        if word in text:
            meaning, category = kamus_tafsir[word]
            return {"meaning": meaning, "category": category}
    return {"meaning": "Belum ada kata kunci yang cocok. Kamu bisa menjadikan mimpi ini bahan refleksi tentang perasaanmu saat ini.",
            "category": "biasa"}


@app.get("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/style.css")
def stylesheet():
    return send_from_directory(BASE_DIR, "style.css")


@app.get("/api/dreams")
def get_dreams():
    return jsonify(load_dreams())


@app.post("/api/dreams")
def create_dream():
    item = request.get_json(silent=True) or {}
    if not all(str(item.get(k, "")).strip() for k in ("name", "date", "story")):
        return jsonify({"error": "Nama, tanggal, dan cerita wajib diisi."}), 400
    records = load_dreams()
    saved = {"id": str(uuid.uuid4()), "name": str(item["name"]).strip(),
             "date": str(item["date"]).strip(), "story": str(item["story"]).strip()}
    records.append(saved)
    save_dreams(records)
    return jsonify(saved), 201


@app.route("/api/dreams/<dream_id>", methods=["PUT", "DELETE"])
def edit_dream(dream_id):
    records = load_dreams()
    found = next((d for d in records if d.get("id") == dream_id), None)
    if not found:
        return jsonify({"error": "Catatan mimpi tidak ditemukan."}), 404
    if request.method == "DELETE":
        save_dreams([d for d in records if d.get("id") != dream_id])
        return jsonify({"ok": True})
    item = request.get_json(silent=True) or {}
    if not all(str(item.get(k, "")).strip() for k in ("name", "date", "story")):
        return jsonify({"error": "Nama, tanggal, dan cerita wajib diisi."}), 400
    found.update({k: str(item[k]).strip() for k in ("name", "date", "story")})
    save_dreams(records)
    return jsonify(found)


@app.post("/api/dreams/import")
def import_dreams():
    items = request.get_json(silent=True)
    if not isinstance(items, list) or any(not isinstance(d, dict) or
            not all(str(d.get(k, "")).strip() for k in ("name", "date", "story")) for d in items):
        return jsonify({"error": "Format jurnal tidak valid."}), 400
    records = [{"id": str(d.get("id") or uuid.uuid4()), "name": str(d["name"]).strip(),
                "date": str(d["date"]).strip(), "story": str(d["story"]).strip()} for d in items]
    save_dreams(records)
    return jsonify(records)


@app.post("/api/meaning")
def meaning():
    item = request.get_json(silent=True) or {}
    story = str(item.get("story", "")).strip()
    if not story:
        return jsonify({"error": "Cerita mimpi wajib diisi."}), 400
    return jsonify(interpret(story))


if __name__ == "__main__":
    app.run(debug=True)
