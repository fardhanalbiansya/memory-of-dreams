# Memory of Dreams

## Apa itu Memory of Dreams?

Memory of Dreams adalah website jurnal mimpi. Kamu bisa mencatat cerita mimpi beserta tanggalnya, menyimpan catatan untuk dibaca kembali, lalu mencari atau mengelolanya dari satu tempat.

Website ini juga menyediakan ruang tafsir yang mencocokkan kata kunci dalam cerita dengan asosiasi simbol. Tafsir tersebut adalah referensi dari aplikasi, bukan penjelasan pasti atau ramalan tentang masa depan.

Memory of Dreams merupakan proyek akhir mata kuliah **Dasar Pemrograman** yang dikembangkan dari proyek original berbasis Python dengan fokus pada pencatatan dan penafsiran mimpi. Proyek original tersebut menjadi fondasi pengembangan aplikasi menjadi website dengan antarmuka berbasis web dan fitur pengelolaan jurnal yang lebih lengkap. 

Repositori proyek original dapat dilihat di [memory-of-dreams-original](https://github.com/fardhanalbiansya/memory-of-dreams-original).

## Tujuan

Website ini dibuat agar cerita mimpi lebih mudah dicatat sebelum terlupa dan dapat dikenang kembali kapan saja. Catatan juga bisa menjadi bahan untuk mengenali hal-hal yang terasa penting bagimu.

## Fitur yang bisa digunakan

- Menambahkan catatan dengan nama, tanggal mimpi, dan cerita.
- Mencari catatan berdasarkan nama atau isi cerita.
- Membaca, mengubah, dan menghapus catatan yang sudah tersimpan.
- Melihat asosiasi tafsir berdasarkan kata kunci dalam cerita.
- Mengunduh jurnal sebagai file cadangan JSON dan memulihkannya dari file tersebut.
- Mengganti tampilan terang atau gelap.
- Melihat pengenalan singkat fitur melalui tombol **Cara kerja**.

## Cara menggunakan website

1. Buka website mengikuti langkah pada bagian [Cara membuka website](#cara-membuka-website).
2. Pilih **Tulis mimpi** atau gulir ke bagian jurnal.
3. Isi nama, tanggal mimpi, dan ceritanya, lalu pilih **Simpan ke jurnal**.
4. Gunakan kolom pencarian untuk menemukan cerita atau nama. Dari catatan yang tersedia, kamu bisa membaca, mengubah, menghapus, atau memilih **Tafsir**.
5. Untuk membuat cadangan, pilih **Unduh salinan jurnal**. Untuk memulihkan jurnal, pilih **Pulihkan jurnal dari file** dan pilih file JSON hasil ekspor Memory of Dreams.

> Mengimpor file akan menggantikan jurnal yang saat itu tersimpan di server aplikasi. Ekspor jurnal terlebih dahulu jika ingin menyimpan salinannya.

## Informasi proyek

| Bagian | Teknologi | Peran |
| --- | --- | --- |
| Front end | HTML, CSS, JavaScript | Menampilkan halaman, formulir jurnal, pencarian, pilihan tema, dan interaksi website di browser. |
| Back end | Python dengan Flask | Menyajikan halaman dan mengelola catatan serta permintaan dari website. |
| API | Endpoint HTTP internal Flask | Menghubungkan front end dengan server untuk membaca, menyimpan, mengubah, menghapus, mengimpor jurnal, dan meminta hasil tafsir. API ini bagian dari aplikasi; website tidak memakai layanan API tafsir eksternal. |
| Penyimpanan | File `dreams.json` | Menyimpan jurnal di folder proyek pada komputer yang menjalankan server. File dibuat saat jurnal pertama kali disimpan atau data lama dimigrasikan. |
| Tafsir mimpi | Kamus kata kunci di `memory of dreams.py` | Mencocokkan kata dalam cerita dengan asosiasi yang tersedia. Hasilnya tidak menentukan makna mimpi secara universal. |

API internal yang digunakan antara lain `GET /api/dreams` untuk membaca jurnal, `POST /api/dreams` untuk menyimpan catatan, `PUT` dan `DELETE /api/dreams/<id>` untuk mengubah atau menghapus catatan, serta `POST /api/dreams/import` dan `POST /api/meaning` untuk impor jurnal dan meminta tafsir.

Secara bawaan, server hanya dibuka di komputer yang menjalankan server. Catatan jurnal disimpan di komputer tersebut, bukan otomatis di layanan cloud. Jika folder proyek dipindah atau jurnal ingin dipindahkan, gunakan fitur ekspor dan impor.

## Cara membuka website

Langkah berikut untuk Windows:

1. Pasang Python 3 jika belum tersedia.
2. Buka PowerShell di folder proyek **Memory of Dreams**.
3. Pasang Flask dan dependensi proyek:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Jalankan server:

   ```powershell
   python "memory of dreams.py"
   ```

5. Saat server berjalan, buka http://127.0.0.1:5000 di browser.

Biarkan jendela PowerShell tetap terbuka selama menggunakan website. Untuk menghentikan server, tekan `Ctrl+C` di jendela tersebut. Jangan membuka `index.html` langsung dari File Explorer karena fitur jurnal perlu terhubung ke server Flask.

Jika folder proyek berisi jurnal lama di `dreams.txt` dan belum memiliki `dreams.json`, aplikasi akan mencoba mengimpor catatan tersebut ke format JSON saat server pertama kali dijalankan.
