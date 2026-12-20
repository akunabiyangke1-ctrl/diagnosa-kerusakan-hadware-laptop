"""Menjalankan kasus uji Bab 5 secara langsung dan membandingkan dengan hasil yang diharapkan."""
import pandas as pd
import streamlit as st

import kb

st.set_page_config(page_title="Uji Coba", page_icon="🧪", layout="wide")
st.title("🧪 Uji Coba Sistem")
st.write("Setiap kasus uji dijalankan ke mesin forward chaining, lalu hasilnya dibandingkan "
         "dengan hasil yang diharapkan.")

baris = []
for uid, gejala, harapan in kb.KASUS_UJI:
    hasil, jejak = kb.diagnosa(gejala)
    baris.append({
        "No": uid,
        "Gejala": ", ".join(gejala),
        "Rule dieksekusi": ", ".join(r for r, _, _ in jejak) or "-",
        "Hasil sistem": ", ".join(kb.KERUSAKAN[k] for k in hasil) or "Belum dapat disimpulkan",
        "Sesuai harapan": "Ya" if hasil == sorted(harapan) else "Tidak",
    })
df = pd.DataFrame(baris)
st.dataframe(df, hide_index=True)

sesuai = int((df["Sesuai harapan"] == "Ya").sum())
st.metric("Kasus uji sesuai harapan", f"{sesuai} / {len(df)}")
st.caption("Kasus uji ini menguji kesesuaian mesin inferensi dengan rancangan kaidah. "
           "Akurasi terhadap pakar perlu diuji terpisah dengan data kasus nyata.")
