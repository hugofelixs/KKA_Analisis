# 📊 Analisis Performa Penjualan E-commerce

## 👥 Tugas Kelompok

Praktikum ini dilakukan secara berkelompok untuk menganalisis performa penjualan berdasarkan dataset e-commerce menggunakan Python.

---

## ❓ Business Question

Beberapa pertanyaan yang ingin dijawab dalam analisis ini:

* Produk apa yang termasuk *underperformer* (harga tinggi tapi jarang terjual)?
* Siapa pelanggan terbaik berdasarkan perilaku pembelian (RFM Analysis)?
* Kategori produk mana yang paling efisien dalam penggunaan anggaran iklan?
* Apakah peningkatan anggaran iklan berpengaruh terhadap total penjualan?

---

## 🧹 Data Wrangling

Tahapan pembersihan data yang dilakukan:

* Menghapus data yang memiliki nilai kosong (*missing values*)
* Menghapus data dengan harga tidak valid (Price_Per_Unit ≤ 0)
* Mengubah format kolom `Order_Date` menjadi tipe datetime
* Menyiapkan data untuk analisis lanjutan

---

## 📈 Analisis & Visualisasi

### 1. Identifikasi Produk Underperformer

* Produk dengan harga di atas rata-rata namun memiliki jumlah penjualan rendah
* Visualisasi menggunakan **Scatter Plot**
* Sumbu X: Price_Per_Unit
* Sumbu Y: Quantity

**Insight:**

* Terdapat beberapa produk dengan harga tinggi tetapi jumlah penjualan rendah
* Hal ini menunjukkan bahwa harga dapat menjadi faktor penghambat penjualan

---

### 2. Segmentasi Pelanggan (RFM Analysis)

* **Recency**: Jarak waktu sejak transaksi terakhir
* **Frequency**: Jumlah transaksi pelanggan
* **Monetary**: Total pembelian pelanggan

**Insight:**

* Pelanggan dengan nilai Frequency dan Monetary tinggi merupakan pelanggan loyal
* Pelanggan dengan Recency rendah (baru transaksi) lebih berpotensi untuk dipertahankan

---

### 3. Analisis Kontribusi Kategori

* Menghitung efisiensi kategori berdasarkan:

  > Total_Sales / Ad_Budget
* Visualisasi menggunakan **Bar Chart Horizontal**

**Insight:**

* Terdapat kategori dengan biaya iklan tinggi namun penjualan rendah
* Kategori tersebut kurang efisien dan perlu evaluasi strategi pemasaran

---

### 4. Uji Hipotesis Pengaruh Iklan

* Membandingkan rata-rata penjualan antara:

  * Iklan tinggi (di atas median)
  * Iklan rendah (di bawah median)

**Insight:**

* Perbedaan rata-rata penjualan menunjukkan bahwa peningkatan iklan tidak selalu memberikan hasil signifikan
* Efektivitas iklan perlu dikaji lebih dalam

---

### 5. Heatmap Korelasi

* Menampilkan hubungan antar variabel numerik

**Insight:**

* Beberapa variabel memiliki korelasi positif
* Namun tidak semua variabel memiliki hubungan kuat

---

## 🤖 Model Prediksi (Regresi Linear)

Digunakan untuk melihat pengaruh `Ad_Budget` terhadap `Total_Sales`

**Hasil:**

* Koefisien menunjukkan arah pengaruh iklan terhadap penjualan
* Nilai R² menunjukkan seberapa baik model menjelaskan data

---

## 💡 Recommendation

Berdasarkan analisis yang dilakukan:

* Menyesuaikan harga pada produk yang kurang laku
* Mengalokasikan anggaran iklan ke kategori yang lebih efisien
* Memberikan promo atau loyalty program kepada pelanggan potensial
* Mengevaluasi strategi iklan agar lebih tepat sasaran

---

## 🖼️ Output Visualisasi

Berikut beberapa visualisasi yang dihasilkan:

* Scatter Plot (Harga vs Quantity)
* Bar Chart Efisiensi Kategori
* Heatmap Korelasi
* Grafik Perbandingan Iklan
* Scatter Plot RFM

*(Tambahkan screenshot hasil grafik di sini)*

---

## 📂 Dataset

Dataset yang digunakan:

* `data_praktikum_analisis.csv`

---

## 🛠️ Tools & Library

* Python
* Pandas
* Matplotlib
* Seaborn
* Scikit-learn

---

## 🚀 Cara Menjalankan

1. Install library:

```
pip install pandas matplotlib seaborn scikit-learn
```

2. Jalankan program:

```
python analisisPenjualan.py
```

---

## 🔗 Repository

Link repository GitHub dikumpulkan melalui Google Classroom sesuai instruksi.

---

## 🖼️ Output Visualisasi

### Figure 1
![Bar](images/Figure_1.png)

### Figure 2
![Bar](images/Figure_2.png)

### Figure 3
![Bar](images/Figure_3.png)

### Figure 4
![Bar](images/Figure_4.png)

### Figure 5
![Bar](images/Figure_5.png)