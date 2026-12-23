# Lote 12 (opción A, 23-12-2026): 7 lecciones nuevas en tarjetas (esquema 2.0), del 30-12-2026 al 05-01-2027.
# Producidas por Claude bajo la delegación de Max del 20-10-2026. Fuentes abiertas y comprobadas el 23-12-2026.
# Cada ilustración muestra solo lo que dice el texto de su tarjeta.
# Salida: borradores/lote12/
import os, sys, math, re
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "visuales"))
from almanaque_lib import card, src, lesson, write, validate_visuals
from svgkit import svg, BG, arrow_def, arrow, text, f

HOY = "2026-12-23"
LOTE = []
VIS = {}

def box(x, y, w, h, cls="as-svg__warm", rx=6):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" class="{cls}"/><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" class="as-svg__ink"/>'

def shape(d, cls):
    return f'<path d="{d}" class="{cls}"/><path d="{d}" class="as-svg__ink"/>'

def disc(x, y, r, cls):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" class="{cls}"/><circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" class="as-svg__ink"/>'

def line(x1, y1, x2, y2, extra=""):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" class="as-svg__ink" {extra}/>'

def dash(x1, y1, x2, y2, w=2):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" class="as-svg__ink" stroke-width="{w}" stroke-dasharray="5 4"/>'

def cross(x, y, s=8):
    return line(x - s, y - s, x + s, y + s, 'stroke-width="3"') + line(x - s, y + s, x + s, y - s, 'stroke-width="3"')

def drop(x, y, s=1.0, cls="as-svg__cool"):
    d = f"M{f(x)} {f(y - 10 * s)} C{f(x - 7 * s)} {f(y)} {f(x - 7 * s)} {f(y + 7 * s)} {f(x)} {f(y + 7 * s)} C{f(x + 7 * s)} {f(y + 7 * s)} {f(x + 7 * s)} {f(y)} {f(x)} {f(y - 10 * s)} Z"
    return shape(d, cls)

def cloud(x, y, s=1.0, cls="as-svg__cool"):
    pts = [(-44, 14), (-62, 10), (-54, -8), (-48, -22), (-32, -18), (-24, -40), (0, -36), (22, -38), (28, -20), (50, -24), (54, -4), (58, 14), (40, 14)]
    P = [(x + a * s, y + b * s) for a, b in pts]
    d = (f"M{f(P[0][0])} {f(P[0][1])} Q{f(P[1][0])} {f(P[1][1])} {f(P[2][0])} {f(P[2][1])} Q{f(P[3][0])} {f(P[3][1])} {f(P[4][0])} {f(P[4][1])} "
         f"Q{f(P[5][0])} {f(P[5][1])} {f(P[6][0])} {f(P[6][1])} Q{f(P[7][0])} {f(P[7][1])} {f(P[8][0])} {f(P[8][1])} "
         f"Q{f(P[9][0])} {f(P[9][1])} {f(P[10][0])} {f(P[10][1])} Q{f(P[11][0])} {f(P[11][1])} {f(P[12][0])} {f(P[12][1])} Z")
    return shape(d, cls)

def wavy_up(x, y0, y1, amp=4, w=2):
    pts = []
    for i in range(25):
        t = i / 24; yy = y0 + (y1 - y0) * t
        pts.append(f"{f(x + amp * math.sin(t * 4 * math.pi))} {f(yy)}")
    return f'<path d="M{" L".join(pts)}" class="as-svg__ink" stroke-width="{w}" stroke-dasharray="4 3"/>'

def crystal(x, y, r=8):
    out = ""
    for k in range(3):
        a = k * math.pi / 3
        out += line(x - r * math.cos(a), y - r * math.sin(a), x + r * math.cos(a), y + r * math.sin(a), 'stroke-width="2"')
    return out

def thermo(x, y, h=80, level=0.3):
    out = box(x - 7, y, 14, h, "as-svg__soft", 7) + disc(x, y + h + 6, 11, "as-svg__fill")
    out += f'<rect x="{f(x - 3)}" y="{f(y + h * (1 - level))}" width="6" height="{f(h * level + 4)}" class="as-svg__fill"/>'
    return out

def building(x, y, w=110, h=70, cls="as-svg__warm"):
    out = shape(f"M{x - 8} {y} L{x + w / 2} {y - 28} L{x + w + 8} {y} Z", "as-svg__soft") + box(x, y, w, h, cls, 2)
    for i in range(5):
        cx = x + 12 + i * (w - 24) / 4
        out += line(cx, y + 8, cx, y + h - 6, 'stroke-width="3"')
    return out

def calendar(x, y, w, h, top, bottom=None):
    out = box(x, y, w, h, "as-svg__soft", 6) + f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="6" class="as-svg__fill"/>' + line(x + 14, y - 6, x + 14, y + 8, 'stroke-width="3"') + line(x + w - 14, y - 6, x + w - 14, y + 8, 'stroke-width="3"')
    out += text(x + w / 2, y + h / 2 + 14, top, 17)
    if bottom: out += text(x + w / 2, y + h / 2 + 34, bottom, 16)
    return out

def barcode(x, y, w, h):
    widths = [3, 1, 2, 1, 1, 3, 2, 1, 1, 2, 3, 1, 2, 2, 1, 1, 3, 1, 2, 1, 1, 2, 3, 1]
    total = sum(widths) * 2; u = w / total; out = ""
    cx = x
    for i, wd in enumerate(widths):
        out += f'<rect x="{f(cx)}" y="{f(y)}" width="{f(wd * u)}" height="{f(h)}" class="as-svg__label"/>'
        cx += wd * u + (2 if i % 3 else 1) * u
    return box(x - 8, y - 8, w + 16, h + 16, "as-svg__soft", 4) + out

def scanner(x, y):
    return shape(f"M{x} {y} L{x + 50} {y - 14} L{x + 50} {y + 14} Z", "as-svg__fill") + box(x + 50, y - 16, 40, 32, "as-svg__warm", 6)

def ship(x, y, s=1.0):
    return shape(f"M{f(x - 30 * s)} {f(y)} L{f(x + 30 * s)} {f(y)} L{f(x + 20 * s)} {f(y + 14 * s)} L{f(x - 20 * s)} {f(y + 14 * s)} Z", "as-svg__warm") + line(x, y, x, y - 30 * s) + shape(f"M{f(x + 2)} {f(y - 28 * s)} L{f(x + 22 * s)} {f(y - 6)} L{f(x + 2)} {f(y - 6)} Z", "as-svg__soft")

def fish(x, y, s=1.0, cls="as-svg__fill"):
    return shape(f"M{f(x - 18 * s)} {f(y)} Q{f(x)} {f(y - 12 * s)} {f(x + 18 * s)} {f(y)} Q{f(x)} {f(y + 12 * s)} {f(x - 18 * s)} {f(y)} Z M{f(x - 18 * s)} {f(y)} L{f(x - 28 * s)} {f(y - 8 * s)} L{f(x - 28 * s)} {f(y + 8 * s)} Z", cls)

def doc_lines(x, y, w=80, h=46):
    out = box(x, y, w, h, "as-svg__soft", 4)
    for i in range(3):
        out += line(x + 10, y + 12 + i * 11, x + w - 10, y + 12 + i * 11)
    return out

def sea_band(y=70):
    d = f"M0 {y}"
    for i in range(8):
        d += f" q10 -8 20 0 t20 0"
    return shape(d + f" L320 200 L0 200 Z", "as-svg__cool")

def grass(x0, x1, y, n=10):
    out = ""
    for i in range(n):
        gx = x0 + (x1 - x0) * i / (n - 1)
        out += shape(f"M{f(gx - 4)} {y} Q{f(gx - 2)} {y - 22} {f(gx + 3)} {y - 34} Q{f(gx + 1)} {y - 18} {f(gx + 4)} {y} Z", "as-svg__fill")
    return out

# =================================================================== 30-12 cobre-chile (economía)
L = "cobre-chile"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Un podio: Chile en el primer lugar entre los países que más cobre sacan de sus minas",
   BG + box(120, 70, 80, 90, "as-svg__fill", 4) + box(40, 110, 80, 50, "as-svg__soft", 4) + box(200, 124, 80, 36, "as-svg__soft", 4) +
   text(160, 122, "1.º", 18) + text(160, 60, "Chile", 18) + text(160, 186, "el país que más cobre saca de sus minas", 15)),
 "c2": svg("Cuatro cualidades del cobre: conduce la electricidad, conduce el calor, se estira y moldea, y resiste la corrosión",
   BG + box(14, 14, 140, 80, "as-svg__warm") + box(166, 14, 140, 80, "as-svg__soft") + box(14, 106, 140, 80, "as-svg__soft") + box(166, 106, 140, 80, "as-svg__warm") +
   shape("M84 24 L70 50 L82 50 L74 70 L96 42 L84 42 L92 24 Z", "as-svg__sun") + text(84, 86, "electricidad", 16) +
   shape("M236 70 C222 62 224 46 236 30 C238 44 250 46 248 58 C252 52 252 46 250 42 C262 54 258 70 236 70 Z", "as-svg__fill") + text(236, 86, "calor", 16) +
   f'<path d="M30 140 Q50 124 70 140 T110 140 T140 140" class="as-svg__ink" stroke-width="5"/>' + text(84, 176, "se estira y moldea", 16) +
   shape("M236 118 L262 128 Q262 156 236 168 Q210 156 210 128 Z", "as-svg__fill") + text(236, 180, "no se corroe", 15)),
 "c4": svg("Producción de cobre de mina estimada para 2025: Chile unos 5,3 millones de toneladas y el mundo unos 23 millones",
   BG + text(160, 34, "producción de mina, 2025 (estimada)", 16) +
   box(20, 60, (280 * 5.3 / 23), 34, "as-svg__fill", 4) + text(90, 82, "Chile: 5,3 millones t", 16, "start") +
   box(20, 116, 280, 34, "as-svg__soft", 4) + text(160, 139, "mundo: 23 millones t", 16) + text(160, 182, "ningún otro país produjo tanto", 16)),
 "c5": svg("Reservas de cobre bajo tierra: Chile unos 180 millones de toneladas y el mundo unos 980 millones",
   BG + line(10, 56, 310, 56, 'stroke-width="3"') + text(160, 40, "reservas bajo tierra", 17) +
   box(30, 76, (260 * 180 / 980), 40, "as-svg__fill", 4) + text(90, 102, "Chile: 180 millones t", 16, "start") +
   box(30, 130, 260, 40, "as-svg__soft", 4) + text(160, 156, "mundo: 980 millones t", 16)),
 "c7": svg("Línea de tiempo: en 1964 comienza la chilenización del cobre y en 1971 el Congreso aprueba la nacionalización",
   BG + A + line(30, 100, 290, 100, 'stroke-width="3"') + disc(70, 100, 10, "as-svg__soft") + disc(250, 100, 10, "as-svg__fill") +
   text(70, 72, "1964", 18) + text(70, 134, "chilenización", 16) + text(250, 72, "1971", 18) + text(250, 134, "nacionalización", 16) +
   arrow(L, 92, 100, 222, 100, 2.5) + text(160, 176, "aprobada por votación unánime", 16)),
 "c8": svg("De cada 100 toneladas de cobre refinado que importa Estados Unidos, unas 68 vienen de Chile",
   BG + A + "".join(f'<rect x="{20 + (i % 10) * 13}" y="{40 + (i // 10) * 13}" width="10" height="10" rx="2" class="{"as-svg__fill" if i < 68 else "as-svg__soft"}"/>' for i in range(100)) +
   text(240, 70, "68 de 100", 18) + text(240, 96, "vienen", 16) + text(240, 116, "de Chile", 16) +
   text(160, 186, "cobre refinado que importa Estados Unidos", 15)),
}
LOTE.append(lesson(L, "Economía", "economia",
  "¿Por qué el cobre es tan importante para Chile?", "Un metal muy útil que Chile tiene en abundancia.",
  [card("c1", "portada", titulo="¿Por qué el cobre es tan importante para Chile?", texto="Chile es el país que más cobre saca de sus minas en el mundo. ¿Para qué sirve este metal y qué ha significado para el país?", fuentes=["usgs-mcs"]),
   card("c2", "idea", titulo="Un metal muy útil", texto="El cobre conduce muy bien la electricidad y el calor, se puede estirar y moldear, y resiste la corrosión. Por eso es uno de los grandes metales de la industria.", fuentes=["usgs-nmic"]),
   card("c3", "pregunta", pregunta="¿En qué se usa la mayor parte del cobre?", correctaId="a", opciones=[
     ("a", "En usos eléctricos, como cables, redes y aparatos", "¡Correcto! Los usos eléctricos suman cerca de tres cuartos de todo el cobre que se usa."),
     ("b", "En monedas", "No: la mayor parte va a usos eléctricos, como transmitir energía, cablear edificios y fabricar aparatos electrónicos."),
     ("c", "En joyas y adornos", "No: cerca de tres cuartos del cobre se destinan a usos eléctricos.")], fuentes=["usgs-nmic"]),
   card("c4", "idea", titulo="El primer productor del mundo", texto="Según estimaciones para 2025, las minas de Chile produjeron unos 5,3 millones de toneladas de cobre, de un total mundial de unos 23 millones. Ningún otro país produjo tanto.", fuentes=["usgs-mcs"]),
   card("c5", "idea", titulo="Mucho cobre bajo tierra", texto="Chile tiene además unos 180 millones de toneladas de reservas de cobre, de unos 980 millones en todo el mundo.", fuentes=["usgs-mcs"]),
   card("c6", "pregunta", pregunta="¿Cómo describe Memoria Chilena el papel del cobre en la economía chilena del siglo XX?", correctaId="b", opciones=[
     ("a", "Como un recurso sin importancia", "No: lo describe como la principal riqueza y recurso de exportación de Chile."),
     ("b", "Como la \"viga maestra\" de la economía", "¡Así es! Principal riqueza y recurso de exportación, fue la \"viga maestra\" de la economía en el siglo XX."),
     ("c", "Como un metal que Chile solo compraba", "No: era la principal riqueza y recurso de exportación chileno.")], fuentes=["mc-cobre"]),
   card("c7", "revelar", titulo="Las grandes minas", texto="En 1964 comenzó la \"chilenización del cobre\": Chile pasó a participar en la propiedad de la gran minería, asociado con capital extranjero. ¿Qué ocurrió después?",
        revelado="El 11 de julio de 1971, el Congreso aprobó por votación unánime la reforma constitucional que nacionalizó la gran minería del cobre.", fuentes=["mc-cobre"]),
   card("c8", "dato", texto="De cada 100 toneladas de cobre refinado que importa Estados Unidos, unas 68 vienen de Chile, según el Servicio Geológico de ese país.", fuentes=["usgs-mcs"])],
  ("El cobre y Chile", ["El cobre conduce muy bien la electricidad y el calor; la mayor parte se usa en aplicaciones eléctricas.",
                        "Chile es el país que más cobre extrae de sus minas y tiene grandes reservas.",
                        "Fue la \"viga maestra\" de la economía chilena en el siglo XX; en 1971 se nacionalizó la gran minería."]),
  [src("usgs-mcs", "U.S. Geological Survey", "Mineral Commodity Summaries 2026: Copper", "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf", "Tabla de producción mundial de mina y reservas; sección de importaciones",
       ["Producción de mina 2025 (estimada): Chile 5.300 miles de toneladas, la mayor de la tabla; mundo 23.000 miles de toneladas (redondeado)", "Reservas: Chile 180.000 miles de toneladas; mundo 980.000 miles de toneladas", "Fuentes de importación de cobre refinado de EE.UU.: Chile, 68 %"],
       ["c1", "c4", "c5", "c8"], HOY),
   src("usgs-nmic", "U.S. Geological Survey, National Minerals Information Center", "Copper Statistics and Information", "https://www.usgs.gov/centers/nmic/copper-statistics-and-information", "Texto introductorio",
       ["Por su alta ductilidad, maleabilidad, conductividad térmica y eléctrica y su resistencia a la corrosión, el cobre se ha convertido en un metal industrial principal", "Los usos eléctricos del cobre, incluida la transmisión y generación de energía, el cableado de edificios, las telecomunicaciones y los productos eléctricos y electrónicos, suman cerca de tres cuartos del uso total"],
       ["c2", "c3"], HOY),
   src("mc-cobre", "Memoria Chilena, Biblioteca Nacional de Chile", "La nacionalización de la gran minería del cobre (1964-1971)", "https://www.memoriachilena.gob.cl/602/w3-article-3622.html", "Presentación",
       ["El cobre, principal riqueza y recurso de exportación chileno, ha sido la \"viga maestra\" de la economía en el siglo XX", "La chilenización del cobre (1964) permitió la intervención chilena en la propiedad y dirección de la gran minería mediante la asociación con el capital extranjero", "El proceso culminó el 11 de julio de 1971, cuando el Congreso Nacional aprobó por votación unánime la enmienda constitucional"],
       ["c6", "c7"], HOY)]))

# =================================================================== 31-12 nubes-forman (geografía)
L = "nubes-forman"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Una nube flotando en el cielo y la pregunta de qué está hecha",
   BG + cloud(140, 90, 1.6, "as-svg__soft") + disc(270, 46, 20, "as-svg__sun") + text(160, 170, "¿de qué está hecha?", 18)),
 "c2": svg("El agua de una toalla mojada se evapora y se convierte en vapor de agua, un gas invisible",
   BG + line(20, 70, 300, 70, 'stroke-width="2"') + shape("M90 70 L170 70 L170 146 L160 152 L150 146 L140 152 L130 146 L120 152 L110 146 L100 152 L90 146 Z", "as-svg__cool") + disc(100, 70, 4, "as-svg__warm") + disc(160, 70, 4, "as-svg__warm") +
   wavy_up(110, 60, 22) + wavy_up(130, 60, 16) + wavy_up(150, 60, 22) + text(240, 110, "vapor de agua:", 16) + text(240, 130, "un gas invisible", 16) + text(130, 176, "toalla mojada", 16)),
 "c4": svg("Al enfriarse el aire, el vapor sobrante se convierte en gotitas de agua o en cristales de hielo",
   BG + A + thermo(40, 40, 90, 0.25) + arrow(L, 66, 50, 66, 120, 2.5) + text(40, 30, "aire frío", 16) +
   "".join(f'<circle cx="{x}" cy="{y}" r="2" class="as-svg__fill"/>' for x, y in [(110, 70), (124, 96), (104, 116), (130, 132), (118, 84)]) + text(118, 162, "vapor", 16) +
   arrow(L, 146, 100, 186, 100, 2.5) + drop(222, 78, 1.4) + drop(250, 98, 1.2) + crystal(226, 126, 10) + crystal(262, 136, 8) +
   text(240, 30, "gotitas", 16) + text(244, 172, "o hielo", 16)),
 "c5": svg("Cada gota de nube se forma sobre una partícula: polvo, sal del mar o ceniza de volcanes",
   BG + drop(110, 100, 7, "as-svg__cool") + disc(110, 116, 9, "as-svg__label") + text(110, 186, "una mota en el centro", 16) +
   text(250, 60, "polvo", 17) + text(250, 100, "sal del mar", 17) + text(250, 140, "ceniza", 17)),
 "c7": svg("Dentro de la nube, las gotitas se forman y se evaporan sin parar porque se mezcla aire seco",
   BG + A + cloud(160, 104, 1.8, "as-svg__soft") + drop(140, 98, 1) + drop(178, 104, 1) + drop(160, 120, 0.9) +
   arrow(L, 20, 104, 52, 104, 2.5) + text(42, 150, "aire seco", 16) + text(160, 30, "se forman y se evaporan", 16) + text(160, 186, "por eso cambian de forma", 16)),
 "c8": svg("Una nube a ras de suelo se llama niebla",
   BG + line(10, 160, 310, 160, 'stroke-width="3"') + box(40, 110, 50, 50, "as-svg__warm", 2) + shape("M34 112 L65 86 L96 112 Z", "as-svg__fill") +
   cloud(170, 148, 1.2, "as-svg__soft") + cloud(250, 150, 1.0, "as-svg__soft") + text(200, 60, "nube a ras de suelo", 17) + text(200, 84, "= niebla", 17)),
}
LOTE.append(lesson(L, "Ciencias de la Tierra", "geografia",
  "¿Cómo se forman las nubes?", "Vapor invisible que se enfría y se junta en gotitas.",
  [card("c1", "portada", titulo="¿Cómo se forman las nubes?", texto="Una nube parece flotar en el cielo como un copo de algodón. ¿De qué está hecha y cómo aparece?", fuentes=["nasa-nubes"]),
   card("c2", "idea", titulo="Agua invisible", texto="El agua de una toalla mojada se evapora y se convierte en vapor de agua, un gas invisible que queda en el aire.", fuentes=["nasa-nubes"]),
   card("c3", "pregunta", pregunta="¿Qué le pasa al aire cuando sube desde el suelo hacia lo alto de la atmósfera?", correctaId="a", opciones=[
     ("a", "Se expande y se enfría", "¡Correcto! Arriba hay menos presión: el aire se expande y se enfría."),
     ("b", "Se calienta cada vez más", "No: al subir, el aire se expande por la menor presión y se enfría."),
     ("c", "Se vuelve más pesado y baja", "No: al subir, se expande y se enfría. Es la forma más común en que el aire llega a formar nubes.")], fuentes=["noaa-nubes"]),
   card("c4", "idea", titulo="Del gas a la gotita", texto="Mientras más frío está el aire, menos vapor puede contener. Si se enfría lo suficiente, el vapor que sobra se convierte en gotitas de agua o en cristales de hielo.", fuentes=["nasa-nubes", "noaa-nubes"]),
   card("c5", "idea", titulo="Una semilla para cada gota", texto="Las gotitas se forman sobre partículas diminutas, como polvo, sal del mar o ceniza de volcanes. Cada gota de nube tiene una de estas motas en su centro.", fuentes=["nasa-nubes", "noaa-nubes"]),
   card("c6", "pregunta", pregunta="Entonces, ¿qué es una nube?", correctaId="c", opciones=[
     ("a", "Vapor de agua, que es invisible", "No: el vapor es invisible. La nube que vemos es un montón de gotitas o cristales de hielo."),
     ("b", "Humo que sube del suelo", "No: es una gran acumulación de gotitas de agua o de cristales de hielo."),
     ("c", "Un montón de gotitas de agua o cristales de hielo", "¡Exacto! Una gran acumulación de gotitas o cristales de hielo es una nube.")], fuentes=["nasa-nubes"]),
   card("c7", "revelar", titulo="Nubes que cambian", texto="Las nubes aparecen, desaparecen y cambian de forma. ¿Por qué no se quedan quietas?",
        revelado="El aire seco de alrededor se mezcla con la nube. Así, dentro de ella las gotitas se forman y se evaporan sin parar.", fuentes=["noaa-nubes"]),
   card("c8", "dato", texto="Cuando una nube se forma a ras de suelo, se llama niebla.", fuentes=["nasa-nubes"])],
  ("Las nubes", ["El agua se evapora y queda en el aire como vapor, un gas invisible.",
                 "Cuando el aire sube y se enfría, el vapor que sobra se convierte en gotitas o cristales de hielo.",
                 "Cada gotita se forma sobre una partícula diminuta; muchas juntas son una nube."]),
  [src("nasa-nubes", "NASA Science", "How Do Clouds Form?", "https://science.nasa.gov/kids/earth/how-do-clouds-form/", "Texto completo",
       ["Las nubes se crean cuando el vapor de agua, un gas invisible, se convierte en gotitas de agua líquida", "El agua de una toalla mojada pasa a ser un gas invisible llamado vapor de agua", "Mientras mayor es la temperatura o la presión, más vapor puede contener el aire; si el aire saturado se enfría, el exceso pasa a líquido o sólido (hielo)", "Partículas como polvo, cristales de sal del rocío marino o ceniza volcánica dan superficies donde el vapor se convierte en gotitas o cristales de hielo", "Una gran acumulación de gotitas o cristales de hielo es una nube", "Una nube a nivel del suelo se llama niebla"],
       ["c1", "c2", "c4", "c5", "c6", "c8"], HOY),
   src("noaa-nubes", "NOAA, National Weather Service (JetStream)", "How Clouds Form", "https://www.noaa.gov/jetstream/clouds/how-clouds-form", "Texto completo",
       ["La forma más común de saturación es el aire que sube desde la superficie y se enfría", "Al subir, el aire se expande por la menor presión y se enfría", "Cada gota de nube tiene una mota de tierra, polvo o un cristal de sal en su centro", "El aire seco se mezcla con la nube; hay condensación y evaporación continuas, y las nubes aparecen, desaparecen y cambian de forma"],
       ["c3", "c4", "c5", "c7"], HOY)]))

# =================================================================== 01-01 utm-chile (economía)
L = "utm-chile"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("La sigla UTM aparece en multas e impuestos de Chile",
   BG + box(90, 40, 140, 70, "as-svg__fill", 10) + text(160, 84, "UTM", 18) + doc_lines(30, 130) + doc_lines(210, 130) +
   text(70, 190, "multas", 16) + text(250, 190, "impuestos", 16) + text(160, 128, "?", 18)),
 "c2": svg("La UTM es una cantidad de dinero que sirve como medida o punto de referencia para los impuestos",
   BG + box(30, 70, 260, 44, "as-svg__warm", 4) + "".join(line(30 + i * 26, 70, 30 + i * 26, 70 + (18 if i % 5 else 30)) for i in range(11)) +
   text(160, 104, "UTM", 18) + text(160, 46, "Unidad Tributaria Mensual", 17) + text(160, 150, "una medida en pesos", 16) + text(160, 172, "para los impuestos", 16)),
 "c4": svg("Valor de la UTM publicado por el SII: 69.751 pesos en enero de 2026 y 72.802 pesos en diciembre de 2026",
   BG + box(50, (170 - 120 * 69751 / 72802), 80, (120 * 69751 / 72802), "as-svg__soft", 4) + box(190, 50, 80, 120, "as-svg__fill", 4) +
   line(30, 170, 290, 170, 'stroke-width="2"') + text(90, 40, "$69.751", 17) + text(230, 40, "$72.802", 17) +
   text(90, 190, "enero 2026", 16) + text(230, 190, "diciembre 2026", 16)),
 "c5": svg("Doce UTM forman una UTA; en diciembre de 2026 la UTA era de 873.624 pesos",
   BG + A + "".join(box(18 + (i % 4) * 32, 40 + (i // 4) * 32, 26, 26, "as-svg__soft", 4) for i in range(12)) + text(76, 154, "12 UTM", 17) +
   arrow(L, 152, 88, 186, 88, 2.5) + box(196, 48, 104, 80, "as-svg__fill", 8) + text(248, 96, "1 UTA", 18) +
   text(248, 154, "$873.624", 17) + text(248, 176, "diciembre 2026", 15)),
 "c7": svg("Para una sanción se usa la UTM vigente al aplicarla: doce veces esa UTM es la UTA de la sanción",
   BG + A + calendar(24, 44, 100, 90, "al aplicar", "la multa") + arrow(L, 132, 90, 168, 90, 2.5) +
   box(178, 60, 120, 60, "as-svg__warm", 8) + text(238, 96, "UTM vigente", 16) + text(160, 172, "12 × esa UTM = UTA de la sanción", 16)),
 "c8": svg("La UTM no tiene centavos: desde 50 centavos se sube al peso siguiente y bajo 50 centavos se descarta",
   BG + A + disc(70, 90, 44, "as-svg__sun") + text(70, 97, "$", 18) + text(70, 168, "solo pesos", 16) +
   text(220, 64, "50 centavos o más:", 16) + text(220, 86, "sube un peso", 16) + text(220, 124, "menos de 50:", 16) + text(220, 146, "se descarta", 16)),
}
LOTE.append(lesson(L, "Economía", "economia",
  "¿Qué es la UTM y para qué se usa?", "Una medida en pesos que se mantiene al día.",
  [card("c1", "portada", titulo="¿Qué es la UTM y para qué se usa?", texto="En las multas e impuestos de Chile aparece una sigla: UTM. ¿Qué significa y por qué no se escribe todo directamente en pesos?", fuentes=["sii-utm2026", "sii-multa"]),
   card("c2", "idea", titulo="Una medida en pesos", texto="UTM significa Unidad Tributaria Mensual. La ley la define como una cantidad de dinero que sirve como medida o punto de referencia para los impuestos.", fuentes=["sii-ct", "sii-utm2026"]),
   card("c3", "pregunta", pregunta="Según el Código Tributario, ¿cómo es el monto de la UTM?", correctaId="b", opciones=[
     ("a", "Fijo para siempre", "No: la ley dice que su monto está permanentemente actualizado."),
     ("b", "Permanentemente actualizado", "¡Correcto! Así no pierde valor con el tiempo como una cifra fija en pesos."),
     ("c", "Lo elige cada contribuyente", "No: su monto lo determina la ley y está permanentemente actualizado.")], fuentes=["sii-ct"]),
   card("c4", "idea", titulo="Cambia mes a mes", texto="El Servicio de Impuestos Internos publica el valor de la UTM de cada mes. En enero de 2026 era de $69.751 y en diciembre de 2026, de $72.802.", fuentes=["sii-utm2026"]),
   card("c5", "idea", titulo="La UTA", texto="La Unidad Tributaria Anual, o UTA, equivale a doce UTM. En diciembre de 2026 era de $873.624.", fuentes=["sii-utm2026", "sii-ct"]),
   card("c6", "pregunta", pregunta="Si alguien presenta fuera de plazo una declaración de impuesto sin movimiento, ¿cómo se fija la multa?", correctaId="a", opciones=[
     ("a", "Entre una UTM y una UTA", "¡Así es! Según el SII, esa multa va de una UTM a una UTA."),
     ("b", "Siempre en dólares", "No: se expresa en unidades tributarias, entre una UTM y una UTA."),
     ("c", "No tiene multa", "No: la multa va de una UTM a una UTA.")], fuentes=["sii-multa"]),
   card("c7", "revelar", titulo="Una multa que se pone al día", texto="Una multa fijada en UTM no queda escrita en pesos. ¿Qué valor se usa al cobrarla?",
        revelado="Se usa la UTM vigente al momento de aplicar la sanción. La UTA de una sanción se calcula multiplicando por doce esa UTM.", fuentes=["sii-ct"]),
   card("c8", "dato", texto="La UTM nunca tiene centavos: la ley ordena expresarla siempre en pesos. Si quedan 50 centavos o más, se sube al peso siguiente; si queda menos, se descartan.", fuentes=["sii-ct"])],
  ("La UTM", ["La UTM es una cantidad de dinero que sirve como medida para impuestos y multas.",
              "Su monto está permanentemente actualizado y el SII publica su valor cada mes.",
              "La UTA equivale a doce UTM; muchas multas se fijan entre una UTM y una UTA."]),
  [src("sii-ct", "Servicio de Impuestos Internos", "Código Tributario (DL 830), artículo 8, número 10", "https://www.sii.cl/normativa_legislacion/codigo_tributario.pdf", "Artículo 8, número 10 e inciso siguiente",
       ["Por unidad tributaria se entiende la cantidad de dinero cuyo monto, determinado por la ley y permanentemente actualizado, sirve como medida o como punto de referencia tributario", "Para las sanciones expresadas en unidades tributarias, la unidad tributaria anual es la que resulta de multiplicar por doce la unidad tributaria mensual vigente al momento de aplicarse la sanción", "La unidad tributaria mensual o anual se expresará siempre en pesos, despreciándose las cifras inferiores a cincuenta centavos y elevándose las iguales o mayores al entero superior"],
       ["c2", "c3", "c5", "c7", "c8"], HOY),
   src("sii-utm2026", "Servicio de Impuestos Internos", "UTM - UTA - IPC 2026", "https://www.sii.cl/valores_y_fechas/utm/utm2026.htm", "Tabla mensual y notas",
       ["UTM = Unidad Tributaria Mensual; UTA = Unidad Tributaria Anual (UTM x 12)", "UTM enero 2026: $69.751; UTM diciembre 2026: $72.802; UTA diciembre 2026: $873.624"],
       ["c1", "c2", "c4", "c5"], HOY),
   src("sii-multa", "Servicio de Impuestos Internos", "¿Cuál es la multa aplicable a una declaración de impuesto sin movimiento presentada fuera del plazo legal?", "https://www.sii.cl/preguntas_frecuentes/inf_general/001_043_1142.htm", "Respuesta",
       ["La multa se regula de una unidad tributaria mensual (UTM) a una unidad tributaria anual (UTA), según el N° 1 del artículo 97 del Código Tributario"],
       ["c1", "c6"], HOY)]))

# =================================================================== 02-01 codigo-barras (tecnología)
L = "codigo-barras"; A = arrow_def(L)
def pulses(x, y, w):
    pat = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1]; u = w / len(pat); d = f"M{f(x)} {y}"
    lvl = 0
    for i, p in enumerate(pat):
        ny = y - 20 if p else y
        d += f" L{f(x + i * u)} {f(ny)} L{f(x + (i + 1) * u)} {f(ny)}"
    return f'<path d="{d}" class="as-svg__ink" stroke-width="2.5"/>'
VIS[L] = {
 "c1": svg("Un lector de la caja ilumina un código de barras y suena un pitido",
   BG + barcode(40, 60, 120, 70) + scanner(196, 95) + f'<path d="M196 95 L170 70 L170 120 Z" class="as-svg__warm"/>' +
   text(270, 54, "¡bip!", 18) + text(160, 180, "¿qué pasó en ese instante?", 16)),
 "c2": svg("Las barras negras y blancas representan la fila de números impresa debajo",
   BG + A + barcode(60, 36, 200, 80) + "".join(box(62 + i * 17, 130, 13, 18, "as-svg__soft", 2) for i in range(12)) +
   text(160, 182, "la fila de números de abajo", 16)),
 "c4": svg("El lector ilumina el código; la luz que rebota llega a una célula fotoeléctrica, que la convierte en pulsos eléctricos",
   BG + A + barcode(20, 60, 70, 70) + arrow(L, 190, 76, 104, 76, 2.5) + arrow(L, 104, 112, 190, 112, 2.5) + text(148, 64, "luz", 16) + text(148, 136, "rebota", 16) +
   box(198, 70, 50, 50, "as-svg__fill", 8) + text(224, 150, "célula", 16) + text(224, 168, "fotoeléctrica", 15) + pulses(256, 104, 56) + text(286, 64, "pulsos", 16)),
 "c5": svg("Un circuito convierte los pulsos en dígitos y el computador busca en su registro de productos, precios y bodega",
   BG + A + pulses(14, 70, 60) + arrow(L, 82, 62, 112, 62, 2.5) + box(118, 44, 64, 36, "as-svg__warm", 6) + text(150, 68, "dígitos", 16) +
   arrow(L, 186, 62, 214, 62, 2.5) + box(220, 30, 84, 60, "as-svg__soft", 6) + box(236, 92, 52, 8, "as-svg__warm", 2) +
   text(160, 130, "registro del computador:", 16) + text(160, 154, "productos, precios", 16) + text(160, 176, "y cuánto queda en bodega", 16)),
 "c7": svg("Un código de 13 dígitos: 12 identifican el producto y el último es el dígito de control",
   BG + "".join(box(14 + i * 22.6, 70, 19, 34, "as-svg__fill" if i == 12 else "as-svg__soft", 3) for i in range(13)) +
   line(14, 118, 282, 118, 'stroke-width="2"') + text(148, 142, "12: el producto", 16) + text(296, 60, "control", 16, "end") + text(160, 182, "se calcula con los otros 12", 16)),
 "c8": svg("La primera compra con código de barras: 26 de junio de 1974, en Troy, Ohio, un paquete de chicles",
   BG + calendar(24, 40, 120, 104, "26 de junio", "de 1974") + box(190, 70, 100, 44, "as-svg__warm", 6) + "".join(line(200 + i * 14, 76, 200 + i * 14, 108) for i in range(6)) +
   text(240, 140, "chicles", 16) + text(240, 172, "Troy, Ohio", 16)),
}
LOTE.append(lesson(L, "Tecnología", "tecnologia",
  "¿Cómo lee un código de barras la caja del supermercado?", "Luz que rebota, pulsos eléctricos y un número.",
  [card("c1", "portada", titulo="¿Cómo lee un código de barras la caja del supermercado?", texto="Pasas un producto por la caja y suena un pitido. ¿Qué pasó en ese instante?", fuentes=["ets-barras"]),
   card("c2", "idea", titulo="Números hechos rayas", texto="Un código de barras representa, con barras negras y blancas, la fila de números impresa debajo. Está hecho para que una máquina lo lea rápido.", fuentes=["ets-barras"]),
   card("c3", "pregunta", pregunta="Cuando el lector ilumina el código, ¿qué zonas devuelven más luz?", correctaId="a", opciones=[
     ("a", "Las blancas", "¡Correcto! Las zonas blancas reflejan la mayor parte de la luz y las negras, la menor."),
     ("b", "Las negras", "Al revés: las negras reflejan muy poca luz y las blancas, la mayor parte."),
     ("c", "Todas por igual", "No: las blancas reflejan la mayor parte de la luz y las negras, la menor. Esa diferencia es la que se lee.")], fuentes=["ets-barras"]),
   card("c4", "idea", titulo="Luz que va y vuelve", texto="El lector ilumina el código con luz LED o láser. La luz que rebota llega a una célula fotoeléctrica, que la convierte en pulsos eléctricos según las franjas.", fuentes=["ets-barras"]),
   card("c5", "idea", titulo="De pulsos a un producto", texto="Un circuito transforma esos pulsos en dígitos y los envía a un computador. Allí hay un registro de los productos, sus precios y cuánto queda en bodega.", fuentes=["ets-barras"]),
   card("c6", "pregunta", pregunta="El código universal de productos (UPC) se diseñó para leerse con láser. ¿Desde qué dirección se puede escanear?", correctaId="c", opciones=[
     ("a", "Solo de izquierda a derecha", "No: se podía escanear desde cualquier dirección."),
     ("b", "Solo de arriba hacia abajo", "No: se podía escanear desde cualquier dirección."),
     ("c", "Desde cualquier dirección", "¡Así es! Se podía escanear en cualquier dirección con un láser.")], fuentes=["ibm-upc"]),
   card("c7", "revelar", titulo="El dígito que vigila", texto="En un código EAN de 13 dígitos, los primeros 12 identifican el producto. ¿Para qué está el último?",
        revelado="Es un dígito de control, que se calcula con los otros 12. Sirve para comprobar que el código esté bien compuesto: si la cuenta no cuadra, hay un error.", fuentes=["ou-ean", "gs1-control"]),
   card("c8", "dato", texto="La primera compra con un código de barras se escaneó el 26 de junio de 1974 en un supermercado de Troy, Ohio, en Estados Unidos. Era un paquete de chicles.", fuentes=["ibm-upc"])],
  ("El código de barras", ["Las barras negras y blancas representan un número.",
                           "El lector ilumina el código; las zonas blancas reflejan más luz y un sensor convierte eso en pulsos y dígitos.",
                           "El computador busca el número en su registro; el último dígito sirve para detectar errores."]),
  [src("ets-barras", "Explain that Stuff (Chris Woodford)", "How do barcodes and barcode scanners work?", "https://www.explainthatstuff.com/barcodescanners.html", "Secciones sobre códigos y lectores",
       ["Un código de barras representa con barras negras y blancas la fila de números impresa debajo; está diseñado para que los computadores lo lean rápido", "El cabezal ilumina el código con luz LED o láser; las zonas blancas reflejan la mayor parte de la luz y las negras la menor", "La luz reflejada llega a una célula fotoeléctrica, que genera pulsos que corresponden a las franjas", "Un circuito convierte los pulsos en dígitos y los envía a un computador, que lleva un registro de productos, precios y existencias"],
       ["c1", "c2", "c3", "c4", "c5"], HOY),
   src("ibm-upc", "IBM", "The UPC (IBM Heritage)", "https://www.ibm.com/history/upc", "Texto completo",
       ["El UPC podía escanearse en cualquier dirección con un láser", "El 26 de junio de 1974 se pasó el primer UPC en Marsh's Supermarket, en Troy, Ohio: un paquete de chicles"],
       ["c6", "c8"], HOY),
   src("ou-ean", "The Open University (OpenLearn)", "EAN-13 code and error detection", "https://www.open.edu/openlearn/mod/oucontent/view.php?id=66030&section=2.1", "Sección 2.1",
       ["Los primeros 12 dígitos identifican el artículo y se agrega un dígito de control", "Si el código es correcto, la cuenta da 0; si está mal, da otro valor"],
       ["c7"], HOY),
   src("gs1-control", "GS1", "Check Digit Calculator", "https://gs1.org/check-digit-calculator", "Texto de la página",
       ["El último dígito de un código es un dígito de control que asegura que el código esté correctamente compuesto; se calcula con los otros números"],
       ["c7"], HOY)]))

# =================================================================== 03-01 primera-junta (historia)
L = "primera-junta"; A = arrow_def(L)
def crown(x, y, s=1.0, cls="as-svg__sun"):
    return shape(f"M{f(x - 30 * s)} {f(y + 16 * s)} L{f(x - 30 * s)} {f(y - 10 * s)} L{f(x - 15 * s)} {f(y + 2 * s)} L{f(x)} {f(y - 18 * s)} L{f(x + 15 * s)} {f(y + 2 * s)} L{f(x + 30 * s)} {f(y - 10 * s)} L{f(x + 30 * s)} {f(y + 16 * s)} Z", cls)
def chair(x, y, cls="as-svg__soft"):
    return box(x - 16, y - 34, 32, 34, cls, 4) + box(x - 20, y, 40, 10, cls, 3) + line(x - 16, y + 10, x - 16, y + 28) + line(x + 16, y + 10, x + 16, y + 28)
VIS[L] = {
 "c1": svg("Santiago, septiembre de 1810: se forma un nuevo gobierno",
   BG + building(105, 70, 110, 70) + text(160, 172, "septiembre de 1810", 17) + text(160, 194, "Santiago", 15)),
 "c2": svg("1808: Napoleón invade España, toma cautivo al rey Fernando VII y pone en su lugar a José Bonaparte",
   BG + crown(80, 80, 1.2) + "".join(line(46 + i * 12, 54, 46 + i * 12, 124, 'stroke-width="3"') for i in range(6)) +
   text(80, 150, "Fernando VII,", 16) + text(80, 170, "cautivo", 16) + text(230, 60, "1808", 18) + text(230, 90, "Napoleón invade", 16) + text(230, 110, "España", 16) +
   text(230, 150, "en su lugar:", 16) + text(230, 170, "José Bonaparte", 16)),
 "c4": svg("El 18 de septiembre de 1810, unos 400 vecinos en el Consulado de Santiago aprueban por aclamación una Junta de Gobierno",
   BG + building(30, 60, 100, 70) + text(80, 152, "Consulado", 16) +
   "".join(disc(160 + (i % 6) * 24, 70 + (i // 6) * 24, 8, "as-svg__fill" if i % 2 else "as-svg__warm") for i in range(18)) +
   text(226, 160, "unos 400 vecinos", 16) + text(160, 30, "18 de septiembre de 1810", 17) + text(226, 186, "por aclamación", 16)),
 "c5": svg("Cinco integrantes en la Junta: la presidía Mateo de Toro y Zambrano",
   BG + chair(50, 90, "as-svg__fill") + chair(115, 90) + chair(170, 90) + chair(225, 90) + chair(280, 90) +
   text(50, 150, "presidente", 16) + text(197, 150, "y cuatro integrantes más", 16) + text(160, 182, "Mateo de Toro y Zambrano presidía", 16)),
 "c7": svg("Medidas de la Junta: reglamento electoral, convocatoria a un Congreso Nacional y puertos abiertos al libre comercio",
   BG + box(28, 50, 70, 60, "as-svg__warm", 4) + box(52, 44, 22, 8, "as-svg__ink", 2) + text(63, 136, "reglamento", 16) + text(63, 156, "electoral", 16) +
   building(128, 66, 64, 44) + text(160, 136, "Congreso", 16) + text(160, 156, "Nacional", 16) +
   ship(258, 90, 1.0) + text(258, 136, "puertos", 16) + text(258, 156, "abiertos", 16)),
 "c8": svg("El Primer Congreso Nacional se instaló en Santiago el 4 de julio de 1811",
   BG + calendar(24, 44, 120, 104, "4 de julio", "de 1811") + building(186, 84, 100, 64) + text(236, 172, "Primer Congreso", 16) + text(236, 192, "Nacional", 15)),
}
LOTE.append(lesson(L, "Historia", "historia",
  "¿Qué fue la Primera Junta Nacional de Gobierno de 1810?", "El día en que comenzó el camino hacia la independencia.",
  [card("c1", "portada", titulo="¿Qué fue la Primera Junta Nacional de Gobierno de 1810?", texto="En septiembre de 1810 se formó en Santiago un nuevo gobierno. ¿Por qué nació y qué hizo?", fuentes=["mc-junta", "bcn-1810"]),
   card("c2", "idea", titulo="Un rey cautivo", texto="En 1808, Napoleón invadió España, tomó cautivo al rey Fernando VII y puso en su lugar a José Bonaparte.", fuentes=["mc-junta", "bcn-1810"]),
   card("c3", "pregunta", pregunta="Al principio, ¿cómo reaccionaron en Chile ante la prisión del rey?", correctaId="a", opciones=[
     ("a", "Con lealtad hacia el rey preso", "¡Correcto! La primera reacción fue de absoluta lealtad hacia Fernando VII."),
     ("b", "Declarando de inmediato la independencia", "No: la primera reacción fue de absoluta lealtad hacia el rey preso."),
     ("c", "Apoyando a José Bonaparte", "No: en Chile la reacción fue de lealtad hacia Fernando VII, el rey preso.")], fuentes=["mc-junta"]),
   card("c4", "idea", titulo="El cabildo abierto", texto="El 18 de septiembre de 1810, unos 400 vecinos se reunieron en el edificio del Consulado de Santiago. Allí se aprobó, por aclamación, una Junta de Gobierno.", fuentes=["bcn-1810", "mc-junta"]),
   card("c5", "idea", titulo="Quiénes la formaban", texto="La presidía Mateo de Toro y Zambrano. La integraban también el obispo José Antonio Martínez de Aldunate, Fernando Márquez de la Plata, Juan Martínez de Rozas e Ignacio de la Carrera.", fuentes=["mc-junta"]),
   card("c6", "pregunta", pregunta="¿La Junta declaró la independencia de Chile?", correctaId="b", opciones=[
     ("a", "Sí, ese mismo día", "No: sus integrantes juraron fidelidad a Fernando VII. Pero la Junta marca el inicio del proceso de independencia."),
     ("b", "No, pero dio inicio al proceso de independencia", "¡Así es! Juró fidelidad al rey, y a la vez fue una primera forma de autogobierno."),
     ("c", "No, porque nunca llegó a gobernar", "No: sí gobernó. No declaró la independencia, pero dio inicio a ese proceso.")], fuentes=["bcn-1810", "mc-junta"]),
   card("c7", "revelar", titulo="Lo que hizo la Junta", texto="La Junta debía gobernar mientras el rey estuviera cautivo. ¿Qué medidas tomó?",
        revelado="Redactó el primer reglamento electoral, convocó a un Congreso Nacional y abrió al libre comercio los puertos de Valdivia, Talcahuano, Valparaíso y Coquimbo.", fuentes=["bcn-1810", "mc-congreso"]),
   card("c8", "dato", texto="El Primer Congreso Nacional, convocado por la Junta, se instaló en Santiago el 4 de julio de 1811.", fuentes=["bcn-1810"])],
  ("La Primera Junta de 1810", ["Nació porque el rey Fernando VII estaba cautivo de Napoleón.",
                                "El 18 de septiembre de 1810, un cabildo abierto aprobó una Junta presidida por Mateo de Toro y Zambrano.",
                                "Juró fidelidad al rey, pero inició el proceso de independencia y convocó al primer Congreso."]),
  [src("mc-junta", "Memoria Chilena, Biblioteca Nacional de Chile", "Primera Junta de Gobierno (1810)", "https://www.memoriachilena.gob.cl/602/w3-article-593.html", "Presentación",
       ["En 1808 Napoleón invadió España y tomó cautivo al rey Fernando VII, poniendo en su lugar a José Bonaparte", "La reacción inicial fue de absoluta lealtad hacia el monarca preso", "Cabildo abierto del 18 de septiembre de 1810 con unos cuatrocientos ciudadanos", "Integrantes: Mateo de Toro y Zambrano (presidente), José Antonio Martínez de Aldunate (vicepresidente, obispo de Santiago), Fernando Márquez de la Plata, Juan Martínez de Rozas e Ignacio de la Carrera", "El cabildo dio inicio al proceso de la Independencia, aun cuando primaba el deseo de conservar la soberanía del rey"],
       ["c1", "c2", "c3", "c4", "c5", "c6"], HOY),
   src("bcn-1810", "Biblioteca del Congreso Nacional de Chile", "Periodo 1810-1811", "https://www.bcn.cl/historiapolitica/hitos_periodo/detalle_periodo.html?per=1810-1811", "Introducción y cronología del periodo",
       ["En 1808, la invasión francesa al territorio español y el apresamiento del rey Fernando VII por Napoleón Bonaparte", "Reunidos alrededor de 400 vecinos notables en el edificio del Consulado de Santiago, se aprobó por aclamación el establecimiento de una Junta de Gobierno", "Sus integrantes juran obediencia y fidelidad al rey Fernando VII; la instalación marca el inicio del proceso de independencia, como primera forma de autogobierno", "La Junta redactó el primer reglamento electoral, convocó al Primer Congreso Nacional y abrió al comercio libre los puertos de Valdivia, Talcahuano, Valparaíso y Coquimbo", "El periodo va hasta la instauración del primer Congreso Nacional, el 4 de julio de 1811"],
       ["c1", "c2", "c4", "c6", "c7", "c8"], HOY),
   src("mc-congreso", "Memoria Chilena, Biblioteca Nacional de Chile", "Primer Congreso Nacional", "https://www.memoriachilena.gob.cl/602/w3-article-93013.html", "Presentación",
       ["Tras el cabildo abierto de septiembre de 1810 se crearon la Junta de Gobierno y las juntas provinciales para gobernar mientras el rey Fernando VII estuviera cautivo"],
       ["c7"], HOY)]))

# =================================================================== 04-01 rocio-manana (física)
L = "rocio-manana"; A = arrow_def(L)
def car_roof(x, y):
    return shape(f"M{x} {y + 40} L{x + 20} {y} L{x + 110} {y} L{x + 130} {y + 40} Z", "as-svg__warm") + box(x - 10, y + 40, 150, 26, "as-svg__fill", 6)
VIS[L] = {
 "c1": svg("En la mañana, el pasto y el techo de un auto aparecen cubiertos de gotitas",
   BG + grass(20, 130, 150, 9) + car_roof(170, 76) + "".join(drop(x, y, 0.6) for x, y in [(36, 118), (70, 112), (104, 120), (200, 70), (240, 70), (276, 70)]) +
   disc(40, 40, 16, "as-svg__sun") + text(160, 186, "¿de dónde salió el agua?", 16)),
 "c2": svg("El punto de rocío: la temperatura a la que hay que enfriar el aire para que su vapor se convierta en gotas",
   BG + A + thermo(60, 30, 100, 0.7) + dash(40, 96, 300, 96) + text(200, 86, "punto de rocío", 17) + arrow(L, 96, 40, 96, 90, 2.5) + text(140, 50, "se enfría", 16, "start") +
   drop(200, 130, 1.3) + drop(236, 136, 1.1) + drop(268, 128, 1.2) + text(234, 178, "gotas", 16)),
 "c3": svg("Una superficie más fría que el punto de rocío del aire que la toca: el vapor se condensa en gotitas sobre ella",
   BG + A + box(30, 120, 260, 30, "as-svg__cool", 4) + text(160, 176, "superficie más fría", 16) +
   "".join(f'<circle cx="{x}" cy="{y}" r="2" class="as-svg__fill"/>' for x, y in [(60, 50), (110, 70), (160, 44), (210, 66), (260, 52), (90, 90), (240, 92)]) + text(160, 30, "aire con vapor", 16) +
   arrow(L, 130, 80, 130, 106, 2) + arrow(L, 190, 80, 190, 106, 2) + drop(70, 114, 0.7) + drop(130, 114, 0.7) + drop(190, 114, 0.7) + drop(250, 114, 0.7)),
 "c5": svg("El rocío suele formarse con tiempo calmo, el de los sistemas de alta presión",
   BG + line(70, 60, 70, 160, 'stroke-width="3"') + shape("M70 62 L86 66 L86 104 L70 100 Z", "as-svg__fill") + grass(150, 290, 160, 8) +
   text(220, 60, "tiempo calmo", 17) + text(220, 86, "alta presión", 16) + text(70, 186, "sin viento", 16)),
 "c7": svg("En algunos climas, el rocío de una noche puede llegar a medio milímetro de agua",
   BG + A + box(30, 120, 260, 30, "as-svg__warm", 2) + box(30, 112, 260, 8, "as-svg__cool", 2) + text(160, 60, "hasta medio milímetro", 17) + text(160, 84, "en una noche", 16) + text(160, 178, "en algunos climas", 16)),
 "c8": svg("Un vaso con agua fría se cubre de gotitas: el vapor del aire se condensa sobre su superficie fría",
   BG + shape("M110 40 L210 40 L200 170 L120 170 Z", "as-svg__soft") + box(116, 90, 88, 76, "as-svg__cool", 2) +
   "".join(drop(x, y, 0.6) for x, y in [(118, 60), (204, 70), (122, 110), (200, 130), (124, 150), (196, 156)]) +
   text(160, 30, "vaso con agua fría", 16) + text(266, 100, "vapor", 16) + text(266, 120, "condensado", 16)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Por qué se forma el rocío en las mañanas?", "El vapor del aire se condensa sobre superficies frías.",
  [card("c1", "portada", titulo="¿Por qué se forma el rocío en las mañanas?", texto="Algunas mañanas, el pasto y el techo de los autos amanecen cubiertos de gotitas, aunque no llovió. ¿De dónde salió esa agua?", fuentes=["mo-rocio"]),
   card("c2", "idea", titulo="El punto de rocío", texto="El aire lleva vapor de agua. El punto de rocío es la temperatura a la que hay que enfriar el aire para que ese vapor se convierta en gotas.", fuentes=["psu-rocio", "nws-rocio"]),
   card("c3", "idea", titulo="Superficies que se enfrían", texto="El rocío se forma cuando una superficie se enfría hasta quedar más fría que el punto de rocío del aire que tiene al lado. Entonces el vapor se condensa en gotitas sobre ella.", fuentes=["mo-rocio", "nws-rocio"]),
   card("c4", "pregunta", pregunta="¿Dónde se forma el rocío con más facilidad?", correctaId="b", opciones=[
     ("a", "Dentro de una casa calefaccionada", "No: se forma más fácil en superficies que no reciben calor desde el suelo, como el pasto o el techo de un auto."),
     ("b", "En superficies que no reciben calor desde el suelo, como el pasto o el techo de un auto", "¡Correcto! Esas superficies se enfrían con más facilidad."),
     ("c", "Sobre una piedra caliente", "No: el rocío necesita una superficie más fría que el punto de rocío del aire.")], fuentes=["mo-rocio"]),
   card("c5", "idea", titulo="Mejor sin viento", texto="Por lo general, el rocío se forma con tiempo calmo, el que acompaña a los sistemas de alta presión.", fuentes=["mo-rocio"]),
   card("c6", "pregunta", pregunta="Si el punto de rocío está bajo cero, ¿qué se forma en vez de rocío?", correctaId="a", opciones=[
     ("a", "Escarcha", "¡Así es! El vapor pasa directamente a hielo y se forma escarcha."),
     ("b", "Lluvia", "No: se forma escarcha, porque el vapor pasa directamente a hielo."),
     ("c", "Granizo", "No: sobre las superficies se forma escarcha, porque el vapor pasa directamente a hielo.")], fuentes=["psu-rocio"]),
   card("c7", "revelar", titulo="Una capa delgadísima", texto="¿Cuánta agua puede dejar el rocío en una sola noche?",
        revelado="En algunos climas, hasta medio milímetro.", fuentes=["mo-rocio"]),
   card("c8", "dato", texto="Un vaso con agua fría se cubre de gotitas por la misma razón: el vapor del aire se condensa sobre su superficie fría.", fuentes=["psu-rocio"])],
  ("El rocío", ["El punto de rocío es la temperatura a la que el vapor del aire se convierte en gotas.",
                "El rocío aparece cuando una superficie queda más fría que el punto de rocío del aire que la toca.",
                "Si el punto de rocío está bajo cero, en vez de rocío se forma escarcha."]),
  [src("mo-rocio", "Met Office (Reino Unido)", "Dew", "https://weather.metoffice.gov.uk/learn-about/weather/types-of-weather/temperature/dew", "Texto completo",
       ["El rocío son pequeñas gotas de agua que aparecen en hojas o pasto en la mañana o la tarde", "Se forma cuando una superficie se enfría a una temperatura más baja que el punto de rocío del aire que tiene al lado", "Se forma más fácilmente en superficies que no conducen calor desde el suelo, como el pasto y el techo de los autos", "Suele formarse con el tiempo calmo de los sistemas de alta presión", "En algunos climas puede formarse hasta 0,5 mm de rocío en una noche"],
       ["c1", "c3", "c4", "c5", "c7"], HOY),
   src("nws-rocio", "NOAA, National Weather Service (Lincoln, Illinois)", "What is Dewpoint?", "https://www.weather.gov/ilx/swop-springtopics3", "Texto completo",
       ["El punto de rocío es una medida de cuánta humedad contiene la atmósfera", "Con la saturación, el vapor de agua se condensa en gotas", "Cuando la temperatura de la superficie baja hasta el punto de rocío se forma rocío o escarcha sobre el pasto, a menudo temprano en la mañana"],
       ["c2", "c3"], HOY),
   src("psu-rocio", "Penn State University, METEO 101", "Making Do with Dew Points", "https://courses.ems.psu.edu/meteo101/node/1947", "Texto completo",
       ["El punto de rocío es la temperatura aproximada a la que hay que enfriar el vapor de agua para que se condense en gotas", "Cuando el punto de rocío es menor que 32 °F (0 °C), se forma escarcha por depósito en lugar de rocío", "En un vaso con agua fría, la parte más fría permite que crezcan gotitas por condensación neta"],
       ["c2", "c6", "c8"], HOY)]))

# =================================================================== 05-01 nino-nina (geografía)
L = "nino-nina"; A = arrow_def(L)
def pacific(wind="normal", up="normal"):
    out = BG + A + box(10, 70, 40, 100, "as-svg__warm", 4) + box(270, 70, 40, 100, "as-svg__warm", 4) + text(30, 190, "Asia", 15) + text(290, 190, "Sudamérica", 15, "end")
    out += f'<rect x="50" y="100" width="220" height="70" class="as-svg__cool"/>' + line(50, 100, 270, 100, 'stroke-width="2"')
    warm_w = {"normal": 110, "nino": 200, "nina": 80}[wind]
    out += f'<path d="M50 100 L50 {130 if wind != "nino" else 120} L{50 + warm_w} {104} L{50 + warm_w} 100 Z" class="as-svg__sun"/>'
    return out
VIS[L] = {
 "c1": svg("El océano Pacífico, donde nacen El Niño y La Niña, dos patrones del clima",
   BG + sea_band() + text(160, 44, "océano Pacífico", 18) + text(90, 150, "El Niño", 17) + text(230, 150, "La Niña", 17) + text(160, 186, "pueden cambiar el tiempo en el mundo", 15)),
 "c2": svg("Lo normal: los alisios soplan hacia el oeste y llevan agua cálida hacia Asia; frente a Sudamérica sube agua fría",
   pacific("normal") + arrow(L, 250, 60, 90, 60, 3) + text(170, 46, "alisios", 16) + text(110, 140, "agua cálida", 15) +
   arrow(L, 250, 166, 250, 108, 3) + text(214, 148, "agua fría", 15, "end")),
 "c4": svg("Con El Niño, los alisios se debilitan, sube menos agua fría y el Pacífico ecuatorial queda más cálido",
   pacific("nino") + arrow(L, 230, 60, 170, 60, 1.5) + text(160, 40, "alisios débiles", 16) + text(150, 140, "más cálido", 16) +
   dash(250, 166, 250, 132, 2) + cross(250, 140, 6)),
 "c5": svg("Con La Niña, los alisios soplan más fuerte, empujan más agua cálida hacia Asia, sube más agua fría y el Pacífico queda más frío",
   pacific("nina") + arrow(L, 260, 56, 70, 56, 5) + text(170, 40, "alisios más fuertes", 16) + text(90, 126, "cálida", 15) +
   arrow(L, 200, 166, 200, 108, 4) + arrow(L, 245, 166, 245, 108, 4) + text(150, 150, "más fría", 15)),
 "c7": svg("Pescadores sudamericanos lo llamaron El Niño de Navidad, porque el agua cálida llegaba a su punto máximo cerca de diciembre",
   BG + sea_band(130) + ship(90, 120, 1.1) + calendar(190, 40, 110, 80, "diciembre") + text(160, 186, "El Niño de Navidad", 17)),
 "c8": svg("Con El Niño, frente al norte de Sudamérica cambian la cantidad de peces y el lugar donde están",
   BG + A + sea_band(60) + fish(80, 110, 1.1) + fish(150, 140, 0.9) + fish(230, 106, 1.0) + arrow(L, 160, 110, 196, 110, 2) +
   text(160, 186, "cambian cantidad y lugar", 16) + text(160, 44, "agua más cálida", 16)),
}
LOTE.append(lesson(L, "Ciencias de la Tierra", "geografia",
  "¿Qué son El Niño y La Niña?", "Dos patrones del Pacífico que cambian el clima del mundo.",
  [card("c1", "portada", titulo="¿Qué son El Niño y La Niña?", texto="Son dos patrones del clima que nacen en el océano Pacífico y pueden cambiar el tiempo en todo el mundo. ¿Cómo funcionan?", fuentes=["noaa-ninonina"]),
   card("c2", "idea", titulo="Lo normal", texto="Normalmente, los vientos alisios soplan hacia el oeste por el ecuador y llevan agua cálida desde Sudamérica hacia Asia. Frente a Sudamérica, en cambio, sube agua fría desde lo profundo.", fuentes=["noaa-ninonina"]),
   card("c3", "pregunta", pregunta="¿Qué les pasa a los vientos alisios durante El Niño?", correctaId="a", opciones=[
     ("a", "Se debilitan", "¡Correcto! Con El Niño, los alisios se debilitan."),
     ("b", "Soplan más fuerte que nunca", "No: eso ocurre con La Niña. Con El Niño, los alisios se debilitan."),
     ("c", "Desaparecen para siempre", "No: solo se debilitan durante un tiempo.")], fuentes=["noaa-ninonina"]),
   card("c4", "idea", titulo="El Niño", texto="Con El Niño, los alisios se debilitan y el agua fría sube menos o deja de subir. El Pacífico ecuatorial queda más cálido de lo normal.", fuentes=["noaa-ninonina", "psl-enso"]),
   card("c5", "idea", titulo="La Niña, lo opuesto", texto="Con La Niña, los alisios soplan aún más fuerte y empujan más agua cálida hacia Asia. Sube más agua fría y el Pacífico ecuatorial queda más frío de lo normal.", fuentes=["noaa-ninonina", "psl-enso"]),
   card("c6", "pregunta", pregunta="¿Cada cuánto ocurren El Niño y La Niña?", correctaId="c", opciones=[
     ("a", "Todos los años, en la misma fecha", "No: ocurren en promedio cada dos a siete años, y no siguen un calendario fijo."),
     ("b", "Una vez por siglo", "No: son mucho más frecuentes, en promedio cada dos a siete años."),
     ("c", "En promedio, cada dos a siete años, sin un calendario fijo", "¡Así es! Ocurren en promedio cada dos a siete años, pero no de forma regular.")], fuentes=["noaa-ninonina"]),
   card("c7", "revelar", titulo="¿Por qué \"El Niño\"?", texto="El nombre lo pusieron pescadores sudamericanos que notaron, hace siglos, que a veces el agua estaba inusualmente cálida. ¿A qué niño se refiere?",
        revelado="Al Niño de Navidad: lo llamaron \"El Niño de Navidad\" porque ese calentamiento suele llegar a su punto máximo cerca de diciembre.", fuentes=["noaa-ninonina"]),
   card("c8", "dato", texto="El agua más cálida también afecta la vida del mar: durante El Niño cambian la cantidad de peces y el lugar donde están frente al norte de Sudamérica.", fuentes=["noaa-elnino"])],
  ("El Niño y La Niña", ["Son patrones opuestos del clima que nacen en el océano Pacífico tropical.",
                         "Con El Niño los alisios se debilitan y el Pacífico se calienta; con La Niña soplan más fuerte y se enfría.",
                         "Ocurren en promedio cada dos a siete años y pueden cambiar el tiempo en todo el mundo."]),
  [src("noaa-ninonina", "NOAA, National Ocean Service", "What are El Niño and La Niña?", "https://oceanservice.noaa.gov/facts/ninonina.html", "Texto completo",
       ["El Niño y La Niña son patrones climáticos del océano Pacífico que pueden afectar el tiempo en todo el mundo", "Normalmente, los alisios soplan hacia el oeste por el ecuador, llevando agua cálida de Sudamérica hacia Asia, y sube agua fría desde las profundidades (afloramiento)", "Durante El Niño los alisios se debilitan y el afloramiento se debilita o se detiene", "Durante La Niña los alisios son aún más fuertes y empujan más agua cálida hacia Asia; el afloramiento aumenta", "Ocurren en promedio cada dos a siete años, sin un calendario regular", "Pescadores sudamericanos notaron en el siglo XVII periodos de agua inusualmente cálida; lo llamaron El Niño de Navidad porque suele alcanzar su máximo cerca de diciembre"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c7"], HOY),
   src("psl-enso", "NOAA, Physical Sciences Laboratory", "ENSO 101", "https://www.psl.noaa.gov/enso/enso_101.html", "Texto completo",
       ["El Niño se caracteriza por temperaturas del océano inusualmente cálidas en el Pacífico ecuatorial; La Niña, por temperaturas inusualmente frías en esa región"],
       ["c4", "c5"], HOY),
   src("noaa-elnino", "NOAA", "Understanding El Niño", "https://www.noaa.gov/understanding-el-nino", "Texto completo",
       ["Las aguas más cálidas y las corrientes alteradas durante El Niño cambian la distribución y la abundancia de peces y otras especies frente a la costa norte de Sudamérica"],
       ["c8"], HOY)]))

# Agrega las ilustraciones a la portada y a las tarjetas idea, revelar y dato.
for L_ in LOTE:
    for c in L_["tarjetas"]:
        if c["tipo"] in ("portada", "idea", "revelar", "dato"):
            c["visual"] = VIS[L_["id"]][c["id"]]

if __name__ == "__main__":
    for L_ in LOTE:
        validate_visuals(L_)
        assert len(L_["tarjetas"]) == 8 and len(L_["resumen"]["puntos"]) == 3, L_["id"]
        assert sum(c["tipo"] == "pregunta" for c in L_["tarjetas"]) == 2, L_["id"]
        for c in L_["tarjetas"]:
            for s in re.findall(r'font-size="([0-9.]+)"', c.get("visual", "")):
                assert 15 <= float(s) <= 18, (L_["id"], c["id"], s)
    for lid, rev, sha in write("lote12", LOTE):
        print(f"{lid} r{rev}  {sha[:12]}")
