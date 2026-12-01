"""Eurostat: IPC armonizado de automóviles de segunda mano en España (CP07112).

Uso:  python src/descarga/eurostat_ipca.py
Conjunto prc_hicp_midx (índice mensual, 2015 = 100). Según su título cubre de 1996
a 2025, y la serie llega hasta diciembre de 2025.
"""
import json

from comun import BRUTO, MUESTRA, descargar, escribir_csv, registrar, registrar_series

URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_midx"
       "?format=JSON&geo=ES&coicop=CP07112&unit=I15")
SERIE = "prc_hicp_midx.M.I15.CP07112.ES"

if __name__ == "__main__":
    ruta = descargar(URL, BRUTO / "eurostat" / "prc_hicp_midx_CP07112_ES.json")
    with open(ruta, encoding="utf-8") as f:
        d = json.load(f)
    posiciones = {i: periodo for periodo, i in d["dimension"]["time"]["category"]["index"].items()}
    observaciones = sorted((posiciones[int(i)], v) for i, v in d["value"].items())
    filas = [[SERIE, p + "-01", p, v] for p, v in observaciones]
    salida = MUESTRA / "eurostat" / "eurostat_ipca_coches_segunda_mano.csv"
    escribir_csv(salida, ["serie", "fecha", "periodo", "valor"], filas)
    etiqueta = d["dimension"]["coicop"]["category"]["label"]["CP07112"]
    registrar_series(salida, [{"serie": SERIE, "descripcion": f"IPC armonizado. {etiqueta}. España",
                               "unidad": d["dimension"]["unit"]["category"]["label"]["I15"], "frecuencia": "mensual",
                               "origen": "Eurostat. " + d["label"] + " [prc_hicp_midx]", "url_origen": URL,
                               "periodos": [p for p, _ in observaciones]}])
    registrar(salida, "Eurostat. HICP - monthly data (index) [prc_hicp_midx]", URL, ruta, len(filas),
              f"{observaciones[0][0]} a {observaciones[-1][0]}", "Serie completa en formato largo; valores sin transformar")
    print(f"{SERIE}: {len(filas)} observaciones, {observaciones[0][0]} a {observaciones[-1][0]}")
