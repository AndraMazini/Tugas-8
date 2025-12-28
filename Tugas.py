import pandas as pd

data = {
    'Nama': ['John', 'Jane', 'Bob', 'Alice'],
    'Usia': [25, 35, 30, 28],
    'Gaji': [50000, 60000, 70000, 55000]
}

df = pd.DataFrame(data)

# Simpan gaji awal untuk ringkasan
df['Gaji_Awal'] = df['Gaji']

# ===============================
# Pertanyaan 1
# Kenaikan gaji 5% untuk semua
# ===============================
kenaikan_5_persen = lambda gaji: gaji * 1.05

for i in range(len(df)):
    df.loc[i, 'Gaji'] = kenaikan_5_persen(df.loc[i, 'Gaji'])

print("DataFrame setelah kenaikan gaji 5%:")
print(df)

print("\nRingkasan perubahan 5%:")
for i in range(len(df)):
    selisih = df.loc[i, 'Gaji'] - df.loc[i, 'Gaji_Awal']
    print(f"{df.loc[i, 'Nama']} naik sebesar {selisih:.0f}")

# ===============================
# Pertanyaan 3
# Tambahan 2% untuk usia > 30
# ===============================
kenaikan_2_persen = lambda gaji: gaji * 1.02

for i in range(len(df)):
    if df.loc[i, 'Usia'] > 30:
        df.loc[i, 'Gaji'] = kenaikan_2_persen(df.loc[i, 'Gaji'])

print("\nDataFrame setelah tambahan 2% (usia > 30):")
print(df)

print("\nRingkasan akhir:")
for i in range(len(df)):
    total_naik = df.loc[i, 'Gaji'] - df.loc[i, 'Gaji_Awal']
    print(f"{df.loc[i, 'Nama']} total kenaikan gaji: {total_naik:.0f}")
