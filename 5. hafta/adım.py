import numpy as np
import pandas as pd
adimlar=np.array([8000, 12000, 6500, 10000, 15000, 4000, 9000])
toplam_adim_sayisi=np.sum(adimlar),
ortalama_adim_sayisi=np.mean(adimlar)
gunler= ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar'] 
gun_adim={"Günler":gunler,
          "Adım_sayısı":adimlar}
df=pd.DataFrame(gun_adim)
df2=df[df["Adım_sayısı"]>10000]
print(df2)