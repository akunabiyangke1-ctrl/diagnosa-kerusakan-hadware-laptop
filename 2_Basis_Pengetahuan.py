"""Menampilkan seluruh data basis pengetahuan."""
import streamlit as st

import kb

st.set_page_config(page_title="Basis Pengetahuan", page_icon="📚", layout="wide")
st.title("📚 Basis Pengetahuan")

tab1, tab2, tab3, tab4 = st.tabs(["Gejala", "Kerusakan & Solusi", "Kaidah Diagnosa", "Kaidah Solusi"])

with tab1:
    df = kb.df_gejala()
    kat = st.multiselect("Filter kategori", sorted(df["Kategori"].unique()))
    if kat:
        df = df[df["Kategori"].isin(kat)]
    st.dataframe(df, hide_index=True)
    st.caption(f"{len(df)} gejala")

with tab2:
    st.dataframe(kb.df_kerusakan(), hide_index=True)

with tab3:
    st.write("Bentuk: `IF gejala AND gejala AND gejala THEN kerusakan`")
    st.dataframe(kb.df_rule_diagnosa(), hide_index=True)

with tab4:
    st.write("Aturan berantai: kerusakan hasil diagnosa memicu saran penanganan.")
    st.dataframe(kb.df_rule_solusi(), hide_index=True)
