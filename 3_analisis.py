import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

#Abrimos la conexión
conexion = sqlite3.connect('arqueologia.db')
consulta = "SELECT * FROM estrellas"

df = pd.read_sql_query(consulta,conexion)

conexion.close()

print("Datos extraídos de la base de datos arqueologia.db: ")
print(df)
#La cerramos y empezamos con la graficación de los datos
#Creamos dos graficas para poder observar donde se encuentra el cúmulo de Omega centauri con
#base en los movimientos propios

fig, ax= plt.subplots(1,2,figsize=(12,6))

#Gráfico número 1
ax[0].scatter(df['pmRA'],df['pmDE'], marker='.',linestyle='None', s= 0.5)

ax[0].set_ylim(-12.5,5)
ax[0].set_xlim(-15,4)

ax[0].hlines(y=-4,xmin=-6.5,xmax=0, color = 'crimson', linestyle = '--')
ax[0].hlines(y=-10,xmin=-6.5,xmax=0, color = 'crimson', linestyle = '--')
ax[0].vlines(x=-6.5,ymin=-10,ymax=-4, color = 'crimson', linestyle = '--')
ax[0].vlines(x=0,ymin=-10,ymax=-4, color = 'crimson', linestyle = '--')
ax[0].set_title('Proper motions of all the stars in the DataBase')
ax[0].set_xlabel('pmRA')
ax[0].set_ylabel('pmDE')

#Grafico número 2
ax[1].scatter(df['pmRA'],df['pmDE'], marker = '.', linestyle = 'None', s = 0.5)

ax[1].set_xlim(-6.5,0)
ax[1].set_ylim(-10,-4)

ax[1].set_title('Proper motions of Omega Centauri cluster')
ax[1].set_xlabel('pmRA')
ax[1].set_ylabel('pmDE')

plt.savefig('pmRa-pmDE')

#Volvemos a conectar con la base de datos para poder extraer las estrellas que pertenecen
#a Omega Centauri

conexion = sqlite3.connect('arqueologia.db')
query = "SELECT * FROM estrellas WHERE pmRA > -6.5 AND pmRA < 0 AND pmDE > -10 AND pmDE < -4"

stars = pd.read_sql_query(query,conexion)
print('Datos extraidos con éxito')
print(stars)

fig, ax = plt.subplots(1,2,figsize=(10,4))
ax[0].scatter(df['BPmag']-df['RPmag'],df['Gmag'],marker = '.',linestyle='None',s = 0.5,color = 'black')
ax[0].set_xlim(-1,3)
ax[0].set_ylim(10,22)
ax[0].invert_yaxis()

ax[0].set_title('HR diagram for stars in the initial query')
ax[0].set_xlabel('BP-RP')
ax[0].set_ylabel('Aparent magnitude in G-band')


ax[1].scatter(stars['BPmag']-stars['RPmag'], stars['Gmag'],marker = '.',linestyle='None',s = 0.5, color = 'black')
ax[1].set_xlim(-1,3)
ax[1].set_ylim(10,22)
ax[1].invert_yaxis()

ax[1].set_title('HR diagram for Omega Centauri cluster')
ax[1].set_xlabel('BP-RP')
plt.savefig('HR_diagram')
