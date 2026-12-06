import pandas as pd
meyveler={"Meyve":["elma","muz","çilek"],
          "Fiyat":[30,40,50],
          "Stok":[150,100,60]}
df=pd.DataFrame(meyveler)
df2=df[df["Fiyat"]>40]
print(df2)