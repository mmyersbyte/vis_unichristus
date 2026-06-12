import pandas as pd
## base originalllllllllll
df = pd.read_csv("data/database.csv", low_memory=False)

# Salva a msm base compactada
df.to_csv("data/database.csv.gz", index=False, compression="gzip")

print("Base compactada criada em: data/database.csv.gz")