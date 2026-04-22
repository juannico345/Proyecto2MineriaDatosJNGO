# Analisis de las estrellas en el cúmulo de Omega centauri

Para el análisis de las estrellas pertenecientes al cúmulo de Omega Centauri, primero tenemos que extraer algunas columnas de las estrellas que se encuentran alrededor de medio grado (0.5°) del punto de coordenadas $\alpha = 201.697$° y $\delta = -47.47947$°. (Centro de Omega centauri). Los parametros a extraer son: coordenadas ecuatoriales ($\alpha$,$\delta$), el movimiento propio en estas coordenadas y las magnitudes en distintas bandas (Bp,Rp,G).

Ya teniendo estos valores, se ubicaron las estrellas en el espacio de movimientos propios:

![Distribución en el espacio de movimientos propios para las estrellas extraidas de la base de datos. En el gráfico de la izquierda podemos observar dos regiones de gran acumulación de estrellas. A la derecha encontramos el enfoque al cúmulo de Omega Centauri](pmRa-pmDE.png)

En el anterior conjunto de graficos podemos observar la distribución en el espacio de movimientos propios para las estrellas extraidas de la base de datos. En el gráfico de la izquierda podemos observar dos regiones de gran acumulación de estrellas. A la derecha encontramos el enfoque al cúmulo de $\omega$ Centauri. Habiendo identifica el cúmulo, se procedió a realizar un nuevo query teniendo en cuenta los limites en los movimientos propios:

- pmRA > 6.5 y pmRA < 0 mas/yr
- pmDE > -10 y pmDE < -4 mas/yr

Con este nuevo conjunto de estrellas se realizó el diagrama HR del cúmulo:

![Diagrama HR para los dos conjuntos de datos: a la izquierda el del conjunto total de estrellas, mientras que a la derecha para el cúmulo de Omega Centauri](HR_diagram.png)

Comparando los gráficos, en el de la derecha podemos apreciar mucho mejor las poblaciones estelares que componen al cúmulo (estrellas de secuencia principal, gigantes rojas y la rama horizontal) mientras que en el otro podemos ver como aparece una nueva extensión (siendo esto debido a estrellas que se encuentran en la linea de visión y que, por la forma de extraer los datos, cumplen las condiciones de "pertenecer" a $\omega$ centauri. De este cúmulo podemos concluir varias cosas:

- El turn-off point de la secuencia principal de las estrellas se encuentra casi en el mismo lugar, así como la rama de las gigantes rojas se conecta en este punto.
- La rama horizontal empieza cerca de la punta de la rama de las gigantes, y se desplaza hasta la altura del punto de retorno (turn-off point).

A partir de estas caracteristicas, podemos decir que el cúmulo es globular y, mediante la altura en magnitud del turn-off podemos estimar su edad. Viendo que este punto se encuentra en un color $BP-RP = 1$ y una magnitud $m_G = 18$, por tanto podemos afirmar que es un cúmulo viejo. :D
