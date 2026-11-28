import pandas as pd
import streamlit as st
import csv
import os
from datetime import datetime

NAMA_FILE = "Hasil_Tes_MBTI_Murid.csv"

def siapkan_database():
    if not os.path.exists(NAMA_FILE):
        with open(NAMA_FILE, mode="w", newline="", encoding="utf-8") as file:
            penulis = csv.writer(file)
            penulis.writerow(["Waktu Tes", "Nama Siswa", "Kelas", "Hasil MBTI"])

def simpan_hasil_siswa(nama, kelas, hasil_mbti):
    siapkan_database()
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(NAMA_FILE, mode="a", newline="", encoding="utf-8") as file:
        penulis = csv.writer(file)
        penulis.writerow([waktu_sekarang, nama, kelas, hasil_mbti])

def hitung_hasil_mbti(skor_akhir):
    hasil = ""
    
    if skor_akhir["E"] >= skor_akhir["I"]:
        hasil += "E"
    else:
        hasil += "I"
        
    if skor_akhir["S"] >= skor_akhir["N"]:
        hasil += "S"
    else:
        hasil += "N"
        
    if skor_akhir["T"] >= skor_akhir["F"]:
        hasil += "T"
    else:
        hasil += "F"
        
    if skor_akhir["J"] >= skor_akhir["P"]:
        hasil += "J"
    else:
        hasil += "P"
        
    return hasil

daftar_pertanyaan = [
    {
        "teks": "1. Apakah kamu merasa lebih berenergi setelah berkumpul dengan banyak orang?",
        "jika_ya": "E",
        "jika_tidak": "I"
    },
    {
        "teks": "2. Apakah kamu lebih suka menghabiskan waktu luang sendirian untuk mengisi energi?",
        "jika_ya": "I",
        "jika_tidak": "E"
    },
    {
        "teks": "3. Dalam kerja kelompok, apakah kamu lebih suka langsung berbicara menyampaikan ide?",
        "jika_ya": "E",
        "jika_tidak": "I"
    },
    {
        "teks": "4. Apakah kamu cenderung berpikir dalam hati terlebih dahulu sebelum mengutarakan pendapat?",
        "jika_ya": "I",
        "jika_tidak": "E"
    },
    {
        "teks": "5. Apakah kamu lebih suka fokus pada fakta yang ada saat ini daripada berimajinasi tentang masa yang akan datang?",
        "jika_ya": "S",
        "jika_tidak": "N"
    },
    {
        "teks": "6. Apakah kamu sering mencari makna tersembunyi atau pola dari masa yang akan datang dari suatu kejadian?",
        "jika_ya": "N",
        "jika_tidak": "S"
    },
    {
        "teks": "7. Apakah kamu lebih nyaman belajar dengan contoh soal yang pasti daripada penjelasan teori yang masih mengawang-awang?",
        "jika_ya": "S",
        "jika_tidak": "N"
    },
    {
        "teks": "8. Apakah kamu lebih suka mencoba cara-cara baru yang kreatif daripada cara lama yang sudah biasa?",
        "jika_ya": "N",
        "jika_tidak": "S"
    },
    {
        "teks": "9. Saat mengambil keputusan, apakah kamu lebih mengutamakan logika daripada perasaan orang lain?",
        "jika_ya": "T",
        "jika_tidak": "F"
    },
    {
        "teks": "10. Apakah kamu sering mempertimbangkan perasaan orang lain sebelum menolak permintaan mereka?",
        "jika_ya": "F",
        "jika_tidak": "T"
    },
    {
        "teks": "11. Apakah kamu lebih mengutamakan bersikap adil dan jujur walaupun hal itu bisa memicu perdebatan?",
        "jika_ya": "T",
        "jika_tidak": "F"
    },
    {
        "teks": "12. Apakah kamu lebih mudah diyakinkan oleh cerita yang menyentuh hati daripada argumen yang logis?",
        "jika_ya": "F",
        "jika_tidak": "T"
    },
    {
        "teks": "13. Apakah kamu lebih suka membuat rencana harian yang terjadwal dengan rapi?",
        "jika_ya": "J",
        "jika_tidak": "P"
    },
    {
        "teks": "14. Apakah kamu merasa lebih nyaman bertindak secara mendadak sesuai situasi?",
        "jika_ya": "P",
        "jika_tidak": "J"
    },
    {
        "teks": "15. Apakah kamu selalu berusaha menyelesaikan tugas sekolah jauh-jauh hari sebelum tenggat waktu?",
        "jika_ya": "J",
        "jika_tidak": "P"
    },
    {
        "teks": "16. Apakah kamu merasa lebih termotivasi bekerja ketika mendekati deadline?",
        "jika_ya": "P",
        "jika_tidak": "J"
    }
]

st.set_page_config(page_title="PersonaType App")
st.sidebar.title("Menu Utama")
menu = st.sidebar.radio("Pilih Halaman:", ["Tes MBTI", "Riwayat Tes"])

if menu == "Tes MBTI":
    st.title("PersonaType App")
    st.write("Welcome! Isi kolom dibawah ini kemudian jawab 16 pertanyaan di bawah untuk mengetahui tipe MBTI kamu.")

    st.subheader("1. Informasi Siswa")
    nama_siswa = st.text_input("Nama Lengkap (contoh: Ahmad Zainuddin):")
    kelas_siswa = st.text_input("Kelas (contoh: XII TKJ 2):")

    st.divider()

    st.subheader("2. Pertanyaan Kuis")
    jawaban_siswa = {}

    for index, soal in enumerate(daftar_pertanyaan):
        pilihan = st.radio(
            soal["teks"],
            options=["Ya", "Tidak"],
            index=None,
            key=f"soal_{index}"
        )
        jawaban_siswa[index] = pilihan
        
    st.divider()

    if st.button("Lihat Hasil MBTI", type="primary"):
        if not nama_siswa or not kelas_siswa:
            st.warning("Isi Nama Lengkap dan Kelas kamu terlebih dahulu!")
        elif None in jawaban_siswa.values():
            st.warning("Jawab semua pertanyaan kuis sebelum kamu melihat hasil!")
        else:
            skor = {
                "E": 0, "I": 0,  
                "S": 0, "N": 0,  
                "T": 0, "F": 0,  
                "J": 0, "P": 0   
            }
        
            for index, soal in enumerate(daftar_pertanyaan):
                if jawaban_siswa[index] == "Ya":
                    huruf_jika = soal["jika_ya"]
                    skor[huruf_jika] += 1
                else:
                    huruf_jika = soal["jika_tidak"]
                    skor[huruf_jika] += 1
        
            hasil_mbti = hitung_hasil_mbti(skor)
            simpan_hasil_siswa(nama_siswa, kelas_siswa, hasil_mbti)
        
            st.success(f"Tipe kepribadian MBTI kamu adalah: **{hasil_mbti}**")
            st.balloons()

elif menu == "Riwayat Tes":
    st.title("Riwayat Tes MBTI Siswa")
    st.write("Halaman ini dikhususkan untuk Guru BK melihat hasil tes MBTI siswa.")
    
    password = st.text_input("Masukkan Password:", type="password")
    
    if password == "gurubksmeksa":
        st.success("Login Berhasil!")
        
        if os.path.exists(NAMA_FILE):
            data_siswa = pd.read_csv(NAMA_FILE)
            st.write(data_siswa.to_html(index=False), unsafe_allow_html=True)
            
            csv_download = data_siswa.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Unduh Riwayat Tes (CSV)",
                data=csv_download,
                file_name="Riwayat_Tes_MBTI_Siswa.csv",
                mime="text"
            )
        else:
            st.info("Belum ada siswa yang mengisi pertanyaan kuis MBTI.")
    elif password != "":
        st.error("Password anda salah! Coba lagi.")
