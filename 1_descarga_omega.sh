echo "1. Consultando VizieR TAP mediante ADQL..."

# Guardamos la consulta pura. (Centro Pléyades
ADQL="SELECT Source, RA_ICRS, DE_ICRS, pmRA, pmDE, Gmag, BPmag, RPmag FROM \"I/355/gaiadr3\" WHERE 1=CONTAINS(POINT('ICRS', RA_ICRS, DE_ICRS), CIRCLE('ICRS', 201.696999, -47.479472, 0.5))"

# Reemplazamos los espacios por '+' usando 'sed' para que la URL no se rompa en internet
URL_ADQL=$(echo $ADQL | sed 's/ /+/g')
# Definimos el Endpoint base de VizieR
TAP_URL="https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync?request=doQuery&lang=ADQL&format=csv&query="

echo "2. Descargando datos ..."
# Ejecutamos wget combinando el Endpoint y la consulta codificada
wget -q -O omega_bruto.csv "$TAP_URL$URL_ADQL"
echo "Descarga finalizada: omega_bruto.csv"

