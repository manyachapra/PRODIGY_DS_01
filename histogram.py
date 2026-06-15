import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "/Users/lenovo/Desktop/vsCode/Prodigy InfoTech/API_SP.POP.TOTL_DS2_en_csv_v2_267553/API_SP.POP.TOTL_DS2_en_csv_v2_267553.csv",
    skiprows=4
)

population = df[["Country Name", "2024"]].dropna()

plt.figure(figsize=(10,6))
plt.hist(population["2024"], bins=30)

plt.title("Distribution of Population Across Countries (2024)")
plt.xlabel("Population")
plt.ylabel("Number of Countries")

plt.savefig("population_distribution.png")
plt.show()