"""Genera el diccionario de variables (CSV y Markdown) a partir de los ficheros de docs/ y datos/muestra/.

Uso:  python src/generar_diccionario.py
Entradas: docs/dgt_microdatos_campos.csv (diseño de registro oficial de la DGT),
docs/dgt_tablas_de_codigos.csv, docs/catalogo_de_series.csv y datos/muestra/procedencia.csv.
Salidas: docs/diccionario_de_variables.csv y docs/diccionario_de_variables.md.
"""
import csv
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
MUESTRA = RAIZ / "datos" / "muestra"

# Campo de la DGT -> tabla de códigos de docs/dgt_tablas_de_codigos.csv
TABLAS_DGT = {
    "COD_CLASE_MAT": "COD_CLASE_MAT", "COD_PROCEDENCIA_ITV": "COD_PROCEDENCIA", "COD_TIPO": "COD_TIPO",
    "COD_PROPULSION_ITV": "COD_PROPULSION", "COD_PROVINCIA_VEH": "COD_PROVINCIA_VEH",
    "COD_PROVINCIA_MAT": "COD_PROVINCIA_MAT", "CLAVE_TRAMITE": "CLAVE_TRAMITE", "SERVICIO": "SERVICIO",
    "IND_BAJA_DEF": "IND_BAJA_DEF", "CATEGORIA_VEHICULO_ELECTRICO": "CATEGORÍA_VEHÍCULO_ELÉCTRICO",
}
# Observaciones propias sobre los ficheros descargados (no proceden del documento oficial)
NOTAS_DGT = {
    "BASTIDOR_ITV": "En los ficheros de 2026 se ven diez caracteres y once asteriscos, no ocho como dice el diseño. "
                    "En los de 2014 el bastidor venía completo: el script lo deja igual que en 2026.",
    "RENTING": "En las muestras, S aparece en 87 (2014-12) y 172 (2026-10) de cada 1.000 matriculaciones "
               "y en 0 y 1 de cada 1.000 transferencias.",
    "FEC_TRAMITACION": "En las muestras está informada en todas las transferencias y solo en unas pocas matriculaciones.",
    "LOCALIDAD_VEHICULO": "Solo está informada en parte de los registros; el municipio figura siempre en MUNICIPIO "
                          "y COD_MUNICIPIO_INE_VEH.",
    "FEC_PRIM_MATRICULACION": "Informada en una parte pequeña de los registros de las muestras (entre 37 y 102 de cada 1.000).",
}
ARCHIVOS_DGT = "datos/muestra/dgt/transferencias_AAAAMM_muestra.csv y matriculaciones_AAAAMM_muestra.csv"

SERIE = ("serie", "texto", "Código de la serie en el organismo de origen; su descripción está en docs/catalogo_de_series.csv", "", "")
FECHA = ("fecha", "fecha", "Primer día del periodo al que se refiere el dato", "AAAA-MM-DD", "")
VALOR = ("valor", "numérico", "Valor de la serie tal como lo publica el origen", "la de la serie (véase el catálogo)", "")
OTROS = {
    "INE": ("datos/muestra/ine/ine_series.csv", [
        SERIE, FECHA,
        ("periodo", "texto", "Periodo de referencia", "AAAA-MM (mensual) o AAAA-Tn (trimestral)", ""),
        VALOR,
        ("tipo_dato", "texto", "Estado del dato según el INE", "", "Definitivo, Provisional")]),
    "Seguridad Social": ("datos/muestra/seguridad_social/afiliacion_media_provincias.csv", [
        FECHA,
        ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""),
        ("cod_provincia", "texto", "Código de provincia de la Seguridad Social (coincide con el del INE); 00 es el total nacional", "dos dígitos", "00 a 52"),
        ("provincia", "texto", "Nombre de la provincia", "", ""),
        ("afiliados_medios", "numérico", "Media mensual de afiliados en alta laboral, todos los regímenes y ambos sexos", "personas", "")]),
    "Banco de España": ("datos/muestra/banco_de_espana/bde_series.csv", [
        SERIE, FECHA, ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""), VALOR]),
    "OCDE": ("datos/muestra/ocde/ocde_cli_espana.csv", [
        SERIE, FECHA, ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""), VALOR]),
    "Eurostat": ("datos/muestra/eurostat/eurostat_ipca_coches_segunda_mano.csv", [
        SERIE, FECHA, ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""), VALOR]),
    "AUTO1 Group": ("datos/muestra/auto1/auto1_indice_precios.csv", [
        ("serie", "texto", "Identificador de la serie. AUTO1 Group no le asigna código: se usa AUTO1_GROUP_PRICE_INDEX", "", ""),
        FECHA, ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""), VALOR]),
    "coches.net": ("datos/muestra/cochesnet/cochesnet_precio_medio_oferta.csv", [
        ("edicion", "texto", "Edición del informe de la que sale la fila, identificada por su último mes con dato; "
                             "su portada, la dirección del PDF y su huella están en cochesnet_ediciones.csv", "AAAA-MM", ""),
        ("periodo", "texto", "Mes al que se refiere el precio", "AAAA-MM", ""),
        FECHA,
        ("precio_medio_eur", "numérico", "Precio medio de oferta de los vehículos de ocasión anunciados en coches.net "
                                         "ese mes, según esa edición", "euros", ""),
        ("variacion_interanual_pct", "numérico", "Variación del precio medio respecto al mismo mes del año anterior, tal como "
                                                 "la publica esa edición y con sus mismos decimales; vacío si la edición "
                                                 "no la da para ese mes", "porcentaje", "")]),
    "coches.net (ediciones)": ("datos/muestra/cochesnet/cochesnet_ediciones.csv", [
        ("edicion", "texto", "Último mes con dato de la edición", "AAAA-MM", ""),
        ("portada", "texto", "Título de la portada del informe. Las ediciones publicadas hasta diciembre de 2025 llevan "
                             "el mes de publicación; las publicadas desde febrero de 2026, el mes de los datos", "", ""),
        ("fecha_pdf", "fecha", "Fecha de creación que figura en el propio PDF", "AAAA-MM-DD", ""),
        ("url", "texto", "Dirección del PDF", "", ""),
        ("sha256", "texto", "Huella SHA-256 del PDF descargado", "", ""),
        ("paginas_grafico", "texto", "Página o páginas del PDF donde está el gráfico transcrito", "", ""),
        ("primer_mes", "texto", "Primer mes transcrito de la edición", "AAAA-MM", ""),
        ("ultimo_mes", "texto", "Último mes transcrito de la edición", "AAAA-MM", ""),
        ("meses", "numérico", "Número de meses transcritos de la edición", "", "")]),
    "Procedencia": ("datos/muestra/procedencia.csv", [
        ("archivo", "texto", "Archivo de datos/muestra al que se refiere la fila", "", ""),
        ("fuente", "texto", "Organismo y conjunto de datos de origen", "", ""),
        ("url_origen", "texto", "Dirección exacta de la que se descargó el fichero original", "", ""),
        ("fecha_descarga_utc", "fecha y hora", "Momento de la descarga del fichero original", "AAAA-MM-DDThh:mm:ssZ", ""),
        ("sha256_origen", "texto", "Huella SHA-256 del fichero original descargado", "", ""),
        ("filas", "numérico", "Filas de datos del archivo, sin la cabecera", "", ""),
        ("periodo", "texto", "Periodo que cubre el archivo", "", ""),
        ("transformacion", "texto", "Qué se ha hecho con el fichero original para obtener el archivo", "", "")]),
    "Catálogo de series": ("docs/catalogo_de_series.csv", [
        ("archivo", "texto", "Archivo de datos/muestra que contiene la serie", "", ""),
        ("serie", "texto", "Código de la serie en el organismo de origen", "", ""),
        ("descripcion", "texto", "Descripción de la serie según el origen", "", ""),
        ("unidad", "texto", "Unidad de medida según el origen", "", ""),
        ("frecuencia", "texto", "Frecuencia de la serie", "", "mensual, trimestral"),
        ("primera_observacion", "texto", "Primer periodo con dato", "", ""),
        ("ultima_observacion", "texto", "Último periodo con dato", "", ""),
        ("observaciones", "numérico", "Número de periodos con dato", "", ""),
        ("origen", "texto", "Organismo, estadística y tabla de origen", "", ""),
        ("url_origen", "texto", "Dirección de descarga de la serie", "", "")]),
}
# Explicación de las fuentes que no se descargan como un fichero de datos
NOTAS = {
    "AUTO1 Group": "AUTO1 Group no publica un fichero de datos: la serie completa está escrita en el código del gráfico "
                   "de la página del índice y el script la lee de ahí. Es un índice de precios mayoristas, calculado con "
                   "las transacciones de la propia empresa en Europa, no solo en España.",
    "coches.net": "Cada informe mensual trae un gráfico con el precio medio de oferta de los últimos meses (trece, por lo "
                  "general) y su variación interanual. Las cifras están rotuladas dentro de una imagen, así que se han transcrito a mano "
                  "de los PDF, edición por edición. El script comprueba que cada edición trae meses consecutivos y que la "
                  "variación publicada coincide con la que resulta de los precios cuando el informe da los dos meses.\n\n"
                  "El archivo conserva lo publicado en cada edición y no elige un valor por mes, porque coches.net ha "
                  "recalculado la serie. La edición con datos de febrero de 2026 da para los mismos meses precios entre "
                  "un 0,3 % y un 1,2 % más altos que las anteriores y variaciones interanuales distintas (octubre de 2025: "
                  "+5,28 % antes y +4,0 % después). Las ediciones hasta la de enero de 2026 cubren de enero de 2023 a enero "
                  "de 2026 con diferencias de 1 a 3 euros entre ellas; las posteriores, de febrero de 2025 a octubre de 2026. "
                  "Cómo se empalman los dos tramos se decidirá en la ingeniería del dato.\n\n"
                  "Antes de la edición con datos de enero de 2025 el informe calculaba el precio medio de otra manera, con "
                  "valores en torno a 20.500 euros. Las ediciones 2025-02 y 2025-03 (portadas de marzo y abril de 2025) avisan del cambio de metodología. "
                  "Esos valores no son comparables y no se incluyen.",
}
# Año base de los índices, comprobado con los propios datos (media anual igual a 100)
BASES = {"CNTR6652": "2020 = 100", "CNTR7161": "2020 = 100", "IPC290751": "2025 = 100", "IPC291515": "2025 = 100",
         "IPV1209": "2025 = 100"}


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    campos = leer(DOCS / "dgt_microdatos_campos.csv")
    codigos = leer(DOCS / "dgt_tablas_de_codigos.csv")
    series = leer(DOCS / "catalogo_de_series.csv")
    procedencia = {r["archivo"]: r for r in leer(MUESTRA / "procedencia.csv")}
    n_codigos = {}
    for c in codigos:
        n_codigos[c["tabla"]] = n_codigos.get(c["tabla"], 0) + 1

    filas = [["DGT", ARCHIVOS_DGT, "NUM_LINEA_ORIGEN", "numérico",
              "Número de línea del registro en el fichero original de la DGT; permite localizar cada registro de la muestra",
              "", "", "", "Añadido por el script"]]
    for c in campos:
        tabla = TABLAS_DGT.get(c["campo"], "")
        valores = f"Tabla {tabla} de docs/dgt_tablas_de_codigos.csv" if tabla else ""
        filas.append(["DGT", ARCHIVOS_DGT, c["campo"], f"texto ({c['longitud']} caracteres en origen)",
                      c["descripcion_oficial"], c["formato_oficial"], valores, c["nombre_oficial"], NOTAS_DGT.get(c["campo"], "")])
    for conjunto, (archivo, variables) in OTROS.items():
        for nombre, tipo, descripcion, formato, valores in variables:
            filas.append([conjunto, archivo, nombre, tipo, descripcion, formato, valores, "", ""])
    with open(DOCS / "diccionario_de_variables.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["conjunto", "archivo", "variable", "tipo", "descripcion", "unidad_o_formato", "valores",
                    "nombre_en_origen", "notas"])
        w.writerows(filas)

    md = ["# Diccionario de variables", "",
          "Describe cada archivo de `datos/muestra/` y sus variables. La versión para tratar con un programa es "
          "[`diccionario_de_variables.csv`](diccionario_de_variables.csv), con una fila por variable; las series "
          "temporales se describen una a una en [`catalogo_de_series.csv`](catalogo_de_series.csv). Este documento se "
          "genera con `src/generar_diccionario.py`.", "",
          "Los valores no se transforman respecto del origen. Las fechas de las series se escriben como `AAAA-MM-DD` "
          "(primer día del periodo). En los microdatos de la DGT se conservan como vienen (`DDMMAAAA`).", ""]

    md += ["## DGT: microdatos de transferencias y matriculaciones", "",
           "Archivos: `datos/muestra/dgt/transferencias_201412_muestra.csv`, `transferencias_202610_muestra.csv`, "
           "`matriculaciones_201412_muestra.csv` y `matriculaciones_202610_muestra.csv`.", "",
           "Cada archivo es una muestra aleatoria de 1.000 registros del fichero mensual de la DGT. Un registro es un "
           "trámite sobre un vehículo: un cambio de titularidad (transferencias) o una matriculación. Los dos ficheros "
           "comparten el mismo diseño de registro, de 69 campos y 714 caracteres, que es el del documento oficial "
           "«Interfaz de envío de datos» (versión de febrero de 2026). El diseño completo, con posiciones y longitudes, "
           "está en [`dgt_microdatos_campos.csv`](dgt_microdatos_campos.csv) y los códigos, en "
           "[`dgt_tablas_de_codigos.csv`](dgt_tablas_de_codigos.csv).", ""]
    for nombre in ("transferencias_201412", "transferencias_202610", "matriculaciones_201412", "matriculaciones_202610"):
        p = procedencia[f"datos/muestra/dgt/{nombre}_muestra.csv"]
        n, total, semilla = re.search(r"de (\d+) registros de (\d+) \(semilla (\d+)\)", p["transformacion"]).groups()
        md.append(f"- `{nombre}_muestra.csv`: mes {p['periodo']}; {int(n):,} registros elegidos al azar entre "
                  f"{int(total):,} (semilla {semilla}).".replace(",", "."))
    md += ["", "Variables (nombre en el archivo; entre paréntesis, longitud en origen):", "",
           "- `NUM_LINEA_ORIGEN`: número de línea del registro en el fichero original. Lo añade el script para que "
           "cada registro de la muestra pueda localizarse en el origen."]
    for c in campos:
        linea = f"- `{c['campo']}` ({c['longitud']}): {c['descripcion_oficial'].rstrip('.')}."
        if c["formato_oficial"] and "anexo" not in c["formato_oficial"].lower():
            linea += f" Formato: {c['formato_oficial'].rstrip('.')}."
        tabla = TABLAS_DGT.get(c["campo"])
        if tabla:
            linea += f" Códigos: tabla `{tabla}` ({n_codigos[tabla]} valores)."
        if c["campo"] in NOTAS_DGT:
            linea += " Nota: " + NOTAS_DGT[c["campo"]]
        if c["nombre_oficial"] != c["campo"]:
            linea += f" Nombre oficial: `{c['nombre_oficial']}`."
        md.append(linea)
    md += ["", "Códigos más usados en el trabajo:", ""]
    for tabla, titulo in (("COD_PROPULSION", "Propulsión (`COD_PROPULSION_ITV`)"), ("CLAVE_TRAMITE", "Trámite (`CLAVE_TRAMITE`)"),
                          ("CATEGORÍA_VEHÍCULO_ELÉCTRICO", "Categoría de vehículo eléctrico")):
        valores = "; ".join(f"{c['codigo']} = {c['descripcion']}" for c in codigos if c["tabla"] == tabla)
        md.append(f"- {titulo}: {valores}.")
    md.append(f"- Tipo de vehículo (`COD_TIPO`): 40 = turismo; los {n_codigos['COD_TIPO']} códigos están en la tabla.")
    md.append("- Titular (`PERSONA_FISICA_JURIDICA`): D = persona física; X = persona jurídica.")
    md.append("- Renting (`RENTING`): S = vehículo destinado a renting; N o en blanco = no destinado a renting.")
    md.append("")

    titulos = {"INE": "INE: contabilidad trimestral, IPC, coste salarial y precio de la vivienda",
               "Seguridad Social": "Seguridad Social: afiliación media por provincia",
               "Banco de España": "Banco de España: crédito al consumo y su tipo de interés",
               "OCDE": "OCDE: indicador adelantado compuesto de España",
               "Eurostat": "Eurostat: IPC armonizado de automóviles de segunda mano",
               "AUTO1 Group": "AUTO1 Group: índice de precios mayoristas de vehículos usados en Europa",
               "coches.net": "coches.net: precio medio de oferta del vehículo de ocasión",
               "coches.net (ediciones)": "coches.net: ediciones del informe Mobility Trends usadas",
               "Procedencia": "Procedencia de cada archivo", "Catálogo de series": "Catálogo de series"}
    for conjunto, (archivo, variables) in OTROS.items():
        md += [f"## {titulos[conjunto]}", "", f"Archivo: `{archivo}`."]
        p = procedencia.get(archivo)
        if p:
            md.append(f"{p['filas']} filas. {p['transformacion'].split(';')[0]}.")
        if conjunto in NOTAS:
            md += ["", NOTAS[conjunto]]
        md += ["", "Variables:", ""]
        for nombre, tipo, descripcion, formato, valores in variables:
            linea = f"- `{nombre}` ({tipo}): {descripcion}."
            if formato:
                linea += f" Formato o unidad: {formato}."
            if valores:
                linea += f" Valores: {valores}."
            md.append(linea)
        propias = [s for s in series if s["archivo"] == archivo]
        if propias:
            md += ["", "Series:", ""]
            for s in propias:
                unidad = s["unidad"] + (f", {BASES[s['serie']]}" if s["serie"] in BASES else "")
                md.append(f"- `{s['serie']}`: {s['descripcion'].rstrip('.')}. Unidad: {unidad}. {s['frecuencia'].capitalize()}, "
                          f"de {s['primera_observacion']} a {s['ultima_observacion']} ({s['observaciones']} observaciones). "
                          f"Origen: {s['origen']}.")
        md.append("")

    md += ["## Datos propios (pendientes de incorporar)", "",
           "El trabajo usa además tres conjuntos de datos propios. Todavía no están en el repositorio; se añadirán "
           "su diccionario y, según el caso, su muestra, cuando esté decidido el método de anonimización.", "",
           "- Captura diaria de subastas profesionales: precio de salida, equipamiento y daños declarados de cada lote.",
           "- Captura de anuncios minoristas: precio, atributos y días en venta.",
           "- Operaciones de Auto DMD Care: precios de compra y de venta, gastos y fechas, sin clientes, matrículas ni bastidores.",
           ""]
    (DOCS / "diccionario_de_variables.md").write_text("\n".join(md), encoding="utf-8")
    print(f"diccionario: {len(filas)} variables; {len(series)} series; {len(codigos)} códigos de la DGT")


if __name__ == "__main__":
    main()
