"""OCDE: indicador adelantado compuesto (CLI) de España, amplitud ajustada.

Uso:  python src/descarga/ocde_cli.py
"""
import csv

from comun import BRUTO, MUESTRA, descargar, escribir_csv, registrar, registrar_series

URL = ("https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_CLI,/ESP.M.LI...AA...H"
       "?startPeriod=1961-01&format=csvfilewithlabels")
SERIE = "DF_CLI.ESP.M.LI.AA.H"

if __name__ == "__main__":
    # las etiquetas solo se sirven en inglés
    ruta = descargar(URL, BRUTO / "ocde" / "cli_espana.csv", cabeceras={"Accept-Language": "en"})
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        registros = [r for r in csv.DictReader(f) if r["OBS_VALUE"] != ""]
    registros.sort(key=lambda r: r["TIME_PERIOD"])
    filas = [[SERIE, r["TIME_PERIOD"] + "-01", r["TIME_PERIOD"], r["OBS_VALUE"]] for r in registros]
    salida = MUESTRA / "ocde" / "ocde_cli_espana.csv"
    escribir_csv(salida, ["serie", "fecha", "periodo", "valor"], filas)
    r0 = registros[0]
    descripcion = f"{r0['Measure']}. {r0['Reference area']}. {r0['Adjustment']}. {r0['Calculation methodology']}"
    registrar_series(salida, [{"serie": SERIE, "descripcion": descripcion, "unidad": r0["Unit of measure"],
                               "frecuencia": "mensual", "origen": "OCDE. " + r0["STRUCTURE_NAME"] + " [DSD_STES@DF_CLI]",
                               "url_origen": URL, "periodos": [r["TIME_PERIOD"] for r in registros]}])
    registrar(salida, "OCDE. Composite leading indicators [DSD_STES@DF_CLI]", URL, ruta, len(filas),
              f"{registros[0]['TIME_PERIOD']} a {registros[-1]['TIME_PERIOD']}",
              "Serie completa en formato largo; valores sin transformar")
    print(f"{SERIE}: {len(filas)} observaciones, {registros[0]['TIME_PERIOD']} a {registros[-1]['TIME_PERIOD']} | {descripcion}")
