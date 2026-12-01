"""Banco de España: crédito al consumo de los hogares y su tipo de interés.

Uso:  python src/descarga/banco_de_espana_series.py
Las series salen de los ficheros CSV del Boletín Estadístico (una tabla por fichero).
"""
import csv
import re

from comun import BRUTO, MUESTRA, descargar, escribir_csv, registrar, registrar_series

URL = "https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/{fichero}"
# código de la serie: fichero del Boletín Estadístico que la contiene
SERIES = {
    "DN_1TI2T0007": "be1904.csv",
    "DCF_M.N.ES.W0.S1M.S1.N.L.LE.F4A.T._Z.XDC._T.M.V.N._T": "be0321.csv",
}
MESES = {m: i + 1 for i, m in enumerate("ENE FEB MAR ABR MAY JUN JUL AGO SEP OCT NOV DIC".split())}


def leer_tabla(ruta):
    with open(ruta, encoding="iso-8859-1", newline="") as f:
        return list(csv.reader(f))


if __name__ == "__main__":
    salida = MUESTRA / "banco_de_espana" / "bde_series.csv"
    filas, catalogo, primero = [], [], None
    for codigo, fichero in SERIES.items():
        url = URL.format(fichero=fichero)
        ruta = descargar(url, BRUTO / "banco_de_espana" / fichero)
        primero = primero or (ruta, fichero)
        tabla = leer_tabla(ruta)
        meta = {fila[0].strip(): fila for fila in tabla[:8]}
        col = [c.strip() for c in meta["CÓDIGO DE LA SERIE"]].index(codigo)
        periodos = []
        for fila in tabla:
            m = re.fullmatch(r"([A-Z]{3}) (\d{4})", fila[0].strip())
            if not m or col >= len(fila):
                continue
            valor = fila[col].strip()
            if valor in ("", "_", "..."):
                continue
            mes = f"{m.group(2)}-{MESES[m.group(1)]:02d}"
            filas.append([codigo, mes + "-01", mes, valor])
            periodos.append(mes)
        catalogo.append({"serie": codigo, "descripcion": meta["DESCRIPCIÓN DE LA SERIE"][col].strip(),
                         "unidad": meta["DESCRIPCIÓN DE LAS UNIDADES"][col].strip(),
                         "frecuencia": meta["FRECUENCIA"][col].strip().lower(),
                         "origen": "Banco de España. Boletín Estadístico, " + meta["ALIAS DE LA SERIE"][col].strip(),
                         "url_origen": url, "periodos": periodos})
        print(f"{codigo}: {len(periodos)} observaciones, {periodos[0]} a {periodos[-1]}")
    escribir_csv(salida, ["serie", "fecha", "periodo", "valor"], filas)
    registrar_series(salida, catalogo)
    registrar(salida, "Banco de España. Boletín Estadístico (ficheros CSV)", URL.format(fichero="<fichero>"),
              primero[0], len(filas), "series completas (véase docs/catalogo_de_series.csv)",
              "Series completas en formato largo; valores sin transformar; sha256 de " + primero[1])
