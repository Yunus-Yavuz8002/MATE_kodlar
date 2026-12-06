import numpy as np
notlar = np.array([50, 75, 90, 60, 85])

ortalama = np.mean(notlar)
en_yuksek = np.max(notlar)
en_dusuk = np.min(notlar)

print("Sınıf Ortalaması:", ortalama)
print("En Yüksek Not:", en_yuksek)
print("En Düşük Not:", en_dusuk)