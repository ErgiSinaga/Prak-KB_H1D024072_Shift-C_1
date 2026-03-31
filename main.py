import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# 1. Definisikan Variabel Input (Antecedent) dan Output (Consequent)
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# 2. Definisikan Himpunan Fuzzy (Membership Functions)
# Variabel Suhu (Dingin, Normal, Panas)
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])

# Variabel Kelembapan (Kering, Sedang, Lembap)
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [25, 50, 75])
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [50, 100, 100])

# Variabel Kecepatan Kipas (Lambat, Sedang, Cepat)
kecepatan['lambat'] = fuzz.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [25, 50, 75])
kecepatan['cepat'] = fuzz.trimf(kecepatan.universe, [50, 100, 100])

# 3. Definisikan Aturan Fuzzy (Rules)
rule1 = ctrl.Rule(suhu['panas'] | kelembapan['lembap'], kecepatan['cepat'])
rule2 = ctrl.Rule(suhu['normal'], kecepatan['sedang'])
rule3 = ctrl.Rule(suhu['dingin'] & kelembapan['kering'], kecepatan['lambat'])

# 4. Membuat Sistem Kontrol
kipas_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
simulasi_kipas = ctrl.ControlSystemSimulation(kipas_ctrl)

# 5. Input Nilai dan Hitung (Contoh Kasus)
# Misalkan suhu 33°C dan kelembapan 70%
simulasi_kipas.input['suhu'] = 33
simulasi_kipas.input['kelembapan'] = 70

# Lakukan Perhitungan Defuzzifikasi
simulasi_kipas.compute()

# 6. Tampilkan Hasil
print(f"Hasil Perhitungan Kecepatan Kipas: {simulasi_kipas.output['kecepatan']:.2f}")

# Visualisasi (Opsional - Munculkan Grafik)
suhu.view()
kelembapan.view()
kecepatan.view(sim=simulasi_kipas)
plt.show()