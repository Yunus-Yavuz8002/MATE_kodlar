import matplotlib.pyplot as plt
günler=["Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Cumartesi","Pazar"]
sicaklik=[14,12,16,17,13,12,15]
plt.figure(figsize=(8,4.5))
plt.plot(günler,sicaklik,color="red",marker="o")
plt.xlabel("Günler")
plt.ylabel("Sıcaklık")
plt.tight_layout()
plt.show()