import pandas as pd
import sqlite3

df = pd.read_csv('omega_bruto.csv')
df = df.dropna(subset=['pmRA','pmDE','Gmag','BPmag','RPmag'])

#Creamos conexión
conn = sqlite3.connect('arqueologia.db')

df.to_sql('estrellas',conn, if_exists='replace',index=False)
conn.close()
print('Estrellas migradas a arqueologia.db')
