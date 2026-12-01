"""coches.net Mobility Trends: precio medio de oferta del vehículo de ocasión en España.

Uso:  python src/descarga/cochesnet_mobility_trends.py
Las cifras aparecen rotuladas dentro de un gráfico (una imagen) del informe mensual en PDF,
así que no se pueden extraer con un programa. El archivo
datos/muestra/cochesnet/cochesnet_precio_medio_oferta.csv se ha transcrito a mano, con una fila
por edición y mes, y este script no lo modifica: descarga los PDF de origen, anota la dirección
y la huella de cada uno en cochesnet_ediciones.csv y comprueba la transcripción.
"""
import csv
import re

from comun import BRUTO, MUESTRA, descargar, escribir_csv, registrar, sha256

PAGINA = "https://www.coches.net/blog-profesionales/cochesnet-mobility-trends/"
BASE = "https://www.coches.net/blog-profesionales/wp-content/uploads/"
FUENTE = "coches.net. Mobility Trends (informe mensual en PDF)"
# edición = último mes con dato del informe. El título de portada no sirve de identificador:
# hasta diciembre de 2025 lleva el mes de publicación y desde entonces, el mes de los datos.
EDICIONES = [
    ("2025-02", "MARZO 2025", "2025/03/cochesnetMOBILITYTRENDS-MARZO.pdf", "9 (precios) y 8 (variaciones)"),
    ("2025-03", "ABRIL 2025", "2025/04/MOBILITY-TRENDS-ABRIL-cochesnet.pdf", "9"),
    ("2025-04", "MAYO 2025", "2025/05/cochesnet_MOBILITYTRENDS_MAYO.pdf", "8"),
    ("2025-10", "NOVIEMBRE 2025", "2025/11/MOBILITY-TRENDS-NOVIEMBRE.pdf", "8"),
    ("2025-11", "DICIEMBRE 2025", "2025/12/MOBILITY-TRENDS-DICIEMBRE_ok.pdf", "8"),
    ("2025-12", "CIERRE AÑO 2025", "2026/01/MOBILITY-TRENDS-ENERO-26_ok.pdf", "8"),
    ("2026-01", "ENERO 2026", "2026/02/MOBILITY-TRENDS-ENERO_febrero2026_ok.pdf", "6"),
    ("2026-02", "FEBRERO 2026", "2026/03/MOBILITY-TRENDS-FEBRERO26_ok.pdf", "6"),
    ("2026-03", "MARZO 2026", "2026/04/MOBILITY-TRENDS-MARZO26.pdf", "7"),
    ("2026-04", "ABRIL 2026", "2026/05/MOBILITY-TRENDS-ABRIL26_mayo_OK.pdf", "5"),
    ("2026-09", "SEPTIEMBRE 2026", "2026/10/MOBILITY-TRENDS-SEPT.26_octubre.ok_.pdf", "5"),
    ("2026-10", "OCTUBRE 2026", "2026/11/MOBILITY-TRENDS-OCT.26_noviembre-ok.pdf", "5"),
]
TRANSCRIPCION = MUESTRA / "cochesnet" / "cochesnet_precio_medio_oferta.csv"


def anterior(periodo, meses=12):
    n = int(periodo[:4]) * 12 + int(periodo[5:]) - 1 - meses
    return f"{n // 12:04d}-{n % 12 + 1:02d}"


def tolerancia(tasa):
    """Medio punto de la última cifra publicada, más un margen por el redondeo del precio."""
    decimales = len(tasa.split(".")[1]) if "." in tasa else 0
    return 0.5 * 10 ** -decimales + 0.004


if __name__ == "__main__":
    with open(TRANSCRIPCION, encoding="utf-8", newline="") as f:
        filas = list(csv.DictReader(f))
    por_edicion = {}
    for r in filas:
        assert re.fullmatch(r"\d{4}-\d{2}", r["periodo"]) and r["fecha"] == r["periodo"] + "-01", r
        assert re.fullmatch(r"\d{5}", r["precio_medio_eur"]), r
        assert r["variacion_interanual_pct"] == "" or re.fullmatch(r"-?\d+\.\d+", r["variacion_interanual_pct"]), r
        por_edicion.setdefault(r["edicion"], []).append(r)
    assert sorted(por_edicion) == sorted(e[0] for e in EDICIONES), "ediciones transcritas y ediciones de la lista no coinciden"

    # 1) PDF de origen: dirección, fecha de creación que figura en el propio PDF y huella
    registro = []
    for edicion, portada, ruta_web, paginas in EDICIONES:
        pdf = descargar(BASE + ruta_web, BRUTO / "cochesnet" / f"mobility_trends_{edicion}.pdf")
        creado = re.search(rb"/CreationDate\s*\(D:(\d{4})(\d{2})(\d{2})", pdf.read_bytes())
        fecha_pdf = "-".join(g.decode() for g in creado.groups()) if creado else ""
        rs = por_edicion[edicion]
        periodos = [r["periodo"] for r in rs]
        # cada edición trae meses consecutivos y termina en el mes que le da nombre
        assert all(anterior(b, 1) == a for a, b in zip(periodos, periodos[1:])) and periodos[-1] == edicion, edicion
        registro.append([edicion, portada, fecha_pdf, BASE + ruta_web, sha256(pdf), paginas,
                         periodos[0], periodos[-1], len(rs)])
    ediciones = MUESTRA / "cochesnet" / "cochesnet_ediciones.csv"
    escribir_csv(ediciones, ["edicion", "portada", "fecha_pdf", "url", "sha256", "paginas_grafico",
                             "primer_mes", "ultimo_mes", "meses"], registro)
    ultimo_pdf = BRUTO / "cochesnet" / f"mobility_trends_{EDICIONES[-1][0]}.pdf"
    periodo = f"{min(r['periodo'] for r in filas)} a {max(r['periodo'] for r in filas)}"
    registrar(ediciones, FUENTE, PAGINA, ultimo_pdf, len(registro), f"ediciones {EDICIONES[0][0]} a {EDICIONES[-1][0]}",
              f"Lista de las ediciones usadas, con la dirección y la huella SHA-256 de cada PDF; sha256 de la edición {EDICIONES[-1][0]}")
    registrar(TRANSCRIPCION, FUENTE, PAGINA, ultimo_pdf, len(filas), periodo,
              "Transcripción manual de los rótulos del gráfico de precio medio de cada edición, una fila por edición y mes; "
              "valores sin transformar (punto decimal en lugar de coma); la dirección y la huella de cada PDF están en "
              f"cochesnet_ediciones.csv; sha256 de la edición {EDICIONES[-1][0]}")

    # 2) Coherencia interna: variación publicada frente a la que resulta de los precios de la misma edición.
    #    Una diferencia mayor que el redondeo más 0,03 puntos se trata como error de transcripción.
    comprobadas, desajustes = 0, []
    for edicion, rs in por_edicion.items():
        precio = {r["periodo"]: int(r["precio_medio_eur"]) for r in rs}
        for r in rs:
            base = precio.get(anterior(r["periodo"]))
            if r["variacion_interanual_pct"] and base:
                calculada = (precio[r["periodo"]] / base - 1) * 100
                diferencia = abs(calculada - float(r["variacion_interanual_pct"]))
                assert diferencia <= tolerancia(r["variacion_interanual_pct"]) + 0.03, (edicion, r, calculada)
                if diferencia > tolerancia(r["variacion_interanual_pct"]):
                    desajustes.append(f"edición {edicion}, {r['periodo']}: publicada {r['variacion_interanual_pct']}, "
                                      f"calculada {calculada:.2f}")
                comprobadas += 1
    print(f"{len(filas)} valores de {len(por_edicion)} ediciones, {periodo}")
    print(f"variaciones comprobadas con los precios de su misma edición: {comprobadas}; "
          f"no cuadran con el redondeo dentro del propio informe: {len(desajustes)}")
    for d in desajustes:
        print("  " + d)

    # 3) Revisiones: un mismo mes cambia de valor entre ediciones (se informa, no se corrige)
    valores = {}
    for r in filas:
        valores.setdefault(r["periodo"], {})[r["edicion"]] = int(r["precio_medio_eur"])
    revisados = {p: v for p, v in valores.items() if len(set(v.values())) > 1}
    print(f"meses publicados en más de una edición: {sum(1 for v in valores.values() if len(v) > 1)}; "
          f"con valores distintos entre ediciones: {len(revisados)}")
    for p in sorted(revisados):
        v = revisados[p]
        cambios = [f"{e}: {v[e]}" for i, e in enumerate(sorted(v)) if i == 0 or v[e] != v[sorted(v)[i - 1]]]
        print(f"  {p}  " + " -> ".join(cambios))
