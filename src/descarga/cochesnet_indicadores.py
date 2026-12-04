"""coches.net Mobility Trends: cifras del texto de cada informe, comparables entre ediciones.

Uso:  python src/descarga/cochesnet_indicadores.py
Antes hay que ejecutar cochesnet_mobility_trends.py, que descarga los PDF. Este script necesita
además pdftotext (Poppler) para leer el texto de cada página.

Las cifras están en src/descarga/cochesnet_indicadores_datos.py, leídas a mano del texto de cada
edición, cada una con la frase literal de la que sale. El script comprueba, para cada fila, que la
frase está en esa página del PDF y que el valor aparece en la frase, y genera
datos/muestra/cochesnet/cochesnet_indicadores.csv.
"""
import re
import subprocess
import unicodedata

from cochesnet_mobility_trends import EDICIONES, FUENTE, PAGINA
from cochesnet_indicadores_datos import FILAS, INDICADORES
from comun import BRUTO, MUESTRA, escribir_csv, registrar

SALIDA = MUESTRA / "cochesnet" / "cochesnet_indicadores.csv"
CAMPOS = ["edicion", "periodo", "bloque", "indicador", "descripcion", "comparacion", "valor", "unidad",
          "fuente_dato", "pagina", "cita", "nota"]


def normalizar(texto):
    texto = unicodedata.normalize("NFC", texto).replace(" ", " ").replace("​", "")
    return re.sub(r"\s+", " ", texto).strip()


def texto_pagina(pdf, pagina):
    salida = subprocess.run(["pdftotext", "-f", str(pagina), "-l", str(pagina), str(pdf), "-"],
                            capture_output=True, check=True, text=True).stdout
    return normalizar(salida)


def formas(valor):
    """Cómo puede aparecer el valor escrito en español: 181812 -> 181.812; 3.9 -> 3,9; 7.0 -> 7,0 o 7."""
    v = abs(valor)
    if isinstance(valor, int) or float(v).is_integer() and v >= 1000:
        entero = f"{int(v):,}".replace(",", ".")
        return {entero, str(int(v))}
    decimales = repr(float(v)).split(".")[1]
    texto = f"{v:.{len(decimales)}f}".replace(".", ",")
    return {texto, texto.rstrip("0").rstrip(",")}


def valor_csv(valor):
    return str(valor) if isinstance(valor, int) else repr(float(valor)).rstrip("0").rstrip(".")


if __name__ == "__main__":
    ediciones = {e[0] for e in EDICIONES}
    paginas, filas, vistos = {}, [], set()
    for edicion, periodo, indicador, comparacion, valor, pagina, cita, nota in FILAS:
        assert edicion in ediciones, edicion
        assert re.fullmatch(r"\d{4}(-\d{2})?", periodo) and periodo[:7] <= edicion, (edicion, periodo)
        bloque, fuente_dato, unidad, descripcion = INDICADORES[indicador]
        clave = (edicion, periodo, indicador, comparacion)
        assert clave not in vistos, f"fila repetida: {clave}"
        vistos.add(clave)
        if (edicion, pagina) not in paginas:
            paginas[(edicion, pagina)] = texto_pagina(BRUTO / "cochesnet" / f"mobility_trends_{edicion}.pdf", pagina)
        cita = normalizar(cita)
        assert cita in paginas[(edicion, pagina)], f"la cita no está en la página {pagina} de {edicion}: {cita}"
        assert any(f in cita for f in formas(valor)), f"el valor {valor} no aparece en la cita: {cita}"
        if unidad != "%":
            comparacion = ""          # los niveles no llevan comparación
        elif comparacion == "anual":
            comparacion = "interanual"  # total de un año frente al del anterior
        filas.append([edicion, periodo, bloque, indicador, descripcion, comparacion, valor_csv(valor), unidad,
                      fuente_dato, pagina, cita, nota])
    filas.sort(key=lambda r: (r[0], list(INDICADORES).index(r[3]), r[1], r[5]))
    escribir_csv(SALIDA, CAMPOS, filas)
    ultimo_pdf = BRUTO / "cochesnet" / f"mobility_trends_{EDICIONES[-1][0]}.pdf"
    registrar(SALIDA, FUENTE, PAGINA, ultimo_pdf, len(filas), f"ediciones {EDICIONES[0][0]} a {EDICIONES[-1][0]}",
              "Cifras leídas a mano del texto de cada edición (no de los gráficos), una fila por edición, periodo e "
              "indicador, con la frase literal y la página; el script comprueba que cada frase está en su página del PDF "
              "y que el valor aparece en ella; valores sin transformar (punto decimal en lugar de coma); sha256 de la "
              f"edición {EDICIONES[-1][0]}")
    por_indicador = {}
    for r in filas:
        por_indicador.setdefault(r[3], set()).add(r[0])
    print(f"{len(filas)} cifras de {len({r[0] for r in filas})} ediciones, {len(por_indicador)} indicadores; "
          f"todas las frases encontradas en su página")
    for k, v in sorted(por_indicador.items(), key=lambda x: -len(x[1])):
        print(f"  {k}: {len(v)} ediciones")
