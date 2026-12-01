"""AUTO1 Group Price Index: índice mensual de precios mayoristas de vehículos usados en Europa.

Uso:  python src/descarga/auto1_indice.py
AUTO1 Group no publica un fichero de datos. La serie completa (enero de 2015 = 100) está
escrita en el código del gráfico de la página del índice, que es lo que lee este script.
"""
import re

from comun import BRUTO, MUESTRA, descargar, escribir_csv, registrar, registrar_series

URL = "https://www.auto1-group.com/index/"
SERIE = "AUTO1_GROUP_PRICE_INDEX"
MESES = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}

if __name__ == "__main__":
    ruta = descargar(URL, BRUTO / "auto1" / "auto1_group_price_index.html", cabeceras={"Accept-Language": "en"})
    html = ruta.read_text(encoding="utf-8", errors="replace")
    bloque = re.search(r"const DATA = \[(.*?)\];", html, flags=re.S)
    if not bloque:
        raise SystemExit("La página ya no contiene la serie del gráfico: revisar el script")
    pares = re.findall(r'\["([A-Z][a-z]{2}) (\d{4})",\s*([0-9]+(?:\.[0-9]+)?)\]', bloque.group(1))
    observaciones = [(f"{anio}-{MESES[mes]:02d}", valor) for mes, anio, valor in pares]
    # comprobaciones: meses consecutivos sin huecos y base enero de 2015 = 100
    orden = [int(p[:4]) * 12 + int(p[5:]) for p, _ in observaciones]
    assert all(b - a == 1 for a, b in zip(orden, orden[1:])), "hay meses repetidos o huecos"
    assert observaciones[0] == ("2015-01", "100.0"), observaciones[0]
    filas = [[SERIE, p + "-01", p, v] for p, v in observaciones]
    salida = MUESTRA / "auto1" / "auto1_indice_precios.csv"
    escribir_csv(salida, ["serie", "fecha", "periodo", "valor"], filas)
    registrar_series(salida, [{
        "serie": SERIE,
        "descripcion": "AUTO1 Group Price Index. Precios mayoristas de vehículos usados en Europa, "
                       "a partir de las transacciones de AUTO1 Group",
        "unidad": "Índice, enero de 2015 = 100", "frecuencia": "mensual",
        "origen": "AUTO1 Group. AUTO1 Group Price Index (serie del gráfico de la página del índice)",
        "url_origen": URL, "periodos": [p for p, _ in observaciones]}])
    registrar(salida, "AUTO1 Group. AUTO1 Group Price Index", URL, ruta, len(filas),
              f"{observaciones[0][0]} a {observaciones[-1][0]}",
              "Serie completa en formato largo; valores sin transformar, leídos del código del gráfico de la página")
    print(f"{SERIE}: {len(filas)} observaciones, {observaciones[0][0]} a {observaciones[-1][0]}; "
          f"último valor {observaciones[-1][1]}")
