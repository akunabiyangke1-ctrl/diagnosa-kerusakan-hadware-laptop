"""Basis pengetahuan + mesin inferensi forward chaining (dipakai semua halaman)."""
import pandas as pd

GEJALA = {
"G01":"Laptop tidak menyala sama sekali (tanpa lampu indikator)",
"G02":"Lampu indikator pada charger/adaptor tidak menyala",
"G03":"Laptop hanya menyala jika charger terpasang",
"G04":"Baterai cepat habis",
"G05":"Terdengar bunyi beep berulang saat dinyalakan",
"G06":"Layar laptop hitam/blank tetapi kipas berputar",
"G07":"Sering muncul blue screen",
"G08":"Laptop restart sendiri",
"G09":"Proses booting sangat lambat",
"G10":"Terdengar bunyi klik/ketukan dari hard disk",
"G11":"Muncul pesan 'No bootable device' atau 'Operating system not found'",
"G12":"File sering corrupt atau komputer hang saat membuka file",
"G13":"Bodi laptop sangat panas",
"G14":"Kipas berisik dan berputar kencang terus-menerus",
"G15":"Laptop mati sendiri saat dipakai berat (game/rendering)",
"G16":"Layar bergaris atau berkedip",
"G17":"Layar retak atau muncul bercak hitam",
"G18":"Tampilan normal pada monitor eksternal, tetapi layar laptop bermasalah",
"G19":"Beberapa tombol keyboard tidak merespon",
"G20":"Keyboard mengetik sendiri",
"G21":"Muncul gambar pecah-pecah/artefak warna saat tampilan grafis",
"G22":"Kipas tidak berputar",
"G23":"Baterai tampak menggembung",
"G24":"Persentase baterai naik/turun drastis",
"G25":"Laptop tidak mengisi daya meskipun charger terpasang",
"G26":"Keyboard pernah terkena cairan",
"G27":"Masalah tetap muncul setelah driver diinstal ulang",
"G28":"Charger dan baterai sudah dites normal, tetapi laptop tetap mati",
"G29":"Tercium bau gosong dari bodi laptop",
}
KERUSAKAN = {
"K01":"RAM rusak","K02":"Hard disk rusak","K03":"Baterai rusak","K04":"Charger/adaptor rusak",
"K05":"Overheating (thermal paste kering/kipas berdebu)","K06":"Kipas pendingin mati",
"K07":"Layar LCD rusak","K08":"Keyboard rusak","K09":"VGA/GPU rusak","K10":"Motherboard rusak",
}
# Level 1: gejala -> kerusakan
RULES = [
("R01",["G05","G06","G07"],"K01"),
("R02",["G09","G10","G11"],"K02"),
("R03",["G03","G04","G24"],"K03"),
("R04",["G01","G02","G25"],"K04"),
("R05",["G13","G14","G15"],"K05"),
("R06",["G13","G15","G22"],"K06"),
("R07",["G06","G16","G18"],"K07"),
("R08",["G19","G20","G26"],"K08"),
("R09",["G16","G21","G27"],"K09"),
("R10",["G01","G28","G29"],"K10"),
]
# Level 2: kerusakan -> solusi (aturan berantai)
SOLUSI = {
"K01":"Bersihkan kontak RAM dengan penghapus karet, pasang ulang; jika tetap, ganti modul RAM.",
"K02":"Backup data segera, cek kesehatan disk, ganti hard disk/SSD dan instal ulang OS.",
"K03":"Ganti baterai dengan tipe yang sesuai; jika menggembung, hentikan pemakaian baterai.",
"K04":"Coba charger lain dengan spesifikasi sama; ganti adaptor atau kabelnya.",
"K05":"Bersihkan debu pada kipas/heatsink dan ganti thermal paste.",
"K06":"Ganti unit kipas pendingin sebelum dipakai kembali untuk kerja berat.",
"K07":"Ganti panel LCD atau kabel fleksibel layar di service center.",
"K08":"Bersihkan keyboard; jika terkena cairan, bawa ke teknisi, ganti keyboard.",
"K09":"Update/reinstall driver terbaru; jika tetap, reflow/ganti chip VGA di teknisi.",
"K10":"Bawa ke teknisi untuk pengecekan jalur daya dan IC pada motherboard.",
}

# Pengelompokan gejala untuk tampilan (tidak memengaruhi inferensi)
KATEGORI = {
    "Daya & Baterai": ["G01", "G02", "G03", "G04", "G23", "G24", "G25", "G28"],
    "Tampilan & Grafis": ["G06", "G16", "G17", "G18", "G21", "G27"],
    "Memori & Penyimpanan": ["G05", "G07", "G09", "G10", "G11", "G12"],
    "Suhu, Kipas & Sistem": ["G08", "G13", "G14", "G15", "G22", "G29"],
    "Keyboard": ["G19", "G20", "G26"],
}

# Kasus uji (Bab 5 laporan): (id, gejala, kerusakan yang diharapkan)
KASUS_UJI = [
    ("U1", ["G05", "G06", "G07", "G08"], ["K01"]),
    ("U2", ["G09", "G10", "G11", "G12"], ["K02"]),
    ("U3", ["G13", "G14", "G15", "G08"], ["K05"]),
    ("U4", ["G06", "G16", "G18", "G17"], ["K07"]),
    ("U5", ["G01", "G02", "G25"], ["K04"]),
    ("U6", ["G13", "G15"], []),
    ("U7", ["G01", "G02", "G28", "G29"], ["K10"]),
]


def forward_chaining(fakta):
    """Runut maju. Return (working_memory, jejak[(rule, premis, konklusi)])."""
    wm = set(fakta)
    kaidah = list(RULES) + [("S" + k[1:], [k], "SOL:" + k) for k in SOLUSI]
    terpakai, jejak, berubah = set(), [], True
    while berubah:
        berubah = False
        for rid, premis, konklusi in kaidah:
            if rid not in terpakai and all(p in wm for p in premis):
                wm.add(konklusi)
                terpakai.add(rid)
                jejak.append((rid, premis, konklusi))
                berubah = True
    return wm, jejak


def diagnosa(fakta):
    """Return daftar kode kerusakan yang tersimpulkan + jejak inferensi."""
    wm, jejak = forward_chaining(fakta)
    hasil = sorted(k for k in wm if k in KERUSAKAN)
    return hasil, jejak


def df_gejala():
    kat = {g: k for k, gs in KATEGORI.items() for g in gs}
    pakai = {g: sum(g in p for _, p, _ in RULES) for g in GEJALA}
    return pd.DataFrame([{"Kode": g, "Gejala": n, "Kategori": kat[g],
                          "Dipakai di rule": pakai[g]} for g, n in GEJALA.items()])


def df_kerusakan():
    return pd.DataFrame([{"Kode": k, "Kerusakan": n, "Solusi": SOLUSI[k]}
                         for k, n in KERUSAKAN.items()])


def df_rule_diagnosa():
    return pd.DataFrame([{
        "Rule": r,
        "IF": " AND ".join(p),
        "Detail gejala": "; ".join(f"{g}: {GEJALA[g]}" for g in p),
        "THEN": f"{c} - {KERUSAKAN[c]}"} for r, p, c in RULES])


def df_rule_solusi():
    return pd.DataFrame([{"Rule": "S" + k[1:], "IF": f"{k} ({n})", "THEN": SOLUSI[k]}
                         for k, n in KERUSAKAN.items()])
