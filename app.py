"""Halaman utama: Konsultasi diagnosa. Jalankan: streamlit run app.py"""
from datetime import datetime

import pandas as pd
import streamlit as st

import kb

st.set_page_config(page_title="Pakar Laptop", page_icon="💻", layout="wide")

if "riwayat" not in st.session_state:
    st.session_state["riwayat"] = []


def reset_pilihan():
    for g in kb.GEJALA:
        st.session_state[f"g_{g}"] = False


st.title("💻 Sistem Pakar Diagnosa Kerusakan Hardware Laptop")
st.caption("Metode inferensi: Forward Chaining (runut maju) | Kategori masalah: Diagnosis")
st.info("Pilih gejala yang dialami laptop Anda, lalu tekan **Diagnosa**. "
        "Hasil merupakan diagnosa awal dan tidak menggantikan pemeriksaan teknisi.")

st.subheader("1. Pilih gejala")
kolom = st.columns(2)
for i, (nama_kat, kode_list) in enumerate(kb.KATEGORI.items()):
    with kolom[i % 2]:
        with st.expander(nama_kat, expanded=True):
            for g in kode_list:
                st.checkbox(f"{g} - {kb.GEJALA[g]}", key=f"g_{g}")

dipilih = [g for g in kb.GEJALA if st.session_state.get(f"g_{g}", False)]
st.write(f"Gejala dipilih: **{len(dipilih)}**")

tombol1, tombol2, _ = st.columns([1, 1, 4])
proses = tombol1.button("🔍 Diagnosa", type="primary")
tombol2.button("♻️ Reset", on_click=reset_pilihan)

if proses:
    if not dipilih:
        st.warning("Pilih minimal satu gejala terlebih dahulu.")
    else:
        hasil, jejak = kb.diagnosa(dipilih)
        st.subheader("2. Hasil diagnosa")
        if hasil:
            for k in hasil:
                st.success(f"**{kb.KERUSAKAN[k]}** ({k})")
                st.write(f"**Saran penanganan:** {kb.SOLUSI[k]}")
        else:
            st.error("Belum dapat disimpulkan. Gejala yang dipilih belum memenuhi "
                     "seluruh premis satu kaidah. Lengkapi gejala atau hubungi teknisi.")

        st.subheader("3. Jejak inferensi (forward chaining)")
        if jejak:
            st.dataframe(pd.DataFrame([{
                "Rule": r, "Premis": " AND ".join(p), "Konklusi": c.replace("SOL:", "Solusi ")
            } for r, p, c in jejak]), hide_index=True)
        else:
            st.write("Tidak ada kaidah yang terpenuhi.")

        st.session_state["riwayat"].append({
            "Waktu": datetime.now().strftime("%H:%M:%S"),
            "Gejala": ", ".join(dipilih),
            "Hasil": ", ".join(kb.KERUSAKAN[k] for k in hasil) or "Belum disimpulkan",
        })
