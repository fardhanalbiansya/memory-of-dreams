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

# Kamus ini mencakup lebih banyak tokoh, tempat, kegiatan, benda, alam,
# perasaan, dan peristiwa. Asosiasi di bawah adalah bahan refleksi, bukan
# ramalan atau arti yang berlaku untuk semua orang.
kamus_tafsir.update({
    # Keluarga, relasi, dan orang yang dikenal
    "ayah": ("Bisa berkaitan dengan dukungan, aturan, atau hubunganmu dengan sosok ayah.", "biasa"),
    "bapak": ("Bisa berkaitan dengan dukungan, aturan, atau hubunganmu dengan sosok ayah.", "biasa"),
    "ibu": ("Bisa mengingatkan pada rasa aman, perhatian, atau hubunganmu dengan sosok ibu.", "biasa"),
    "mama": ("Bisa mengingatkan pada rasa aman, perhatian, atau hubunganmu dengan sosok ibu.", "biasa"),
    "papa": ("Bisa berkaitan dengan dukungan, aturan, atau hubunganmu dengan sosok ayah.", "biasa"),
    "orang tua": ("Mungkin mencerminkan keluarga, nasihat, harapan, atau kebutuhan akan dukungan.", "biasa"),
    "saudara": ("Bisa mencerminkan kedekatan, persaingan, atau urusan bersama keluarga.", "biasa"),
    "kakak": ("Mungkin berkaitan dengan perlindungan, teladan, atau perbandingan dengan orang lain.", "biasa"),
    "adik": ("Bisa mengingatkan pada kepedulian, tanggung jawab, atau sisi diri yang perlu dirawat.", "biasa"),
    "kakek": ("Mungkin membawa kenangan keluarga, pengalaman, atau nasihat yang pernah kamu dengar.", "biasa"),
    "nenek": ("Mungkin membawa kenangan keluarga, rasa nyaman, atau tradisi yang dekat denganmu.", "biasa"),
    "anak": ("Bisa berkaitan dengan harapan, tanggung jawab, atau sisi diri yang sedang berkembang.", "biasa"),
    "bayi baru lahir": ("Mungkin menggambarkan awal baru, hal yang masih rapuh, atau tanggung jawab baru.", "indah"),
    "pasangan": ("Bisa mencerminkan kedekatan, komunikasi, atau hal yang sedang kamu pikirkan dalam hubungan.", "biasa"),
    "pacar": ("Mungkin berkaitan dengan rasa dekat, harapan, atau percakapan yang tertunda.", "biasa"),
    "mantan": ("Sering kali mengingatkan pada kenangan atau perasaan lama, bukan pertanda harus kembali.", "biasa"),
    "sahabat": ("Bisa mencerminkan rasa percaya, dukungan, atau kebutuhan untuk terhubung dengan teman.", "indah"),
    "teman lama": ("Mungkin membangkitkan kenangan, perubahan hubungan, atau bagian hidup yang dulu.", "biasa"),
    "orang asing": ("Bisa mewakili hal baru, rasa ingin tahu, atau sisi diri yang belum kamu kenal.", "biasa"),
    "guru": ("Mungkin berkaitan dengan belajar, penilaian, aturan, atau seseorang yang kamu jadikan teladan.", "biasa"),
    "dokter": ("Bisa muncul saat kamu memikirkan kesehatan, pertolongan, atau kebutuhan untuk merawat diri.", "biasa"),
    "perawat": ("Mungkin mengingatkan pada kepedulian, pemulihan, atau keinginan untuk membantu.", "biasa"),
    "polisi": ("Bisa berkaitan dengan aturan, rasa aman, tanggung jawab, atau takut dinilai.", "biasa"),
    "pemadam kebakaran": ("Mungkin mencerminkan upaya mencari bantuan saat menghadapi keadaan mendesak.", "biasa"),
    "presiden": ("Bisa mewakili kepemimpinan, tanggung jawab besar, atau perhatianmu pada keadaan masyarakat.", "biasa"),
    "raja": ("Mungkin berkaitan dengan kuasa, aturan, ambisi, atau tokoh dalam cerita yang kamu kenal.", "biasa"),
    "ratu": ("Mungkin berkaitan dengan kepemimpinan, kemandirian, atau cerita dan budaya yang kamu kenal.", "biasa"),
    "selebriti": ("Bisa mencerminkan kekaguman, aspirasi, atau keinginan untuk diakui.", "biasa"),
    "bayi menangis": ("Bisa menggambarkan kebutuhan yang belum tersampaikan atau rasa perlu memberi perhatian.", "biasa"),
    "bertemu keluarga": ("Mungkin berkaitan dengan kerinduan, kedekatan, atau urusan keluarga yang sedang dipikirkan.", "biasa"),
    "reuni": ("Bisa membangkitkan kenangan lama dan pikiran tentang perubahan diri atau hubungan.", "biasa"),
    "pernikahan": ("Mungkin mencerminkan komitmen, perubahan peran, atau bayanganmu tentang kebersamaan.", "biasa"),
    "perceraian": ("Bisa menggambarkan perubahan hubungan, kekhawatiran, atau kebutuhan akan batas yang jelas.", "biasa"),
    "melahirkan": ("Mungkin melambangkan proses memulai sesuatu atau merawat gagasan baru.", "indah"),
    "hamil": ("Bisa berkaitan dengan sesuatu yang sedang kamu rencanakan, kembangkan, atau tunggu.", "biasa"),

    # Kegiatan, pilihan, dan situasi sehari-hari
    "berbicara": ("Mungkin menunjukkan pikiran atau perasaan yang ingin kamu ungkapkan.", "biasa"),
    "berbicara di depan umum": ("Bisa berkaitan dengan kepercayaan diri, persiapan, atau rasa dinilai orang lain.", "biasa"),
    "bertengkar": ("Mungkin mencerminkan ketegangan, perbedaan pendapat, atau batas yang perlu dibicarakan.", "biasa"),
    "meminta maaf": ("Bisa terkait dengan penyesalan, kepedulian pada hubungan, atau keinginan memperbaiki keadaan.", "biasa"),
    "memaafkan": ("Mungkin mencerminkan proses berdamai dengan pengalaman atau seseorang.", "indah"),
    "tersesat": ("Bisa menggambarkan kebingungan, banyak pilihan, atau kebutuhan menentukan arah.", "biasa"),
    "terlambat": ("Mungkin berkaitan dengan tekanan waktu, kekhawatiran tertinggal, atau persiapan.", "biasa"),
    "lupa": ("Bisa mencerminkan beban pikiran, kekhawatiran melewatkan sesuatu, atau kebutuhan beristirahat.", "biasa"),
    "mencari sesuatu": ("Mungkin menggambarkan usaha menemukan jawaban, tujuan, atau rasa aman.", "biasa"),
    "menemukan barang": ("Bisa berkaitan dengan menyadari kemampuan, kenangan, atau peluang yang sebelumnya terlewat.", "indah"),
    "kehilangan barang": ("Mungkin mencerminkan kekhawatiran tentang tanggung jawab, perubahan, atau hal yang penting bagimu.", "biasa"),
    "bersembunyi": ("Bisa menggambarkan keinginan menghindari tekanan atau kebutuhan akan ruang pribadi.", "biasa"),
    "menolong orang": ("Mungkin menunjukkan empati, kepedulian, atau keinginan merasa berguna.", "indah"),
    "ditolong": ("Bisa mengingatkan bahwa kamu membutuhkan atau menghargai dukungan dari orang lain.", "indah"),
    "gagal ujian": ("Sering berkaitan dengan tekanan prestasi atau takut belum siap, bukan ramalan hasil.", "biasa"),
    "ujian": ("Mungkin mencerminkan penilaian, tantangan, atau sesuatu yang sedang kamu persiapkan.", "biasa"),
    "lulus": ("Bisa menggambarkan lega, usaha yang dihargai, atau harapan melewati suatu tahap.", "indah"),
    "wisuda": ("Mungkin mencerminkan pencapaian, perpisahan dengan satu tahap, atau tujuan belajar.", "indah"),
    "belajar": ("Bisa berkaitan dengan rasa ingin tahu, persiapan, atau pengalaman baru.", "biasa"),
    "bekerja": ("Mungkin mencerminkan tanggung jawab, rutinitas, atau cara kamu menilai usahamu.", "biasa"),
    "dipecat": ("Bisa muncul dari kekhawatiran tentang perubahan, penerimaan, atau rasa aman.", "biasa"),
    "mendapat pekerjaan": ("Mungkin menggambarkan harapan, kemandirian, atau kesiapan mencoba hal baru.", "indah"),
    "pindah rumah": ("Bisa berkaitan dengan perubahan kebiasaan, lingkungan, atau kebutuhan akan awal baru.", "biasa"),
    "membersihkan rumah": ("Mungkin mencerminkan keinginan merapikan urusan atau membuat ruang terasa nyaman.", "indah"),
    "memasak": ("Bisa berkaitan dengan kreativitas, perawatan diri, atau kebersamaan.", "biasa"),
    "mencuci": ("Mungkin menggambarkan rutinitas, keinginan merapikan sesuatu, atau memulai kembali.", "biasa"),
    "berbelanja": ("Bisa mencerminkan pilihan, kebutuhan, keinginan, atau pengelolaan sumber daya.", "biasa"),
    "menawar": ("Mungkin berkaitan dengan negosiasi, rasa adil, atau cara menyampaikan kebutuhan.", "biasa"),
    "bermain": ("Bisa mengingatkan pada kebutuhan akan jeda, kesenangan, atau spontanitas.", "indah"),
    "menari": ("Mungkin mencerminkan ekspresi diri, kebebasan, atau kegembiraan.", "indah"),
    "menyanyi": ("Bisa berkaitan dengan ekspresi perasaan, kenangan, atau keinginan didengar.", "indah"),
    "melukis": ("Mungkin menggambarkan kreativitas atau usaha memberi bentuk pada perasaan.", "indah"),
    "menggambar": ("Bisa berkaitan dengan imajinasi, kreativitas, atau cara menyampaikan gagasan.", "indah"),
    "memotret": ("Mungkin mencerminkan keinginan menyimpan kenangan atau memperhatikan detail.", "biasa"),
    "berdoa di tempat ibadah": ("Bisa berkaitan dengan ketenangan, keyakinan, komunitas, atau pencarian makna pribadi.", "biasa"),
    "tersenyum": ("Mungkin mencerminkan keramahan, rasa lega, atau cara menunjukkan perasaan kepada orang lain.", "indah"),
    "berteriak": ("Bisa menggambarkan emosi kuat atau sesuatu yang terasa sulit disampaikan.", "biasa"),
    "terdiam": ("Mungkin berkaitan dengan merenung, menahan kata-kata, atau merasa tidak didengar.", "biasa"),
    "telanjang": ("Bisa mencerminkan rasa rentan, takut dinilai, atau keinginan tampil apa adanya.", "biasa"),
    "tidak bisa bergerak": ("Mungkin menggambarkan rasa terhambat atau kehilangan kendali dalam suatu situasi.", "biasa"),
    "terbangun kesiangan": ("Bisa berkaitan dengan kekhawatiran soal waktu, jadwal, atau tanggung jawab.", "biasa"),
    "berjalan tanpa alas kaki": ("Mungkin mengingatkan pada kesederhanaan, kerentanan, atau hubungan dengan lingkungan.", "biasa"),
    "memakai baju baru": ("Bisa mencerminkan perubahan peran, citra diri, atau kesiapan memulai tahap baru.", "indah"),
    "memakai baju lama": ("Mungkin membawa kembali kenangan atau kebiasaan yang masih terasa dekat.", "biasa"),
    "menerima hadiah": ("Bisa berkaitan dengan rasa dihargai, kejutan, atau harapan dari suatu hubungan.", "indah"),
    "memberi hadiah": ("Mungkin menunjukkan kepedulian, rasa terima kasih, atau keinginan mendekat.", "indah"),
    "membuka pintu": ("Bisa melambangkan pilihan, rasa ingin tahu, atau kesiapan menghadapi hal baru.", "biasa"),
    "pintu terkunci": ("Mungkin mencerminkan hambatan, batas, atau sesuatu yang belum siap kamu hadapi.", "biasa"),
    "jendela": ("Bisa berkaitan dengan sudut pandang, rasa ingin tahu, atau harapan akan perubahan.", "biasa"),
    "naik tangga": ("Mungkin menggambarkan usaha bertahap menuju tujuan atau tanggung jawab baru.", "indah"),
    "turun tangga": ("Bisa mencerminkan meninjau kembali keadaan atau menghadapi hal yang selama ini dihindari.", "biasa"),

    # Tempat dan lingkungan
    "kamar tidur": ("Mungkin berkaitan dengan privasi, istirahat, atau kehidupan batinmu.", "biasa"),
    "kamar mandi": ("Bisa mencerminkan kebutuhan akan privasi, kebersihan, atau waktu untuk diri sendiri.", "biasa"),
    "dapur": ("Mungkin mengingatkan pada rumah, rutinitas, kreativitas, atau kebersamaan.", "biasa"),
    "rumah masa kecil": ("Bisa membangkitkan kenangan, rasa aman, atau pengalaman yang membentuk dirimu.", "biasa"),
    "rumah baru": ("Mungkin berkaitan dengan perubahan, kemandirian, atau bayangan tentang masa depan.", "indah"),
    "rumah kosong": ("Bisa menggambarkan kesepian, ruang untuk berubah, atau sesuatu yang terasa belum lengkap.", "biasa"),
    "rumah rusak": ("Mungkin mencerminkan stres, perubahan, atau kebutuhan memperhatikan rasa aman.", "biasa"),
    "apartemen": ("Bisa berkaitan dengan privasi, kehidupan bersama, atau ruang pribadi.", "biasa"),
    "sekolah dasar": ("Mungkin membawa kenangan awal belajar, pertemanan, atau pengalaman masa kecil.", "biasa"),
    "kampus": ("Bisa mencerminkan pencarian arah, belajar mandiri, atau tekanan mencapai tujuan.", "biasa"),
    "kantor": ("Mungkin berkaitan dengan pekerjaan, tanggung jawab, atau hubungan dengan rekan.", "biasa"),
    "pasar": ("Bisa menggambarkan banyak pilihan, interaksi sosial, atau kebutuhan sehari-hari.", "biasa"),
    "mal": ("Mungkin berkaitan dengan pilihan, hiburan, kebiasaan, atau pengaruh lingkungan.", "biasa"),
    "rumah sakit": ("Bisa muncul saat memikirkan pemulihan, kesehatan, atau kepedulian terhadap seseorang.", "biasa"),
    "bandara": ("Mungkin mencerminkan transisi, perpisahan, harapan, atau rencana perjalanan.", "biasa"),
    "stasiun": ("Bisa berkaitan dengan menunggu, pilihan arah, atau perpindahan dari satu tahap ke tahap lain.", "biasa"),
    "terminal": ("Mungkin menggambarkan perjalanan, persimpangan pilihan, atau menunggu kesempatan.", "biasa"),
    "perpustakaan": ("Bisa mencerminkan rasa ingin tahu, kebutuhan mencari informasi, atau ketenangan.", "indah"),
    "museum": ("Mungkin membawa perhatian pada sejarah, kenangan, atau hal yang ingin kamu pelajari.", "biasa"),
    "bioskop": ("Bisa berkaitan dengan cerita, hiburan, atau cara melihat pengalaman dari kejauhan.", "biasa"),
    "restoran": ("Mungkin mencerminkan kebersamaan, kebutuhan, atau suasana sosial.", "biasa"),
    "hotel": ("Bisa menggambarkan masa singgah, perubahan rutinitas, atau kebutuhan beristirahat.", "biasa"),
    "desa": ("Mungkin mengingatkan pada kesederhanaan, komunitas, atau kenangan tempat tertentu.", "biasa"),
    "kota": ("Bisa mencerminkan kesibukan, peluang, keramaian, atau tuntutan hidup sehari-hari.", "biasa"),
    "gedung tinggi": ("Mungkin berkaitan dengan ambisi, pencapaian, atau perasaan menghadapi sesuatu yang besar.", "biasa"),
    "jembatan": ("Bisa melambangkan penghubung, keputusan, atau masa peralihan.", "biasa"),
    "terowongan": ("Mungkin menggambarkan masa sulit yang sedang dijalani atau jalan menuju keadaan baru.", "biasa"),
    "lorong": ("Bisa mencerminkan pilihan, rasa penasaran, atau keadaan yang belum jelas.", "biasa"),
    "pantai": ("Mungkin berkaitan dengan istirahat, kenangan, atau pertemuan antara perasaan dan pikiran.", "biasa"),
    "pulau": ("Bisa menggambarkan kebutuhan menyendiri, kemandirian, atau mencari tempat yang aman.", "biasa"),
    "hutan": ("Mungkin mencerminkan rasa ingin tahu, kebingungan, atau hubungan dengan alam.", "biasa"),
    "taman": ("Bisa mengingatkan pada perawatan, pertumbuhan, atau ruang untuk bersantai.", "indah"),
    "kebun": ("Mungkin berkaitan dengan kesabaran, merawat sesuatu, atau hasil dari usaha bertahap.", "indah"),
    "sawah": ("Bisa membawa kenangan, kerja keras, atau hubungan dengan alam dan kehidupan sehari-hari.", "biasa"),
    "padang rumput": ("Mungkin menggambarkan ruang terbuka, kebebasan, atau keinginan untuk beristirahat.", "indah"),
    "gurun": ("Bisa mencerminkan rasa sepi, daya tahan, atau pencarian sumber daya dan arah.", "biasa"),
    "gua": ("Mungkin menggambarkan ruang tersembunyi, perlindungan, atau hal yang sedang kamu renungkan.", "biasa"),
    "kuburan": ("Bisa berkaitan dengan kenangan, kehilangan, atau perubahan; bukan pertanda kematian.", "biasa"),
    "gereja": ("Mungkin mencerminkan komunitas, keyakinan pribadi, tradisi, atau kebutuhan akan ketenangan.", "biasa"),
    "masjid": ("Mungkin mencerminkan komunitas, keyakinan pribadi, tradisi, atau kebutuhan akan ketenangan.", "biasa"),
    "candi": ("Bisa mengingatkan pada sejarah, kebudayaan, perjalanan, atau hal yang kamu kagumi.", "biasa"),
    "istana": ("Mungkin berkaitan dengan imajinasi, cita-cita, kekuasaan, atau cerita yang pernah kamu dengar.", "biasa"),
    "kebun binatang": ("Bisa mencerminkan rasa ingin tahu tentang hewan, kebebasan, atau tanggung jawab merawat.", "biasa"),
    "laut dalam": ("Mungkin menggambarkan perasaan yang luas, hal yang belum diketahui, atau rasa kagum.", "biasa"),

    # Perjalanan, kendaraan, dan teknologi
    "mobil": ("Mungkin berkaitan dengan kemandirian, arah yang kamu pilih, atau kendali atas perjalanan.", "biasa"),
    "bus": ("Bisa mencerminkan perjalanan bersama, rutinitas, atau mengikuti arah kelompok.", "biasa"),
    "sepeda": ("Mungkin berkaitan dengan keseimbangan, usaha pribadi, atau kebebasan bergerak.", "biasa"),
    "sepeda motor": ("Bisa menggambarkan kemandirian, kecepatan, atau cara menghadapi risiko sehari-hari.", "biasa"),
    "truk": ("Mungkin mencerminkan beban tanggung jawab atau pekerjaan yang sedang kamu pikul.", "biasa"),
    "ambulans": ("Bisa muncul karena perhatian pada keadaan darurat, kesehatan, atau keinginan menolong.", "biasa"),
    "kapal laut": ("Mungkin menggambarkan perjalanan panjang, kerja sama, atau menghadapi perubahan.", "biasa"),
    "perahu": ("Bisa berkaitan dengan perjalanan, perasaan, atau cara menyesuaikan diri dengan keadaan.", "biasa"),
    "helikopter": ("Mungkin mencerminkan keinginan melihat masalah dari sudut pandang yang lebih luas.", "biasa"),
    "roket": ("Bisa menggambarkan ambisi, rasa ingin tahu, atau keinginan mencapai sesuatu dengan cepat.", "indah"),
    "naik mobil": ("Mungkin berkaitan dengan tujuan, kendali, atau perjalanan yang sedang kamu jalani.", "biasa"),
    "naik bus": ("Bisa mencerminkan perjalanan bersama, rutinitas, atau pilihan yang dipengaruhi kelompok.", "biasa"),
    "naik kereta": ("Mungkin menggambarkan perjalanan bertahap, jadwal, atau arah yang sudah direncanakan.", "biasa"),
    "naik pesawat": ("Bisa berkaitan dengan rencana besar, perubahan, atau keinginan melihat hal baru.", "biasa"),
    "kehilangan kendaraan": ("Mungkin mencerminkan kekhawatiran kehilangan kendali atau kebebasan memilih.", "biasa"),
    "tersesat di jalan": ("Bisa menggambarkan kebingungan atau kebutuhan meninjau kembali tujuan.", "biasa"),
    "lalu lintas": ("Mungkin berkaitan dengan hambatan, kesabaran, atau banyaknya tuntutan sekaligus.", "biasa"),
    "macet": ("Bisa mencerminkan rasa tertahan, frustrasi, atau hal yang berjalan lebih lambat dari harapan.", "biasa"),
    "kecelakaan mobil": ("Mungkin muncul dari rasa khawatir tentang keselamatan atau hilangnya kendali.", "biasa"),
    "ponsel": ("Bisa berkaitan dengan komunikasi, perhatian, atau hubunganmu dengan teknologi.", "biasa"),
    "telepon": ("Mungkin menggambarkan pesan, hubungan, atau percakapan yang ingin kamu lakukan.", "biasa"),
    "komputer": ("Bisa mencerminkan belajar, bekerja, kreativitas, atau banyaknya informasi.", "biasa"),
    "internet": ("Mungkin berkaitan dengan hubungan sosial, informasi, atau kebutuhan mengambil jeda dari layar.", "biasa"),
    "media sosial": ("Bisa mencerminkan hubungan, perbandingan diri, atau kebutuhan untuk merasa diterima.", "biasa"),
    "robot": ("Mungkin menggambarkan rutinitas, teknologi, atau kekhawatiran kehilangan kendali manusia.", "biasa"),
    "kecerdasan buatan": ("Bisa mencerminkan rasa ingin tahu, perubahan teknologi, atau pertanyaan tentang masa depan.", "biasa"),
    "kamera": ("Mungkin berkaitan dengan kenangan, pengamatan, atau keinginan melihat sesuatu lebih jelas.", "biasa"),
    "televisi": ("Bisa mencerminkan informasi, hiburan, atau cerita yang baru kamu lihat.", "biasa"),
    "radio": ("Mungkin berkaitan dengan pesan, musik, berita, atau kenangan tertentu.", "biasa"),
    "jam tangan": ("Bisa mengingatkan pada jadwal, kesabaran, atau perhatian terhadap waktu.", "biasa"),
    "kunci": ("Mungkin melambangkan akses, solusi, privasi, atau rasa aman.", "biasa"),
    "dompet": ("Bisa berkaitan dengan identitas, kemandirian, atau pengelolaan kebutuhan.", "biasa"),
    "sepatu": ("Mungkin menggambarkan langkah, kesiapan, atau perjalanan yang sedang kamu pilih.", "biasa"),
    "kacamata": ("Bisa mencerminkan cara pandang, kebutuhan akan kejelasan, atau perhatian pada detail.", "biasa"),
    "buku": ("Mungkin berkaitan dengan belajar, cerita, kenangan, atau jawaban yang sedang dicari.", "biasa"),
    "surat": ("Bisa menggambarkan pesan, perasaan yang belum disampaikan, atau kenangan.", "biasa"),
    "uang kertas": ("Mungkin berkaitan dengan kebutuhan, rasa aman, nilai diri, atau pilihan sehari-hari.", "biasa"),
    "kartu kredit": ("Bisa mencerminkan pengeluaran, kepercayaan, atau kekhawatiran tentang tanggung jawab.", "biasa"),
    "perhiasan": ("Mungkin berkaitan dengan kenangan, penghargaan diri, atau sesuatu yang kamu anggap berharga.", "biasa"),
    "cincin": ("Bisa melambangkan ikatan, janji, komitmen, atau makna pribadi sebuah kenangan.", "biasa"),
    "mahkota": ("Mungkin mencerminkan pengakuan, tanggung jawab, ambisi, atau permainan imajinasi.", "biasa"),
    "kacamata hitam": ("Bisa berkaitan dengan privasi, perlindungan, atau cara kamu menampilkan diri.", "biasa"),

    # Hewan dan makhluk hidup
    "kuda": ("Mungkin melambangkan tenaga, kebebasan bergerak, atau hubungan dengan alam.", "biasa"),
    "gajah": ("Bisa mengingatkan pada kekuatan, ingatan, keluarga, atau kekaguman pada hewan.", "biasa"),
    "singa": ("Mungkin berkaitan dengan keberanian, kepemimpinan, atau menghadapi tantangan.", "biasa"),
    "macan": ("Bisa mencerminkan kekuatan, kewaspadaan, atau rasa kagum sekaligus takut.", "biasa"),
    "serigala": ("Mungkin menggambarkan naluri, kebersamaan kelompok, atau kebutuhan menjaga batas.", "biasa"),
    "rubah": ("Bisa berkaitan dengan kecerdikan, kehati-hatian, atau tokoh dalam cerita.", "biasa"),
    "beruang": ("Mungkin mencerminkan kekuatan, perlindungan, atau kebutuhan beristirahat.", "biasa"),
    "monyet": ("Bisa mengingatkan pada rasa ingin tahu, kelincahan, atau suasana bermain.", "biasa"),
    "rusa": ("Mungkin berkaitan dengan kelembutan, kewaspadaan, atau kepekaan terhadap lingkungan.", "biasa"),
    "gajah kecil": ("Bisa mencerminkan hal baru yang sedang tumbuh atau rasa ingin tahu tentang hewan.", "indah"),
    "kelinci": ("Mungkin berkaitan dengan kelembutan, kesigapan, atau kesenangan sederhana.", "indah"),
    "tikus": ("Bisa mencerminkan gangguan kecil, kecermatan, atau asosiasi pribadi terhadap hewan itu.", "biasa"),
    "kelelawar": ("Mungkin menggambarkan hal yang terasa asing, perubahan, atau rasa ingin tahu.", "biasa"),
    "kodok": ("Bisa berkaitan dengan perubahan, alam, atau kenangan tentang tempat tertentu.", "biasa"),
    "katak": ("Mungkin mengingatkan pada perubahan, kehidupan alam, atau pengalaman masa kecil.", "biasa"),
    "kura-kura": ("Bisa mencerminkan kesabaran, perlindungan diri, atau proses yang berjalan perlahan.", "biasa"),
    "buaya": ("Mungkin berkaitan dengan kewaspadaan atau kesan pribadi terhadap sesuatu yang berbahaya.", "biasa"),
    "kadal": ("Bisa menggambarkan penyesuaian diri, rasa ingin tahu, atau pengalaman dengan alam.", "biasa"),
    "cicak": ("Mungkin berkaitan dengan hal kecil yang menarik perhatian atau suasana rumah.", "biasa"),
    "penyu": ("Bisa mengingatkan pada kesabaran, perlindungan, laut, atau kepedulian lingkungan.", "biasa"),
    "ikan paus": ("Mungkin mencerminkan kekaguman, emosi yang luas, atau kepedulian pada laut.", "biasa"),
    "lumba-lumba": ("Bisa berkaitan dengan kecerdasan, kebersamaan, atau rasa senang.", "indah"),
    "hiu": ("Mungkin menggambarkan rasa waspada, tantangan, atau ketakutan yang terasa besar.", "biasa"),
    "gurita": ("Bisa mencerminkan banyak urusan sekaligus, kecerdikan, atau rasa ingin tahu.", "biasa"),
    "ubur-ubur": ("Mungkin berkaitan dengan kepekaan, batas pribadi, atau pemandangan laut.", "biasa"),
    "kepiting": ("Bisa menggambarkan perlindungan diri, kehati-hatian, atau pengalaman di pantai.", "biasa"),
    "udang": ("Mungkin mengingatkan pada makanan, kebersamaan, atau hal kecil yang kamu perhatikan.", "biasa"),
    "kupu-kupu": ("Bisa melambangkan perubahan, keindahan, atau sesuatu yang sedang berkembang.", "indah"),
    "lebah": ("Mungkin berkaitan dengan kerja sama, ketekunan, atau rasa khawatir akan sengatan.", "biasa"),
    "semut": ("Bisa mencerminkan kerja sama, ketekunan, atau banyaknya hal kecil yang perlu diurus.", "biasa"),
    "laba-laba": ("Mungkin menggambarkan kreativitas, kesabaran, atau rasa terjebak dalam situasi.", "biasa"),
    "nyamuk": ("Bisa berkaitan dengan gangguan kecil, rasa tidak nyaman, atau perhatian pada kesehatan.", "biasa"),
    "lalat": ("Mungkin mencerminkan sesuatu yang mengganggu atau suasana yang kurang nyaman.", "biasa"),
    "capung": ("Bisa mengingatkan pada perubahan, keluwesan, atau kenangan di dekat air.", "indah"),
    "burung hantu": ("Mungkin berkaitan dengan pengamatan, malam, pengetahuan, atau cerita budaya.", "biasa"),
    "merpati": ("Bisa melambangkan kedamaian, pesan, atau hubungan sosial yang kamu hargai.", "indah"),
    "elang": ("Mungkin mencerminkan kemandirian, sudut pandang luas, atau aspirasi.", "biasa"),
    "gagak": ("Bisa berkaitan dengan perubahan, rasa penasaran, atau gambaran dari cerita yang pernah kamu lihat.", "biasa"),
    "bebek": ("Mungkin mengingatkan pada kebersamaan, kehidupan sehari-hari, atau suasana santai.", "biasa"),
    "angsa": ("Bisa mencerminkan keanggunan, kebersamaan, atau kenangan tertentu.", "indah"),
    "burung merak": ("Mungkin berkaitan dengan kepercayaan diri, keindahan, atau keinginan menunjukkan kemampuan.", "biasa"),
    "ayam jago": ("Bisa mencerminkan keberanian, rutinitas pagi, atau dorongan untuk tampil.", "biasa"),
    "kambing": ("Mungkin mengingatkan pada ketekunan, kehidupan desa, atau pengalaman pribadi.", "biasa"),
    "domba": ("Bisa berkaitan dengan ketenangan, kebersamaan, atau mengikuti kelompok.", "biasa"),
    "kerbau": ("Mungkin mencerminkan kerja keras, kesabaran, atau ingatan tentang lingkungan tertentu.", "biasa"),
    "babi": ("Bisa berkaitan dengan pengalaman, makanan, budaya, atau perasaan pribadi terhadap hewan itu.", "biasa"),
    "hewan peliharaan": ("Mungkin mencerminkan kasih sayang, tanggung jawab, atau kerinduan pada hewan.", "indah"),
    "hewan liar": ("Bisa menggambarkan alam, kebebasan, rasa kagum, atau kehati-hatian.", "biasa"),
    "dinosaurus": ("Mungkin mencerminkan imajinasi, sejarah alam, atau sesuatu yang terasa sangat besar.", "biasa"),
    "naga": ("Bisa mewakili kekuatan, imajinasi, cerita budaya, atau tantangan yang terasa besar.", "biasa"),
    "unicorn": ("Mungkin menggambarkan imajinasi, keunikan, atau hal ajaib yang menyenangkan.", "indah"),

    # Alam, cuaca, dan unsur
    "sungai": ("Mungkin mencerminkan perubahan yang terus berjalan atau hubunganmu dengan perasaan.", "biasa"),
    "danau": ("Bisa menggambarkan ketenangan, perasaan yang tersimpan, atau kenangan tempat tertentu.", "biasa"),
    "air terjun": ("Mungkin berkaitan dengan pelepasan emosi, kekaguman, atau kebutuhan menyegarkan pikiran.", "indah"),
    "ombak": ("Bisa mencerminkan naik turun emosi, perubahan, atau pengalaman di sekitar laut.", "biasa"),
    "air jernih": ("Mungkin menggambarkan kejelasan, ketenangan, atau keinginan memahami perasaan.", "indah"),
    "air keruh": ("Bisa mencerminkan kebingungan, informasi yang belum jelas, atau perasaan campur aduk.", "biasa"),
    "hujan ringan": ("Mungkin memberi gambaran suasana tenang, jeda, atau pembaruan kecil.", "indah"),
    "salju": ("Bisa berkaitan dengan suasana hening, pengalaman baru, atau kenangan dari film dan cerita.", "biasa"),
    "es": ("Mungkin mencerminkan jarak emosional, suasana dingin, atau sesuatu yang terasa tertahan.", "biasa"),
    "kabut": ("Bisa menggambarkan ketidakpastian atau kebutuhan waktu untuk melihat keadaan lebih jelas.", "biasa"),
    "angin": ("Mungkin mencerminkan perubahan, kebebasan, atau sesuatu yang sulit dikendalikan.", "biasa"),
    "angin kencang": ("Bisa berkaitan dengan perubahan cepat atau keadaan yang terasa di luar kendali.", "biasa"),
    "badai": ("Mungkin menggambarkan tekanan atau emosi kuat yang sedang kamu hadapi.", "biasa"),
    "topan": ("Bisa mencerminkan kekacauan, perubahan besar, atau rasa kewalahan.", "biasa"),
    "puting beliung": ("Mungkin berkaitan dengan situasi mendadak yang membuatmu merasa kehilangan kendali.", "biasa"),
    "gempa bumi": ("Bisa menggambarkan perubahan mendasar atau rasa tidak stabil dalam suatu keadaan.", "biasa"),
    "tsunami": ("Mungkin mencerminkan perasaan yang terasa sangat besar atau informasi bencana yang kamu lihat.", "biasa"),
    "gunung meletus": ("Bisa berkaitan dengan emosi yang lama tertahan atau perubahan yang terasa kuat.", "biasa"),
    "longsor": ("Mungkin menggambarkan kekhawatiran tentang kestabilan atau masalah yang menumpuk.", "biasa"),
    "kekeringan": ("Bisa mencerminkan kelelahan, kekurangan dukungan, atau perhatian pada lingkungan.", "biasa"),
    "kebakaran hutan": ("Mungkin berkaitan dengan kerusakan, kepedulian terhadap alam, atau keadaan yang sulit dikendalikan.", "biasa"),
    "gerhana": ("Bisa membangkitkan rasa kagum, perubahan sudut pandang, atau pengalaman melihat langit.", "biasa"),
    "matahari terbit": ("Mungkin menggambarkan harapan, permulaan, atau rasa lega setelah melewati malam.", "indah"),
    "matahari terbenam": ("Bisa berkaitan dengan penutupan hari, refleksi, atau perubahan suasana.", "biasa"),
    "bulan purnama": ("Mungkin membangkitkan rasa kagum, suasana malam, atau kenangan tertentu.", "biasa"),
    "gerhana matahari": ("Bisa mencerminkan peristiwa langka, rasa ingin tahu, atau perubahan yang menarik perhatian.", "biasa"),
    "awan": ("Mungkin berkaitan dengan imajinasi, perubahan suasana, atau pikiran yang belum jelas.", "biasa"),
    "bintang jatuh": ("Bisa menggambarkan harapan, keinginan, atau rasa kagum pada alam semesta.", "indah"),
    "salju turun": ("Mungkin mencerminkan suasana baru, ketenangan, atau pengalaman yang terasa asing.", "biasa"),
    "pelangi": ("Bisa mengingatkan pada harapan dan keindahan setelah pengalaman yang sulit.", "indah"),
    "batu": ("Mungkin melambangkan keteguhan, hambatan, atau sesuatu yang terasa berat.", "biasa"),
    "pasir": ("Bisa berkaitan dengan waktu, perubahan, atau kenangan di pantai.", "biasa"),
    "tanah": ("Mungkin mencerminkan kestabilan, asal-usul, atau hubungan dengan lingkungan.", "biasa"),
    "lumpur": ("Bisa menggambarkan keadaan yang terasa rumit atau proses yang berjalan lambat.", "biasa"),
    "bunga mawar": ("Mungkin berkaitan dengan kasih sayang, keindahan, atau perhatian pada hubungan.", "indah"),
    "bunga matahari": ("Bisa mengingatkan pada kehangatan, keceriaan, atau harapan.", "indah"),
    "padi": ("Mungkin mencerminkan kesabaran, kerja bersama, atau hal yang tumbuh dari usaha.", "indah"),
    "rumput": ("Bisa berkaitan dengan suasana terbuka, keseharian, atau kebutuhan beristirahat.", "biasa"),
    "daun": ("Mungkin menggambarkan pertumbuhan, perubahan musim, atau hubungan dengan alam.", "biasa"),
    "daun kering": ("Bisa mengingatkan pada perubahan, akhir suatu tahap, atau kenangan lama.", "biasa"),
    "akar pohon": ("Mungkin berkaitan dengan asal-usul, keluarga, atau kebutuhan merasa berpijak.", "biasa"),

    # Tubuh, kesehatan, dan kebutuhan dasar
    "sakit": ("Mungkin muncul saat kamu memikirkan kesehatan, kelelahan, atau kebutuhan merawat diri.", "biasa"),
    "demam": ("Bisa berkaitan dengan rasa tidak nyaman, kelelahan, atau tubuh yang sedang butuh istirahat.", "biasa"),
    "sakit gigi": ("Mungkin mencerminkan rasa tidak nyaman, kecemasan, atau pengalaman tubuh yang nyata.", "biasa"),
    "gigi patah": ("Bisa menggambarkan rasa rentan, perubahan, atau kekhawatiran tentang penampilan.", "biasa"),
    "rambut rontok": ("Mungkin berkaitan dengan perubahan, rasa percaya diri, atau kekhawatiran sehari-hari.", "biasa"),
    "rambut panjang": ("Bisa mencerminkan identitas, perubahan diri, atau perhatian pada penampilan.", "biasa"),
    "potong rambut": ("Mungkin menggambarkan keinginan berubah, menyederhanakan sesuatu, atau memulai tahap baru.", "biasa"),
    "luka": ("Bisa mencerminkan pengalaman yang menyakitkan atau kebutuhan memberi waktu untuk pulih.", "biasa"),
    "sesak napas": ("Mungkin muncul dari rasa tertekan atau pengalaman tubuh saat tidur; perhatikan keadaan saat terjaga juga.", "biasa"),
    "tidak bisa bicara": ("Bisa menggambarkan kesulitan menyampaikan pendapat atau perasaan tidak didengar.", "biasa"),
    "muntah": ("Mungkin berkaitan dengan rasa tidak nyaman atau keinginan menjauh dari suatu pengalaman.", "biasa"),
    "batuk": ("Bisa muncul dari sensasi tubuh, gangguan tidur, atau kekhawatiran tentang kesehatan.", "biasa"),
    "pingsan": ("Mungkin menggambarkan kelelahan, kewalahan, atau kebutuhan beristirahat.", "biasa"),
    "berolahraga": ("Bisa mencerminkan energi, disiplin, kesehatan, atau keinginan mencapai tujuan.", "biasa"),
    "berlari maraton": ("Mungkin menggambarkan ketekunan, daya tahan, atau tujuan jangka panjang.", "indah"),
    "lapar": ("Bisa berkaitan dengan kebutuhan yang belum terpenuhi, baik secara fisik maupun emosional.", "biasa"),
    "haus": ("Mungkin mengingatkan pada kebutuhan dasar, pemulihan, atau sesuatu yang kamu rindukan.", "biasa"),
    "buang air": ("Bisa berkaitan dengan privasi, rasa lega, atau kebutuhan tubuh saat tidur.", "biasa"),
    "makan buah": ("Mungkin menggambarkan kesegaran, perawatan diri, atau kebiasaan yang menyenangkan.", "indah"),
    "makan roti": ("Bisa mengingatkan pada kebutuhan dasar, rutinitas, atau suasana rumah.", "biasa"),
    "makan kue": ("Mungkin berkaitan dengan perayaan kecil, kesenangan, atau kenangan tertentu.", "indah"),
    "minum air": ("Bisa mencerminkan kebutuhan untuk menyegarkan diri, menenangkan pikiran, atau merawat tubuh.", "biasa"),

    # Perasaan dan keadaan batin
    "bahagia": ("Mungkin mencerminkan rasa puas, kenangan menyenangkan, atau harapan yang sedang kamu miliki.", "indah"),
    "sedih": ("Bisa menjadi cara pikiran mengolah kehilangan, kecewa, rindu, atau kelelahan.", "biasa"),
    "takut": ("Mungkin berkaitan dengan kekhawatiran atau situasi yang terasa belum pasti.", "biasa"),
    "cemas": ("Bisa mencerminkan banyak pikiran, tekanan, atau kebutuhan untuk merasa lebih aman.", "biasa"),
    "panik": ("Mungkin menggambarkan rasa kewalahan atau kebutuhan menghadapi sesuatu secara bertahap.", "biasa"),
    "marah": ("Bisa menunjukkan batas yang terasa dilanggar atau emosi yang belum sempat dibicarakan.", "biasa"),
    "malu": ("Mungkin berkaitan dengan rasa takut dinilai atau pengalaman sosial yang masih dipikirkan.", "biasa"),
    "iri": ("Bisa membantu menyadari keinginan atau kebutuhan yang sedang kamu bandingkan dengan orang lain.", "biasa"),
    "rindu": ("Mungkin mencerminkan kenangan, kedekatan, atau seseorang yang ingin kamu temui.", "biasa"),
    "kesepian": ("Bisa menunjukkan kebutuhan akan hubungan, perhatian, atau waktu bersama orang yang dipercaya.", "biasa"),
    "lega": ("Mungkin menggambarkan berkurangnya tekanan atau selesainya hal yang membebani pikiran.", "indah"),
    "bingung": ("Bisa mencerminkan banyak pilihan atau informasi yang belum tersusun jelas.", "biasa"),
    "percaya diri": ("Mungkin menunjukkan kesiapan menggunakan kemampuan atau menyampaikan pendapat.", "indah"),
    "putus asa": ("Bisa mencerminkan kelelahan atau perasaan berat yang perlu mendapat dukungan.", "biasa"),
    "dikhianati": ("Mungkin berkaitan dengan kepercayaan, rasa kecewa, atau kekhawatiran dalam hubungan.", "biasa"),
    "ditolak": ("Bisa muncul dari takut tidak diterima atau pengalaman sosial yang masih terasa.", "biasa"),
    "diterima": ("Mungkin mencerminkan rasa aman, kebersamaan, atau harapan untuk dihargai.", "indah"),
    "dipuji": ("Bisa berkaitan dengan kebutuhan akan pengakuan atau kesadaran atas usaha sendiri.", "indah"),
    "dihina": ("Mungkin mencerminkan kekhawatiran dinilai atau pengalaman yang melukai perasaan.", "biasa"),
    "berdamai": ("Bisa menggambarkan keinginan menyelesaikan ketegangan atau menerima keadaan.", "indah"),

    # Peristiwa sosial, sejarah, dan kejadian besar
    "perang": ("Mungkin mencerminkan konflik, ketegangan, atau berita dan cerita yang baru kamu temui.", "biasa"),
    "pertempuran": ("Bisa menggambarkan perjuangan menghadapi masalah atau konflik yang terasa dekat.", "biasa"),
    "demonstrasi": ("Mungkin berkaitan dengan suara, keadilan, perubahan sosial, atau berita yang kamu ikuti.", "biasa"),
    "pemilu": ("Bisa mencerminkan pilihan, perubahan, tanggung jawab warga, atau percakapan tentang masyarakat.", "biasa"),
    "bendera": ("Mungkin berkaitan dengan identitas, kebersamaan, kebanggaan, atau peristiwa yang kamu ingat.", "biasa"),
    "upacara": ("Bisa menggambarkan aturan, tradisi, penghormatan, atau rasa menjadi bagian dari kelompok.", "biasa"),
    "festival": ("Mungkin mencerminkan kebersamaan, budaya, hiburan, atau harapan akan suasana meriah.", "indah"),
    "pesta": ("Bisa berkaitan dengan perayaan, hubungan sosial, atau kebutuhan untuk bersantai.", "indah"),
    "kecelakaan pesawat": ("Mungkin muncul dari rasa takut bepergian atau berita yang pernah kamu lihat, bukan ramalan.", "biasa"),
    "kebakaran rumah": ("Bisa mencerminkan kekhawatiran tentang keamanan, keluarga, atau perubahan mendadak.", "biasa"),
    "banjir besar": ("Mungkin menggambarkan perasaan kewalahan atau perhatian pada bencana yang terjadi.", "biasa"),
    "wabah": ("Bisa berkaitan dengan berita kesehatan, ketidakpastian, atau kebutuhan merasa aman.", "biasa"),
    "pandemi": ("Mungkin mengolah ingatan tentang perubahan besar, jarak sosial, atau berita kesehatan.", "biasa"),
    "evakuasi": ("Bisa mencerminkan upaya mencari keselamatan atau mengubah rencana saat keadaan berubah.", "biasa"),
    "kiamat": ("Mungkin menggambarkan ketakutan akan perubahan besar atau cerita yang membekas, bukan pertanda nyata.", "biasa"),
    "meteor": ("Bisa membangkitkan rasa kagum, ketidakpastian, atau bayangan dari berita dan fiksi.", "biasa"),
    "alien": ("Mungkin mencerminkan rasa ingin tahu tentang hal asing, imajinasi, atau perasaan berbeda.", "biasa"),
    "ufo": ("Bisa berkaitan dengan misteri, rasa ingin tahu, atau tontonan dan cerita yang baru kamu lihat.", "biasa"),
    "hantu": ("Mungkin menggambarkan rasa takut, kenangan, atau cerita budaya yang tertanam di pikiran.", "biasa"),
    "monster": ("Bisa mewakili masalah yang terasa besar atau ketakutan yang belum mudah dijelaskan.", "biasa"),
    "zombie": ("Mungkin berkaitan dengan kelelahan, rutinitas, atau cerita dan film yang pernah kamu tonton.", "biasa"),
    "sihir": ("Bisa mencerminkan imajinasi, keinginan mengubah keadaan, atau cerita budaya.", "biasa"),
    "mesin waktu": ("Mungkin menggambarkan keinginan meninjau masa lalu atau membayangkan kemungkinan masa depan.", "biasa"),
    "perjalanan waktu": ("Bisa berkaitan dengan kenangan, penyesalan, harapan, atau cerita fiksi ilmiah.", "biasa"),
    "kiamat zombie": ("Mungkin mencerminkan rasa kewalahan atau cerita menegangkan yang baru kamu lihat.", "biasa"),
    "memenangkan lomba": ("Bisa menggambarkan usaha, semangat, atau harapan agar kemampuanmu diakui.", "indah"),
    "kalah lomba": ("Mungkin berkaitan dengan persaingan, kekecewaan, atau tekanan untuk selalu berhasil.", "biasa"),
    "bertemu tokoh sejarah": ("Bisa mencerminkan minat pada sejarah, nilai tertentu, atau materi yang sedang dipelajari.", "biasa"),
    "berada di masa lalu": ("Mungkin membawa kenangan atau pertanyaan tentang bagaimana pengalaman lama memengaruhi dirimu.", "biasa"),
    "berada di masa depan": ("Bisa menggambarkan rencana, harapan, atau ketidakpastian tentang perubahan.", "biasa"),
})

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
