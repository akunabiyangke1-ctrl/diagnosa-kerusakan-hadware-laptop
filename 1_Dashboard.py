"""Dashboard ringkasan basis pengetahuan dan riwayat konsultasi."""
import pandas as pd
import streamlit as st

import kb

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
st.title("📊 Dashboard Sistem Pakar")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Jumlah gejala", len(kb.GEJALA))
c2.metric("Jumlah kerusakan", len(kb.KERUSAKAN))
c3.metric("Kaidah diagnosa", len(kb.RULES))
c4.metric("Kaidah solusi", len(kb.SOLUSI))

st.divider()
kiri, kanan = st.columns(2)

with kiri:
    st.subheader("Gejala per kategori")
    per_kat = pd.Series({k: len(v) for k, v in kb.KATEGORI.items()}, name="Jumlah gejala")
    st.bar_chart(per_kat)

with kanan:
    st.subheader("Gejala yang dipakai bersama banyak rule")
    d = kb.df_gejala().sort_values("Dipakai di rule", ascending=False)
    d = d[d["Dipakai di rule"] > 1]
    st.dataframe(d[["Kode", "Gejala", "Dipakai di rule"]], hide_index=True)
    st.caption("Gejala ini ada pada lebih dari satu kerusakan, sehingga perlu gejala "
               "pembeda untuk menentukan hasil akhir.")

st.divider()
st.subheader("Riwayat konsultasi (sesi ini)")
riwayat = st.session_state.get("riwayat", [])
if riwayat:
    df = pd.DataFrame(riwayat)
    st.dataframe(df, hide_index=True)
    st.subheader("Jumlah hasil diagnosa")
    st.bar_chart(df["Hasil"].value_counts())
else:
    st.write("Belum ada konsultasi. Buka halaman utama untuk mencoba diagnosa.")
