"""Series del INE: PIB y consumo de los hogares, IPC, coste salarial y precio de la vivienda.

Uso:  python src/descarga/ine_series.py
Descarga cada serie completa con la API JSON del INE (servicio Tempus3) y las guarda
en formato largo, sin transformar los valores.
"""
import json

from comun import BRUTO, MUESTRA, descargar, escribir_csv, registrar, registrar_series

API = "https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/{cod}?nult=999&tip=AM"
# código de la serie en el INE: (tabla de INEbase, frecuencia)
SERIES = {
    "CNTR6652": ("Contabilidad Nacional Trimestral de España, tabla 67824", "trimestral"),
    "CNTR7161": ("Contabilidad Nacional Trimestral de España, tabla 67824", "trimestral"),
    "IPC290751": ("Índice de Precios de Consumo, tabla 76125", "mensual"),
    "IPC291515": ("Índice de Precios de Consumo, tabla 76128 (subclase 07.1.1.2)", "mensual"),
    "ETCL14396": ("Encuesta Trimestral de Coste Laboral, tabla 59391", "trimestral"),
    "IPV1209": ("Índice de Precios de la Vivienda, tabla 80270", "trimestral"),
}


def periodo(anio, etiqueta):
    """M10 -> 2026-10; T3 -> 2026-T3."""
    return f"{anio}-{etiqueta[1:]}" if etiqueta.startswith("M") else f"{anio}-{etiqueta}"


if __name__ == "__main__":
    salida = MUESTRA / "ine" / "ine_series.csv"
    filas, catalogo, origenes = [], [], []
    for cod, (tabla, frecuencia) in SERIES.items():
        url = API.format(cod=cod)
        ruta = descargar(url, BRUTO / "ine" / f"{cod}.json")
        origenes.append((cod, url, ruta))
        with open(ruta, encoding="utf-8") as f:
            serie = json.load(f)
        datos = [d for d in serie["Data"] if d.get("Valor") is not None]
        datos.sort(key=lambda d: d["Fecha"])
        for d in datos:
            filas.append([cod, d["Fecha"][:10], periodo(d["Anyo"], d["T3_Periodo"]), d["Valor"], d["T3_TipoDato"]])
        catalogo.append({"serie": cod, "descripcion": serie["Nombre"].strip(), "unidad": serie["T3_Unidad"].strip(),
                         "frecuencia": frecuencia, "origen": "INE. " + tabla, "url_origen": url,
                         "periodos": [periodo(d["Anyo"], d["T3_Periodo"]) for d in datos]})
        print(f"{cod}: {len(datos)} observaciones, {catalogo[-1]['periodos'][0]} a {catalogo[-1]['periodos'][-1]}")
    escribir_csv(salida, ["serie", "fecha", "periodo", "valor", "tipo_dato"], filas)
    registrar_series(salida, catalogo)
    # una sola fila de procedencia; la huella es la de la primera serie y el resto figura en el catálogo
    registrar(salida, "INE. API JSON (Tempus3)", "https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/<serie>?nult=999&tip=AM",
              origenes[0][2], len(filas), "series completas (véase docs/catalogo_de_series.csv)",
              "Series completas en formato largo; valores sin transformar; sha256 de la primera serie (" + origenes[0][0] + ")")
