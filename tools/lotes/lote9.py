# Lote 9 (opción A, 02-12-2026): 7 lecciones nuevas en tarjetas (esquema 2.0), del 09-12 al 15-12-2026.
# Producidas por Claude bajo la delegación de Max del 20-10-2026. Fuentes abiertas y comprobadas el 02-12-2026.
# Cada ilustración muestra solo lo que dice el texto de su tarjeta.
# Salida: borradores/lote9/
import os, sys, math, re
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "visuales"))
from almanaque_lib import card, src, lesson, write, validate_visuals
from svgkit import svg, BG, arrow_def, arrow, text, waves, f

HOY = "2026-12-02"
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

def check(x, y, s=10):
    return f'<path d="M{x - s} {y} L{x - s / 3} {y + s * 0.7} L{x + s} {y - s * 0.8}" class="as-svg__ink" stroke-width="3"/>'

def star(x, y, r=7, cls="as-svg__sun"):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{f(x + rr * math.cos(a))},{f(y + rr * math.sin(a))}")
    p = " ".join(pts)
    return f'<polygon points="{p}" class="{cls}"/><polygon points="{p}" class="as-svg__ink"/>'

def dot(x, y, r=2, cls="as-svg__fill"):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" class="{cls}"/>'

def wavy(x0, y0, x1, y1, n=5, amp=5):
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
    pts = []
    for i in range(n * 8 + 1):
        t = i / (n * 8); s = amp * math.sin(t * n * 2 * math.pi)
        pts.append(f"{f(x0 + dx * t + px * s)} {f(y0 + dy * t + py * s)}")
    return f'<path d="M{" L".join(pts)}" class="as-svg__ink" stroke-width="2"/>'

def tear(x, y, s=1.0):
    d = f"M{f(x)} {f(y - 9 * s)} C{f(x + 6 * s)} {f(y - 1 * s)} {f(x + 6 * s)} {f(y + 6 * s)} {f(x)} {f(y + 6 * s)} C{f(x - 6 * s)} {f(y + 6 * s)} {f(x - 6 * s)} {f(y - 1 * s)} {f(x)} {f(y - 9 * s)} Z"
    return shape(d, "as-svg__cool")

# =================================================================== 09-12 iva-boleta (economía)
L = "iva-boleta"; A = arrow_def(L)
def receipt(x, y, w=96, h=130, title="boleta"):
    zig = "".join(f" L{f(x + w - i * w / 8)} {f(y + h + (5 if i % 2 else 0))}" for i in range(9))
    d = f"M{x} {y} L{x + w} {y} L{x + w} {y + h}{zig} Z"
    out = shape(d, "as-svg__warm") + text(x + w / 2, y + 22, title, 16)
    for i in range(3):
        out += line(x + 12, y + 36 + i * 14, x + w - 12, y + 36 + i * 14)
    return out
VIS[L] = {
 "c1": svg("Una boleta: su precio total ya trae el IVA incluido",
   BG + A + receipt(40, 26, 104, 140) + text(92, 108, "precio", 16) + box(56, 116, 72, 28, "as-svg__fill", 6) + text(92, 136, "IVA", 16) +
   arrow(L, 200, 134, 134, 134, 2) + text(240, 60, "¿cuánto es?", 17) + text(250, 100, "va", 16) + text(250, 120, "incluido", 16)),
 "c2": svg("El IVA es un recargo del 19 por ciento que se suma al precio que fija el vendedor",
   BG + A + box(20, 70, 170, 50, "as-svg__warm", 6) + text(105, 101, "precio del vendedor", 15) +
   box(196, 70, 44, 50, "as-svg__fill", 6) + text(218, 101, "19%", 15) +
   text(218, 150, "IVA:", 16) + text(218, 170, "un recargo", 16) + text(160, 46, "se suma", 17)),
 "c3": svg("En la factura el IVA aparece por separado; en la boleta va incluido en el precio",
   BG + receipt(30, 24, 110, 136, "factura") + text(85, 186, "IVA por separado", 15) +
   box(42, 108, 86, 20, "as-svg__soft", 4) + box(42, 132, 86, 20, "as-svg__fill", 4) + text(85, 147, "IVA", 15) +
   receipt(180, 24, 110, 136, "boleta") + box(186, 108, 98, 44, "as-svg__soft", 4) + text(235, 128, "precio con", 15) + text(235, 146, "IVA incluido", 15)),
 "c5": svg("Un total de 5.950 pesos dividido por 1,19 da 5.000 pesos sin impuesto; los 950 que faltan son el IVA",
   BG + A + box(20, 30, 280, 40, "as-svg__warm", 6) + text(160, 56, "total: $5.950", 17) +
   arrow(L, 160, 74, 160, 100, 2) + text(214, 92, "÷ 1,19", 16) +
   box(20, 108, 216, 40, "as-svg__soft", 6) + text(128, 134, "sin impuesto: $5.000", 16) +
   box(240, 108, 60, 40, "as-svg__fill", 6) + text(270, 134, "$950", 15) +
   text(270, 172, "IVA", 16) + text(120, 180, "la diferencia es el IVA", 15)),
 "c7": svg("La tasa del IVA subió de 18 a 19 por ciento a partir del 1 de octubre de 2003, por la Ley 19.888",
   BG + A + line(30, 160, 290, 160, 'stroke-width="2"') + box(50, 100, 90, 60, "as-svg__warm", 4) + text(95, 134, "18%", 18) +
   box(180, 88, 90, 72, "as-svg__fill", 4) + text(225, 128, "19%", 18) + arrow(L, 142, 120, 176, 112, 2) +
   text(225, 182, "desde el 1-10-2003", 15) + text(160, 40, "Ley 19.888", 17)),
 "c8": svg("En cada etapa, la empresa paga cada mes la diferencia entre el IVA de sus ventas, el débito fiscal, y el IVA de sus compras, el crédito fiscal",
   BG + A + box(110, 22, 100, 34, "as-svg__warm", 6) + text(160, 45, "empresa", 16) +
   arrow(L, 60, 104, 116, 60, 2) + text(60, 124, "IVA compras", 15) + text(60, 142, "crédito fiscal", 15) +
   arrow(L, 204, 60, 260, 104, 2) + text(260, 124, "IVA ventas", 15) + text(260, 142, "débito fiscal", 15) +
   text(160, 90, "cada mes:", 15) + box(84, 160, 152, 30, "as-svg__fill", 6) + text(160, 181, "paga la diferencia", 15)),
}
LOTE.append(lesson(L, "Economía cotidiana", "economia",
  "¿Cómo se calcula el IVA de una boleta?", "En la boleta, el 19% de IVA ya viene dentro del precio.",
  [card("c1", "portada", titulo="¿Cómo se calcula el IVA de una boleta?", texto="El precio de una boleta ya trae el IVA incluido. ¿Cuánto es ese impuesto y cómo se saca la cuenta?", fuentes=["sii-oficio"]),
   card("c2", "idea", titulo="Un recargo del 19%", texto="El IVA es un recargo del 19% que se suma al precio que fija el vendedor de un bien o servicio.", fuentes=["sii-educa"]),
   card("c3", "idea", titulo="Boleta y factura", texto="En la factura, el IVA se escribe por separado. En la boleta, en cambio, va incluido en el precio.", fuentes=["sii-oficio"]),
   card("c4", "pregunta", pregunta="Una boleta dice $1.190 en total. ¿Cuánto de eso es IVA?", correctaId="b", opciones=[
     ("a", "$226, el 19% de $1.190", "No: el 19% se calcula sobre el precio sin impuesto, que es $1.000. El IVA es $190."),
     ("b", "$190", "¡Exacto! El precio sin impuesto es $1.000, y el 19% de $1.000 son $190: en total, $1.190."),
     ("c", "$119", "No: el precio sin impuesto es $1.000, y el 19% de $1.000 son $190.")], fuentes=["sii-educa"]),
   card("c5", "idea", titulo="El truco: dividir por 1,19", texto="Para sacar el IVA de una boleta, divide el total por 1,19: así obtienes el valor sin impuesto. La diferencia con el total es el IVA. Por ejemplo, $5.950 son $5.000 más $950 de IVA.", fuentes=["sii-educa"]),
   card("c6", "pregunta", pregunta="¿Quién soporta finalmente el IVA?", correctaId="a", opciones=[
     ("a", "El consumidor final", "¡Así es! El impuesto se traslada por la cadena de venta y lo soporta, al final, el consumidor."),
     ("b", "Solo la fábrica que hizo el producto", "No: el impuesto se traslada por la cadena hasta el consumidor final, que es quien lo soporta."),
     ("c", "El banco con que se paga", "No: lo soporta el consumidor final.")], fuentes=["sii-educa"]),
   card("c7", "revelar", titulo="¿Siempre fue 19%?", texto="¿El IVA en Chile siempre ha sido de 19%?",
        revelado="No. La Ley 19.888 lo subió de 18% a 19% a partir del 1 de octubre de 2003.", fuentes=["sii-oficio"]),
   card("c8", "dato", texto="El IVA se genera en cada etapa de la venta. Cada mes, las empresas restan al IVA de sus ventas (débito fiscal) el IVA de sus compras (crédito fiscal), y pagan la diferencia.", fuentes=["sii-educa"])],
  ("El IVA de una boleta", ["El IVA es un recargo del 19% sobre el precio que fija el vendedor.",
                            "En la boleta va incluido: si divides el total por 1,19, obtienes el valor sin impuesto.",
                            "Lo soporta el consumidor final, aunque se genera en cada etapa de la venta."]),
  [src("sii-educa", "Servicio de Impuestos Internos (SII Educa)", "Tipos de impuestos: ¿Cuáles son los impuestos que pagamos en Chile?", "https://www.sii.cl/siieduca/aprende-con-nosotros/tipos-de-impuestos-en-chile.html", "Secciones Clasificación de los impuestos y Principales Impuestos Indirectos",
       ["IVA: recargo del 19% al monto del precio final determinado por el vendedor de un bien o servicio", "El impuesto actúa en cadena, trasladándose desde el vendedor al comprador; el consumidor final es quien lo soporta", "El monto a pagar surge de la diferencia entre el débito fiscal (impuestos recargados en las ventas de un mes) y el crédito fiscal (impuesto recargado en las facturas de compras)", "Cálculo propio: un precio sin impuesto de $1.000 más 19% ($190) da $1.190; el 19% de $1.190 sería $226,10", "Cálculo propio: $5.950 ÷ 1,19 = $5.000; $5.950 − $5.000 = $950, que es el 19% de $5.000"],
       ["c2", "c4", "c5", "c6", "c8"], HOY),
   src("sii-oficio", "Servicio de Impuestos Internos", "Oficio N° 1.500, de 30-03-2004: interpretación de la Ley N° 19.888, que aumentó la tasa del IVA de 18% a 19%", "https://www.sii.cl/pagina/jurisprudencia/adminis/2004/ventas/ja702.htm", "Puntos 3 y 4",
       ["El artículo 14 del D.L. N° 825, modificado por la Ley N° 19.888, establece una tasa de IVA de 19% a contar del 1 de octubre de 2003", "La Ley N° 19.888 aumentó la tasa del IVA de 18% a 19%", "Artículo 69 del D.L. N° 825: el impuesto deberá indicarse separadamente en las facturas; tratándose de boletas, el impuesto deberá incluirse en el precio"],
       ["c1", "c3", "c7"], HOY)]))

# =================================================================== 10-12 cruz-del-sur (astronomía)
L = "cruz-del-sur"; A = arrow_def(L)
def crux(x, y, s=1.0, rot=0.0):
    """Cruz del Sur: cabeza arriba, pie abajo, brazos a los lados y una quinta estrella fuera de simetría."""
    pts = [(0, -24, 6), (0, 22, 7), (-15, -2, 6), (13, -6, 5), (7, 8, 3.5)]
    c, sn = math.cos(rot), math.sin(rot)
    return "".join(star(x + s * (px * c - py * sn), y + s * (px * sn + py * c), r * s) for px, py, r in pts)
def horizon(y=170):
    return f'<rect x="0" y="{y}" width="320" height="{200 - y}" class="as-svg__warm"/>' + line(0, y, 320, y, 'stroke-width="2"')
VIS[L] = {
 "c1": svg("La Cruz del Sur en el cielo austral y una línea que baja hasta el horizonte, donde está el sur",
   BG + A + horizon(162) + crux(110, 52, 1.1) + dash(110, 80, 110, 128) + arrow(L, 110, 128, 110, 156, 2) +
   text(110, 186, "sur", 17) + text(240, 50, "cielo austral", 16) + text(250, 110, "sin brújula", 15)),
 "c2": svg("Las cinco estrellas brillantes de la Cruz del Sur; una queda fuera de la simetría y la cruz es algo irregular",
   BG + A + crux(110, 100, 2.2) + dash(110, 47, 110, 148, 1.5) + dash(77, 96, 139, 87, 1.5) +
   text(240, 70, "cinco estrellas", 16) + text(240, 90, "brillantes", 16) +
   arrow(L, 220, 136, 132, 120, 2) + text(250, 150, "una fuera de", 15) + text(250, 168, "la simetría", 15)),
 "c3": svg("El polo sur celeste es un punto imaginario justo encima del sur; aunque la Cruz cambia de posición, su pie siempre apunta a ese punto",
   BG + A + horizon(170) + '<circle cx="160" cy="92" r="6" class="as-svg__ink" stroke-dasharray="3 3"/>' +
   dash(160, 100, 160, 168) + text(160, 190, "sur", 16) + text(160, 70, "polo sur celeste", 16) +
   crux(60, 70, 0.9, -0.95) + dash(76, 82, 148, 90, 1.5) +
   crux(262, 70, 0.9, 0.95) + dash(246, 82, 172, 90, 1.5) +
   text(60, 130, "otra época", 15) + text(262, 130, "otra época", 15)),
 "c5": svg("Se prolonga el eje largo de la Cruz, de la cabeza al pie, unas cuatro veces y media hasta el polo sur celeste, y desde ahí se baja una línea vertical al horizonte: ahí está el sur",
   BG + A + horizon(172) + crux(60, 40, 0.7, -0.55) + dash(68, 54, 200, 128) +
   '<circle cx="204" cy="130" r="6" class="as-svg__ink" stroke-dasharray="3 3"/>' + arrow(L, 204, 138, 204, 168, 2) +
   text(204, 192, "sur", 16) + text(110, 126, "4,5 veces", 16) + text(258, 120, "polo sur", 15) + text(258, 138, "celeste", 15)),
 "c7": svg("Las dos Punteras se unen con una línea; desde su mitad sale otra en ángulo recto que corta el eje de la Cruz cerca del polo sur celeste",
   BG + A + crux(70, 60, 0.8) + dash(70, 78, 70, 168) +
   star(239.7, 40.6, 6) + star(260.3, 79.4, 5) + line(239.7, 40.6, 260.3, 79.4) +
   dash(250, 60, 76.2, 151.7) + '<circle cx="70" cy="155" r="6" class="as-svg__ink" stroke-dasharray="3 3"/>' +
   text(268, 112, "Punteras", 15) + text(176, 180, "polo sur celeste", 15) + text(108, 36, "Cruz", 15)),
 "c8": svg("La Cruz del Sur aparece en las banderas de cinco países: Australia, Brasil, Nueva Zelanda, Papúa Nueva Guinea y Samoa",
   BG + "".join(box(14 + i * 60, 60, 52, 36, "as-svg__soft", 2) + crux(40 + i * 60, 78, 0.32) for i in range(5)) +
   text(160, 130, "en 5 banderas", 17) + text(160, 156, "Australia, Brasil, Nueva Zelanda,", 15) +
   text(160, 176, "Papúa Nueva Guinea y Samoa", 15)),
}
LOTE.append(lesson(L, "Astronomía", "astronomia",
  "¿Cómo ayuda la Cruz del Sur a encontrar el sur?", "Su eje largo apunta a un punto del cielo que está justo encima del sur.",
  [card("c1", "portada", titulo="¿Cómo ayuda la Cruz del Sur a encontrar el sur?", texto="La Cruz del Sur es una constelación del cielo austral. Con ella se puede encontrar el sur, aun sin brújula. ¿Cómo?", fuentes=["brit-crux", "abc-sur"]),
   card("c2", "idea", titulo="Cinco estrellas brillantes", texto="La Cruz del Sur tiene cinco estrellas brillantes. Una queda fuera de la simetría, así que la cruz es algo irregular.", fuentes=["brit-crux"]),
   card("c3", "idea", titulo="El polo sur celeste", texto="Es un punto imaginario del cielo, justo encima del sur. Aunque la Cruz cambia de lugar en el cielo durante el año, su pie siempre apunta hacia ese punto.", fuentes=["abc-sur"]),
   card("c4", "pregunta", pregunta="Para llegar al polo sur celeste se prolonga el eje largo de la Cruz, de la cabeza al pie. ¿Cuántas veces su largo?", correctaId="b", opciones=[
     ("a", "Media vez", "No: hay que ir bastante más lejos, unas cuatro veces y media el largo de la Cruz."),
     ("b", "Unas cuatro veces y media", "¡Exacto! Ese punto, en una zona oscura del cielo, es el polo sur celeste."),
     ("c", "Unas cuarenta veces", "No tanto: basta con unas cuatro veces y media el largo de la Cruz.")], fuentes=["teara-cruz"]),
   card("c5", "idea", titulo="Del cielo al horizonte", texto="Desde el polo sur celeste, imagina una línea vertical que baja hasta el horizonte. Ahí está el sur.", fuentes=["teara-cruz", "abc-sur"]),
   card("c6", "pregunta", pregunta="¿Desde dónde se puede ver la Cruz del Sur?", correctaId="b", opciones=[
     ("a", "Solo desde la Antártica", "No: se ve desde mucho más lejos, desde el sur de unos 30° de latitud norte."),
     ("b", "Desde el sur de unos 30° de latitud norte, como el norte de África o Florida", "¡Así es! Chile está mucho más al sur de esa latitud, así que desde aquí se puede ver."),
     ("c", "Desde cualquier lugar de la Tierra", "No: solo se ve desde el sur de unos 30° de latitud norte, como el norte de África o Florida.")], fuentes=["brit-crux"]),
   card("c7", "revelar", titulo="Otro método: las Punteras", texto="Junto a la Cruz brillan dos estrellas llamadas las Punteras. ¿Cómo ayudan a encontrar el sur?",
        revelado="Se imagina una línea entre las dos Punteras y, desde su mitad, otra en ángulo recto. Donde esa línea corta el eje largo de la Cruz está, más o menos, el polo sur celeste.", fuentes=["teara-cruz", "abc-sur"]),
   card("c8", "dato", texto="La Cruz del Sur aparece en las banderas de Australia, Brasil, Nueva Zelanda, Papúa Nueva Guinea y Samoa.", fuentes=["brit-crux"])],
  ("La Cruz del Sur", ["Es una constelación de cinco estrellas brillantes del cielo austral.",
                       "Prolongando su eje largo unas cuatro veces y media se llega al polo sur celeste.",
                       "Desde ese punto, una línea vertical hasta el horizonte marca el sur."]),
  [src("brit-crux", "Encyclopaedia Britannica", "Crux (constellation)", "https://www.britannica.com/place/Crux", "Texto principal",
       ["Crux es una constelación del cielo austral, visible solo desde el sur de unos 30° de latitud norte (la latitud del norte de África y Florida)", "Aparece en las banderas de Australia, Brasil, Nueva Zelanda, Papúa Nueva Guinea y Samoa", "Tiene cinco estrellas brillantes, una mal ubicada desde el punto de vista de la simetría, por lo que la forma de la cruz es algo irregular", "También se la llama Cruz del Sur (Southern Cross)"],
       ["c1", "c2", "c6", "c8"], HOY),
   src("teara-cruz", "Te Ara, Enciclopedia de Nueva Zelanda (Ministerio de Cultura y Patrimonio)", "Navigating by the Southern Cross", "https://teara.govt.nz/en/diagram/7486/navigating-by-the-southern-cross", "Texto del diagrama",
       ["Método 1: trazar una línea imaginaria de la parte superior a la inferior de la cruz y extenderla 4,5 veces; ese punto es el polo sur celeste; bajar una línea vertical hasta el horizonte: ahí está el sur", "Método 3: imaginar una línea que une las Punteras; desde su mitad, trazar otra en ángulo recto hasta que corte la línea del eje largo de la Cruz; el cruce es la ubicación aproximada del polo sur celeste"],
       ["c4", "c5", "c7"], HOY),
   src("abc-sur", "ABC Science (Australian Broadcasting Corporation)", "Find south using the stars", "https://www.abc.net.au/science/archive/articles/2009/07/27/3169018.htm", "Texto completo",
       ["El polo sur celeste es un punto imaginario del cielo situado directamente sobre el sur", "Desde el polo sur celeste se mira hacia abajo, al horizonte, y se encuentra el sur", "Las Punteras son estrellas de la constelación vecina, Centauro; la línea perpendicular desde la mitad de la línea que las une corta el eje de la Cruz en el polo sur celeste", "Aunque la Cruz del Sur se mueve por el cielo durante el año, su pie siempre apunta al polo sur celeste, lo que es útil si se perdió la brújula"],
       ["c1", "c3", "c5", "c7"], HOY)]))

# =================================================================== 11-12 ampolleta-led (tecnología)
L = "ampolleta-led"; A = arrow_def(L)
def bulb(cx, cy, r=40, cls="as-svg__soft"):
    d = (f"M{f(cx - r * 0.45)} {f(cy + r * 0.85)} C{f(cx - r * 0.5)} {f(cy + r * 0.55)} {f(cx - r)} {f(cy + r * 0.35)} {f(cx - r)} {f(cy - r * 0.2)} "
         f"A{r} {r} 0 0 1 {f(cx + r)} {f(cy - r * 0.2)} C{f(cx + r)} {f(cy + r * 0.35)} {f(cx + r * 0.5)} {f(cy + r * 0.55)} {f(cx + r * 0.45)} {f(cy + r * 0.85)} Z")
    base = box(cx - r * 0.45, cy + r * 0.85, r * 0.9, r * 0.45, "as-svg__warm", 3)
    return shape(d, cls) + base
def rays(cx, cy, r0, r1, n=8, start=0.0):
    return "".join(line(cx + r0 * math.cos(start + i * 2 * math.pi / n), cy + r0 * math.sin(start + i * 2 * math.pi / n),
                        cx + r1 * math.cos(start + i * 2 * math.pi / n), cy + r1 * math.sin(start + i * 2 * math.pi / n), 'stroke-width="2"') for i in range(n))
VIS[L] = {
 "c1": svg("Una ampolleta LED encendida: luz blanca brillante, larga duración y poco gasto de energía",
   BG + bulb(90, 92, 46, "as-svg__soft") + box(78, 86, 24, 14, "as-svg__fill", 3) +
   rays(90, 80, 56, 70, 7, math.pi * 1.07) +
   text(236, 66, "luz blanca", 16) + text(236, 102, "dura mucho", 16) + text(236, 138, "poca energía", 16)),
 "c2": svg("Ampolleta incandescente: la corriente calienta un filamento hasta que brilla; la mayor parte de la electricidad se vuelve calor y solo una pequeña parte, luz",
   BG + A + bulb(80, 86, 44, "as-svg__soft") + '<path d="M66 100 L72 84 L78 100 L84 84 L90 100 L94 90" class="as-svg__ink" stroke-width="2.5"/>' +
   text(80, 30, "filamento caliente", 15) +
   shape("M140 72 L218 62 L216 52 L242 66 L220 82 L219 74 L141 88 Z", "as-svg__fill") +
   text(282, 64, "calor", 17) + text(282, 82, "(la mayor", 15) + text(282, 100, "parte)", 15) +
   arrow(L, 140, 118, 228, 142, 2) + text(266, 150, "luz", 17) + text(266, 168, "(poca)", 15)),
 "c3": svg("Un LED por dentro: capas de semiconductor; los electrones de una capa y los huecos de otra se encuentran en la capa del medio y se produce luz",
   BG + A + box(30, 40, 170, 34, "as-svg__soft", 4) + box(30, 78, 170, 30, "as-svg__fill", 4) + box(30, 112, 170, 34, "as-svg__soft", 4) +
   "".join(dot(50 + i * 30, 57, 4, "as-svg__label") for i in range(5)) +
   "".join(f'<circle cx="{50 + i * 30}" cy="129" r="4" class="as-svg__ink"/>' for i in range(5)) +
   text(115, 30, "electrones", 15) + text(115, 168, "huecos", 15) + text(115, 98, "se encuentran", 15) +
   wavy(206, 93, 268, 93, 3, 5) + arrow(L, 268, 93, 284, 93, 2) + text(270, 74, "luz", 17) +
   text(260, 130, "semi-", 15) + text(260, 148, "conductor", 15)),
 "c5": svg("Un LED da luz de casi un solo color; para luz blanca, se cubre con un fósforo o se mezclan LED rojo, verde y azul",
   BG + A + box(20, 70, 50, 34, "as-svg__fill", 4) + text(45, 126, "LED", 15) + box(20, 56, 50, 12, "as-svg__sun", 3) +
   text(45, 44, "fósforo", 15) + arrow(L, 74, 70, 96, 70, 2) + text(130, 76, "blanca", 16) +
   line(160, 20, 160, 180, 'stroke-dasharray="4 4"') + text(160, 196, "o bien", 15) +
   disc(196, 60, 14, "as-svg__warm") + disc(234, 60, 14, "as-svg__fill") + disc(272, 60, 14, "as-svg__cool") +
   text(196, 100, "rojo", 15) + text(234, 120, "verde", 15) + text(272, 100, "azul", 15) +
   arrow(L, 234, 128, 234, 150, 2) + text(234, 174, "luz blanca", 16)),
 "c7": svg("Los LED rojos y verdes existían hace décadas; faltaba el azul para lograr luz blanca, y el LED azul eficiente recibió el Nobel de Física 2014",
   BG + A + disc(50, 80, 22, "as-svg__warm") + text(50, 124, "rojo", 15) + disc(110, 80, 22, "as-svg__fill") + text(110, 124, "verde", 15) +
   f'<circle cx="170" cy="80" r="22" class="as-svg__cool"/><circle cx="170" cy="80" r="26" class="as-svg__ink" stroke-dasharray="4 3"/>' + text(170, 124, "azul", 16) +
   arrow(L, 200, 80, 236, 80, 2) + text(272, 86, "blanca", 16) +
   text(80, 40, "hace décadas", 15) + text(170, 40, "faltaba", 15) + text(160, 176, "Nobel de Física 2014", 17)),
 "c8": svg("El LED que produce la luz no es más grande que un grano de arena",
   BG + A + bulb(70, 90, 44, "as-svg__soft") + box(64, 92, 12, 8, "as-svg__fill", 2) + arrow(L, 120, 96, 88, 96, 2) +
   '<path d="M178 104 L188 92 L202 94 L208 106 L198 116 L184 114 Z" class="as-svg__warm"/><path d="M178 104 L188 92 L202 94 L208 106 L198 116 L184 114 Z" class="as-svg__ink"/>' +
   box(232, 96, 14, 10, "as-svg__fill", 2) + text(194, 140, "grano", 15) + text(239, 140, "LED", 15) +
   text(226, 40, "no más grande que", 16) + text(226, 60, "un grano de arena", 16)),
}
LOTE.append(lesson(L, "Tecnología", "tecnologia",
  "¿Cómo funciona una ampolleta LED?", "Un pequeño semiconductor convierte la electricidad directamente en luz.",
  [card("c1", "portada", titulo="¿Cómo funciona una ampolleta LED?", texto="Las ampolletas LED dan una luz blanca brillante, duran mucho y gastan poca energía. ¿Cómo lo logran?", fuentes=["nobel-prensa"]),
   card("c2", "idea", titulo="La ampolleta de antes", texto="En una ampolleta incandescente, la corriente calienta un filamento hasta que brilla. La mayor parte de la electricidad se vuelve calor y solo una pequeña parte, luz.", fuentes=["nobel-divulgacion"]),
   card("c3", "idea", titulo="Luz directa de un semiconductor", texto="Un LED tiene capas de material semiconductor. La corriente empuja electrones desde una capa y \"huecos\" desde otra; cuando se encuentran en la capa del medio, se produce luz.", fuentes=["nobel-divulgacion"]),
   card("c4", "pregunta", pregunta="¿De qué depende el color de la luz de un LED?", correctaId="a", opciones=[
     ("a", "Del material semiconductor que se usa", "¡Exacto! El color depende por completo del semiconductor."),
     ("b", "Del color del plástico que lo cubre", "No: depende por completo del material semiconductor."),
     ("c", "De cuánta corriente recibe", "No: el color depende por completo del material semiconductor.")], fuentes=["nobel-divulgacion"]),
   card("c5", "idea", titulo="¿Y la luz blanca?", texto="Un LED da luz de casi un solo color. Para lograr luz blanca, se cubre con un fósforo que la transforma, o se mezcla la luz de LED rojos, verdes y azules.", fuentes=["doe-led"]),
   card("c6", "pregunta", pregunta="Una ampolleta incandescente típica dura unas 1.000 horas. ¿Cuánto se espera que dure un buen LED blanco?", correctaId="c", opciones=[
     ("a", "Unas 500 horas", "No: dura mucho más. Se espera que un buen LED blanco dure de 30.000 a 50.000 horas, o más."),
     ("b", "Lo mismo, unas 1.000 horas", "No: se espera que un buen LED blanco dure de 30.000 a 50.000 horas, o más."),
     ("c", "De 30.000 a 50.000 horas, o más", "¡Así es! Duran muchísimo más que una incandescente.")], fuentes=["doe-led"]),
   card("c7", "revelar", titulo="Un Nobel por el azul", texto="Los LED rojos y verdes existían hace décadas. ¿Qué faltaba para lograr lámparas de luz blanca?",
        revelado="El azul. Crear un LED azul eficiente fue un desafío durante tres décadas, y sus inventores recibieron el Premio Nobel de Física 2014.", fuentes=["nobel-prensa"]),
   card("c8", "dato", texto="El LED que produce la luz no es más grande que un grano de arena.", fuentes=["nobel-divulgacion"])],
  ("La ampolleta LED", ["Una ampolleta incandescente convierte la mayor parte de la electricidad en calor.",
                        "En un LED, electrones y huecos se encuentran en un semiconductor y producen luz directamente.",
                        "La luz blanca se logra con un fósforo o mezclando rojo, verde y azul; el LED azul fue clave."]),
  [src("nobel-prensa", "Real Academia Sueca de Ciencias (NobelPrize.org)", "The Nobel Prize in Physics 2014: press release", "https://www.nobelprize.org/prizes/physics/2014/press-release/", "Comunicado del 7 de octubre de 2014",
       ["El Premio Nobel de Física 2014 se otorgó a Isamu Akasaki, Hiroshi Amano y Shuji Nakamura por la invención de diodos emisores de luz azul eficientes, que permitieron fuentes de luz blanca brillantes y de bajo consumo", "Los diodos rojos y verdes existían hace tiempo, pero sin luz azul no se podían crear lámparas blancas", "El LED azul fue un desafío durante tres décadas", "Las lámparas LED blancas emiten una luz blanca brillante, duran mucho y son eficientes en energía"],
       ["c1", "c7"], HOY),
   src("nobel-divulgacion", "Real Academia Sueca de Ciencias (NobelPrize.org)", "Blue LEDs – Filling the world with new light (Popular Science Background, 2014)", "https://www.nobelprize.org/uploads/2018/06/popular-physicsprize2014.pdf", "Páginas 1 a 3: Saving energy and resources y Creating light in a semiconductor",
       ["Un LED consiste en varias capas de materiales semiconductores; en él la electricidad se convierte directamente en luz", "En otras fuentes de luz la mayor parte de la electricidad se convierte en calor y solo una pequeña parte en luz; en las ampolletas incandescentes la corriente calienta un filamento hasta que brilla", "El voltaje lleva electrones desde la capa n y huecos desde la capa p a la capa activa, donde se recombinan y se emite luz", "El color (longitud de onda) de la luz depende por completo del material semiconductor", "El LED no es más grande que un grano de arena"],
       ["c2", "c3", "c4", "c8"], HOY),
   src("doe-led", "Departamento de Energía de EE. UU.", "LED Basics", "https://www.energy.gov/cmei/ssl/led-basics", "Introducción y Frequently Asked Questions (How long do LEDs last?)",
       ["Los LED emiten luz casi monocromática, no son fuentes de luz blanca por sí mismos", "La luz blanca se logra con conversión por fósforo, mezclando LED monocromáticos (por ejemplo rojo, verde y azul) o con un método híbrido", "Se espera que los productos LED blancos de buena calidad tengan una vida útil de 30.000 a 50.000 horas o más", "Una lámpara incandescente típica dura unas 1.000 horas"],
       ["c5", "c6"], HOY)]))

# =================================================================== 12-12 via-lactea (astronomía)
L = "via-lactea"; A = arrow_def(L)
def spiral(cx, cy, r=70, flat=1.0):
    out = f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{f(r * flat)}" class="as-svg__warm"/>'
    for k in range(2):
        pts = []
        for i in range(40):
            t = i / 39; a = k * math.pi + t * 2.6 * math.pi * 0.62; rr = 10 + t * (r - 12)
            pts.append(f"{f(cx + rr * math.cos(a))} {f(cy + rr * math.sin(a) * flat)}")
        out += f'<path d="M{" L".join(pts)}" class="as-svg__ink" stroke-width="3"/>'
    out += f'<ellipse cx="{cx}" cy="{cy}" rx="{f(r * 0.18)}" ry="{f(r * 0.18 * flat)}" class="as-svg__fill"/>'
    return out
def sky_band():
    return ('<path d="M0 120 C80 60 200 30 320 40 L320 80 C210 72 100 100 0 160 Z" class="as-svg__warm"/>' +
            "".join(dot(x, y, 1.6, "as-svg__label") for x, y in [(40, 128), (70, 110), (96, 96), (130, 82), (150, 70), (176, 66), (210, 56), (240, 52), (262, 60), (290, 50), (118, 98), (196, 70)]))
VIS[L] = {
 "c1": svg("Una franja lechosa de estrellas cruza todo el cielo de una noche oscura",
   BG + sky_band() + '<rect x="0" y="168" width="320" height="32" class="as-svg__fill"/>' + line(0, 168, 320, 168, 'stroke-width="2"') +
   "".join(star(x, y, 4) for x, y in [(30, 40), (260, 130), (200, 150), (60, 80)]) +
   text(160, 140, "franja lechosa", 17) + text(160, 190, "noche oscura", 15)),
 "c2": svg("Una galaxia: estrellas, gas y polvo unidos por la gravedad; el Sol y sus planetas forman parte de la Vía Láctea",
   BG + A + spiral(100, 100, 74) + text(240, 50, "estrellas, gas", 15) + text(240, 68, "y polvo", 15) +
   text(240, 102, "unidos por", 15) + text(240, 120, "la gravedad", 15) +
   star(144, 128, 5) + arrow(L, 220, 158, 154, 132, 2) + text(250, 176, "el Sol, adentro", 15)),
 "c3": svg("La galaxia vista de canto es un disco plano; desde adentro del disco, sus estrellas se ven como una franja",
   BG + A + '<ellipse cx="160" cy="84" rx="140" ry="20" class="as-svg__warm"/><ellipse cx="160" cy="84" rx="140" ry="20" class="as-svg__ink"/>' +
   '<ellipse cx="160" cy="84" rx="26" ry="14" class="as-svg__fill"/>' +
   disc(230, 84, 5, "as-svg__soft") + arrow(L, 240, 84, 290, 84, 2) + arrow(L, 220, 84, 190, 84, 2) +
   text(230, 132, "desde adentro:", 15) + text(230, 150, "una franja", 15) + text(80, 132, "un disco", 15) + text(80, 150, "plano", 15) +
   text(160, 46, "vista de canto", 16)),
 "c5": svg("La Vía Láctea es un disco de unos 100.000 años luz de diámetro con unos 100 mil millones de estrellas; el sistema solar está a unos 25.000 años luz del centro",
   BG + A + spiral(110, 96, 70, 0.62) + arrow(L, 110, 150, 40, 150, 2) + arrow(L, 110, 150, 180, 150, 2) +
   text(110, 176, "unos 100.000 años luz", 15) + star(145, 96, 5) + dash(110, 96, 145, 96, 1.5) +
   text(256, 46, "100 mil millones", 15) + text(256, 64, "de estrellas", 15) +
   text(256, 106, "sistema solar:", 15) + text(256, 124, "25.000 años luz", 15) + text(256, 142, "del centro", 15)),
 "c7": svg("Las Nubes de Magallanes, dos galaxias satélites de la Vía Láctea, se ven a simple vista desde el hemisferio sur, a unos 160.000 años luz",
   BG + '<rect x="0" y="160" width="320" height="40" class="as-svg__fill"/>' + line(0, 160, 320, 160, 'stroke-width="2"') +
   '<ellipse cx="110" cy="80" rx="36" ry="22" class="as-svg__warm"/><ellipse cx="110" cy="80" rx="36" ry="22" class="as-svg__ink" stroke-dasharray="3 3"/>' +
   '<ellipse cx="206" cy="108" rx="22" ry="14" class="as-svg__warm"/><ellipse cx="206" cy="108" rx="22" ry="14" class="as-svg__ink" stroke-dasharray="3 3"/>' +
   text(160, 146, "Nubes de Magallanes", 16) + text(160, 34, "a unos 160.000 años luz", 15) +
   text(160, 186, "hemisferio sur", 15)),
 "c8": svg("Solo podemos fotografiar la Vía Láctea desde adentro: no existe una foto de la galaxia completa",
   BG + A + '<ellipse cx="160" cy="110" rx="140" ry="22" class="as-svg__warm"/><ellipse cx="160" cy="110" rx="140" ry="22" class="as-svg__ink"/>' +
   box(206, 98, 26, 20, "as-svg__fill", 3) + disc(219, 108, 5, "as-svg__soft") + text(219, 152, "desde adentro", 15) +
   box(40, 24, 70, 50, "as-svg__soft", 4) + text(75, 54, "?", 18) + cross(124, 46, 7) +
   text(220, 46, "sin foto completa", 15)),
}
LOTE.append(lesson(L, "Astronomía", "astronomia",
  "¿Qué es la Vía Láctea?", "La franja de luz del cielo nocturno es nuestra propia galaxia, vista desde adentro.",
  [card("c1", "portada", titulo="¿Qué es la Vía Láctea?", texto="En una noche oscura se ve una franja lechosa que cruza todo el cielo. ¿Qué es?", fuentes=["nasa-galaxias"]),
   card("c2", "idea", titulo="Nuestra galaxia", texto="Una galaxia es un gran grupo de estrellas, gas y polvo unidos por la gravedad. El Sol y sus planetas forman parte de una: la Vía Láctea.", fuentes=["nasa-imagine"]),
   card("c3", "idea", titulo="Un disco visto desde adentro", texto="La franja del cielo es el disco de estrellas de nuestra galaxia, visto desde adentro. Eso indica que la Vía Láctea es básicamente plana.", fuentes=["nasa-imagine", "nasa-galaxias"]),
   card("c4", "pregunta", pregunta="¿De dónde son las estrellas que vemos de noche a simple vista?", correctaId="a", opciones=[
     ("a", "Todas son de nuestra Vía Láctea", "¡Exacto! Todas las estrellas del cielo nocturno están en nuestra propia galaxia."),
     ("b", "La mitad son de otras galaxias", "No: todas las estrellas que vemos de noche están en nuestra Vía Láctea."),
     ("c", "Casi todas son de la galaxia Andrómeda", "No: todas las estrellas que vemos de noche están en nuestra Vía Láctea.")], fuentes=["nasa-imagine"]),
   card("c5", "idea", titulo="Un disco gigante", texto="Se estima que tiene unos 100 mil millones de estrellas, en un disco de unos 100.000 años luz de diámetro. El sistema solar está a unos 25.000 años luz del centro.", fuentes=["nasa-imagine"]),
   card("c6", "pregunta", pregunta="El sistema solar gira alrededor del centro de la galaxia. ¿Cuánto tarda en dar una vuelta?", correctaId="c", opciones=[
     ("a", "Un año", "No: es muchísimo más. Según la NASA, unos 240 millones de años."),
     ("b", "Unos mil años", "No: es muchísimo más. Según la NASA, unos 240 millones de años."),
     ("c", "Unos 240 millones de años", "¡Así es! Según la NASA, el sistema solar tarda unos 240 millones de años en dar una sola vuelta.")], fuentes=["nasa-galaxias"]),
   card("c7", "revelar", titulo="Galaxias vecinas", texto="¿Se puede ver otra galaxia a simple vista desde Chile?",
        revelado="Sí: las Nubes de Magallanes, dos galaxias satélites de la Vía Láctea que se ven desde el hemisferio sur. Están a unos 160.000 años luz.", fuentes=["nasa-imagine"]),
   card("c8", "dato", texto="No existe una foto de la Vía Láctea completa: solo podemos fotografiarla desde adentro.", fuentes=["nasa-imagine"])],
  ("La Vía Láctea", ["Es nuestra galaxia: estrellas, gas y polvo unidos por la gravedad.",
                     "La franja del cielo es su disco de estrellas, visto desde adentro.",
                     "Tiene unos 100 mil millones de estrellas, y el sistema solar tarda unos 240 millones de años en darle una vuelta."]),
  [src("nasa-imagine", "NASA, Goddard Space Flight Center (Imagine the Universe!)", "The Milky Way Galaxy", "https://imagine.gsfc.nasa.gov/science/objects/milkyway1.html", "Texto completo",
       ["Una galaxia es un gran grupo de estrellas, gas y polvo unidos por la gravedad; el Sol y sus planetas son parte de la Vía Láctea", "Todas las estrellas que vemos en el cielo nocturno están en nuestra Vía Láctea", "La mejor estimación es que la Vía Láctea tiene aproximadamente 100 mil millones de estrellas, en un disco de unos 100.000 años luz de diámetro", "El sistema solar está a unos 25.000 años luz del centro de la galaxia", "La franja de estrellas que cruza el cielo es el disco de la Vía Láctea visto desde adentro, e indica que la galaxia es básicamente plana", "Solo podemos fotografiar la Vía Láctea desde adentro; no tenemos una imagen de la galaxia completa", "Las Nubes de Magallanes Mayor y Menor, galaxias satélites de la Vía Láctea, se ven sin telescopio desde el hemisferio sur y están a unos 160.000 años luz"],
       ["c2", "c3", "c4", "c5", "c7", "c8"], HOY),
   src("nasa-galaxias", "NASA Science", "Galaxies: Galaxy Basics / Our Milky Way", "https://science.nasa.gov/universe/galaxies/", "Sección Our Milky Way",
       ["La Vía Láctea es una galaxia espiral con un disco de estrellas de más de 100.000 años luz", "El sistema solar tarda unos 240 millones de años en dar una sola vuelta a la Vía Láctea", "Desde la Tierra, la Vía Láctea se ve como una tenue franja lechosa de luz que cruza todo el cielo, y de ahí su nombre; esa franja es el disco central de la galaxia visto de canto"],
       ["c1", "c3", "c6"], HOY)]))

# =================================================================== 13-12 cebolla-llorar (cocina)
L = "cebolla-llorar"; A = arrow_def(L)
def onion(cx, cy, r=34, cut=False):
    d = (f"M{cx} {f(cy - r * 1.35)} C{f(cx + r * 0.15)} {f(cy - r * 0.95)} {f(cx + r)} {f(cy - r * 0.7)} {f(cx + r)} {cy} "
         f"A{r} {r} 0 0 1 {f(cx - r)} {cy} C{f(cx - r)} {f(cy - r * 0.7)} {f(cx - r * 0.15)} {f(cy - r * 0.95)} {cx} {f(cy - r * 1.35)} Z")
    out = shape(d, "as-svg__warm")
    if cut:
        for k in (0.7, 0.45):
            out += f'<ellipse cx="{cx}" cy="{f(cy + r * 0.05)}" rx="{f(r * k)}" ry="{f(r * k * 0.95)}" class="as-svg__ink"/>'
    else:
        out += f'<path d="M{f(cx - r * 0.5)} {f(cy - r * 0.6)} C{f(cx - r * 0.6)} {f(cy)} {f(cx - r * 0.4)} {f(cy + r * 0.6)} {f(cx - r * 0.1)} {f(cy + r * 0.95)}" class="as-svg__ink"/>'
        out += f'<path d="M{f(cx + r * 0.5)} {f(cy - r * 0.6)} C{f(cx + r * 0.6)} {f(cy)} {f(cx + r * 0.4)} {f(cy + r * 0.6)} {f(cx + r * 0.1)} {f(cy + r * 0.95)}" class="as-svg__ink"/>'
    return out
def knife(x, y):
    return shape(f"M{x} {y} L{x + 70} {y - 10} L{x + 70} {y + 4} Z", "as-svg__soft") + box(x + 70, y - 12, 34, 14, "as-svg__fill", 4)
def eye(cx, cy, w=46):
    return (f'<path d="M{cx - w / 2} {cy} Q{cx} {cy - w * 0.45} {cx + w / 2} {cy} Q{cx} {cy + w * 0.45} {cx - w / 2} {cy} Z" class="as-svg__soft"/>'
            f'<path d="M{cx - w / 2} {cy} Q{cx} {cy - w * 0.45} {cx + w / 2} {cy} Q{cx} {cy + w * 0.45} {cx - w / 2} {cy} Z" class="as-svg__ink"/>' + disc(cx, cy, w * 0.16, "as-svg__fill"))
def gas(x, y, n=3):
    return "".join(f'<path d="M{x + i * 14} {y} c-6 -8 6 -14 0 -22 c-6 -8 6 -14 0 -22" class="as-svg__ink" stroke-width="2"/>' for i in range(n))
VIS[L] = {
 "c1": svg("Al picar una cebolla arden los ojos y caen lágrimas",
   BG + onion(90, 118, 40, cut=True) + knife(150, 150) + eye(236, 60, 56) + tear(236, 98, 1.2) + tear(254, 112, 0.9) +
   text(236, 30, "¿por qué?", 17) + text(90, 186, "picar una cebolla", 15)),
 "c2": svg("Una cebolla entera no tiene la sustancia que irrita; al cortarla se dañan sus células y se mezclan químicos que estaban separados, como en una barra luminosa",
   BG + A + onion(50, 100, 30) + text(50, 160, "entera:", 15) + text(50, 178, "no irrita", 15) +
   box(104, 70, 36, 36, "as-svg__soft", 4) + disc(114, 80, 6, "as-svg__fill") + disc(130, 96, 6, "as-svg__warm") +
   arrow(L, 144, 88, 164, 88, 2) +
   box(170, 70, 36, 36, "as-svg__soft", 4) + line(170, 70, 206, 106) + disc(184, 88, 6, "as-svg__fill") + disc(192, 88, 6, "as-svg__warm") +
   text(155, 140, "célula dañada:", 15) + text(155, 158, "se mezclan", 15) +
   '<rect x="261" y="50" width="14" height="70" rx="7" class="as-svg__sun"/><rect x="261" y="50" width="14" height="70" rx="7" class="as-svg__ink"/>' +
   text(268, 148, "como una", 15) + text(268, 166, "barra", 15) + text(268, 184, "luminosa", 15)),
 "c3": svg("En dos pasos: una enzima forma compuestos con azufre y otra enzima, descubierta en Japón en 2002, convierte uno de ellos en un gas que irrita",
   BG + A + box(16, 74, 80, 44, "as-svg__soft", 6) + text(56, 100, "enzima 1", 15) +
   arrow(L, 100, 96, 124, 96, 2) + box(128, 74, 72, 44, "as-svg__warm", 6) + text(164, 100, "azufre", 15) +
   arrow(L, 204, 96, 228, 96, 2) + box(232, 74, 76, 44, "as-svg__fill", 6) + text(270, 100, "enzima 2", 15) +
   gas(256, 70, 2) + text(176, 44, "gas que irrita", 15) +
   text(270, 140, "Japón, 2002", 15) + text(110, 160, "dos pasos", 17)),
 "c5": svg("El gas sube hasta los ojos, reacciona con el agua del ojo, forma un ácido que estimula los nervios y salen lágrimas que lavan el irritante",
   BG + A + onion(60, 150, 26, cut=True) + gas(48, 116, 3) + arrow(L, 92, 70, 142, 70, 2) +
   eye(178, 70, 56) + tear(178, 112, 1.3) + text(70, 40, "el gas sube", 15) +
   text(270, 56, "agua del ojo", 15) + text(270, 74, "+ gas = ácido", 15) + text(266, 130, "lágrimas que", 15) + text(266, 148, "lavan", 15) +
   text(196, 186, "se estimulan los nervios", 15)),
 "c7": svg("Se cree que el gas es una defensa natural de la cebolla para no ser comida por animales, y puede matar bacterias y hongos",
   BG + onion(66, 112, 36) + shape("M162 60 L196 70 L196 104 C196 128 178 140 162 148 C146 140 128 128 128 104 L128 70 Z", "as-svg__fill") +
   text(162, 172, "defensa natural", 15) +
   disc(248, 70, 12, "as-svg__soft") + cross(248, 70, 9) + text(248, 100, "bacterias", 15) +
   disc(248, 130, 12, "as-svg__soft") + cross(248, 130, 9) + text(248, 160, "hongos", 15) + text(66, 32, "se cree", 16)),
 "c8": svg("Las cebollas rojas y blancas son las que más hacen llorar; el cebollín casi no, porque tiene mucho menos de las enzimas que forman el gas",
   BG + onion(60, 96, 30) + text(60, 40, "roja", 15) + onion(130, 96, 30) + text(130, 40, "blanca", 15) +
   tear(48, 150, 1.0) + tear(72, 150, 1.0) + tear(118, 150, 1.0) + tear(142, 150, 1.0) + text(96, 184, "más lágrimas", 15) +
   box(246, 50, 8, 80, "as-svg__fill", 3) + box(232, 60, 7, 66, "as-svg__fill", 3) + box(261, 60, 7, 66, "as-svg__fill", 3) +
   f'<ellipse cx="250" cy="136" rx="14" ry="10" class="as-svg__warm"/><ellipse cx="250" cy="136" rx="14" ry="10" class="as-svg__ink"/>' +
   text(250, 32, "cebollín", 15) + text(250, 168, "menos", 15) + text(250, 186, "enzimas", 15)),
}
LOTE.append(lesson(L, "Química en la cocina", "cocina",
  "¿Por qué la cebolla nos hace llorar?", "Al cortarla se forma un gas que irrita los ojos, y las lágrimas lo lavan.",
  [card("c1", "portada", titulo="¿Por qué la cebolla nos hace llorar?", texto="Al picar una cebolla, los ojos arden y caen lágrimas. ¿Qué pasa en la cebolla y en nuestros ojos?", fuentes=["rsc-cebolla"]),
   card("c2", "idea", titulo="Una sustancia que no estaba", texto="La cebolla entera no tiene la sustancia que irrita. Esta se forma cuando se dañan sus células y se mezclan químicos que estaban separados, como en una barra luminosa.", fuentes=["rsc-cebolla"]),
   card("c3", "idea", titulo="Dos enzimas, dos pasos", texto="Al romperse las células, una enzima forma compuestos con azufre. Luego otra enzima, descubierta en Japón en 2002, convierte uno de ellos en un gas que irrita.", fuentes=["rsc-cebolla", "loc-cebolla"]),
   card("c4", "pregunta", pregunta="¿Cuándo se forma el gas que hace llorar?", correctaId="b", opciones=[
     ("a", "Siempre está dentro de la cebolla", "No: la cebolla entera no lo tiene. Se forma cuando se dañan sus células."),
     ("b", "Cuando se dañan sus células, por ejemplo al cortarla", "¡Exacto! Al romperse las células se mezclan químicos que estaban separados."),
     ("c", "Solo cuando se cocina", "No: se forma cuando se dañan sus células, por ejemplo al cortarla.")], fuentes=["rsc-cebolla"]),
   card("c5", "idea", titulo="Del aire a los ojos", texto="El gas sube y llega a los ojos. Ahí reacciona con el agua del ojo y forma un ácido que estimula los nervios: salen lágrimas que lavan el irritante.", fuentes=["rsc-cebolla", "loc-cebolla"]),
   card("c6", "pregunta", pregunta="¿Por qué un cuchillo bien afilado puede ayudar a llorar menos?", correctaId="a", opciones=[
     ("a", "Porque daña menos células, y hay menos reacciones que forman el gas", "¡Así es! Menos células dañadas, menos gas irritante."),
     ("b", "Porque el metal afilado absorbe el gas", "No: el cuchillo afilado daña menos células, y así hay menos reacciones que forman el gas."),
     ("c", "Porque corta tan rápido que el gas no alcanza a formarse", "No: el cuchillo afilado daña menos células, y así hay menos reacciones que forman el gas.")], fuentes=["rsc-cebolla"]),
   card("c7", "revelar", titulo="¿Para qué le sirve?", texto="¿Para qué produce ese gas la cebolla?",
        revelado="Se cree que es una defensa natural para no ser comida por animales. Además, puede matar bacterias y hongos.", fuentes=["rsc-cebolla"]),
   card("c8", "dato", texto="Las cebollas rojas y blancas son las que más hacen llorar. El cebollín casi no, porque tiene mucho menos de las enzimas que forman el gas.", fuentes=["rsc-cebolla"])],
  ("La cebolla y las lágrimas", ["La cebolla entera no tiene el gas que irrita: se forma al dañarse sus células.",
                                 "Dos enzimas transforman sus compuestos de azufre en un gas que llega a los ojos.",
                                 "En el ojo forma un ácido que estimula los nervios, y las lágrimas lavan el irritante."]),
  [src("rsc-cebolla", "Royal Society of Chemistry (RSC Education)", "Propanethial-S-oxide: why chopping onions can turn on the waterworks", "https://edu.rsc.org/magnificent-molecules/propanethial-s-oxide/3010038.article", "Texto completo",
       ["El propanotial-S-óxido (factor lacrimógeno) es una sustancia química con azufre que viaja por el aire", "Al tocar la superficie del ojo reacciona con el agua y forma un ácido que estimula una respuesta nerviosa: las lágrimas lavan el irritante", "La cebolla no contiene propanotial-S-óxido: lo produce solo cuando se dañan sus células y se mezclan químicos, como una barra luminosa que se enciende al mezclar dos químicos", "En 2002, científicos japoneses descubrieron que es un proceso de dos pasos: la aliinasa produce compuestos con azufre y otra enzima, la sintasa del factor lacrimógeno, convierte uno de ellos en propanotial-S-óxido", "Las cebollas rojas y blancas son las que más hacen llorar; las cebollas de verdeo pequeñas (spring onions) no, porque tienen mucho menos de las enzimas", "Se cree que es una defensa natural contra ser comida por animales; también puede matar bacterias y hongos", "Un cuchillo muy afilado minimiza el daño a las células y reduce las reacciones que forman el gas"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8"], HOY),
   src("loc-cebolla", "Biblioteca del Congreso de EE. UU. (Library of Congress), Everyday Mysteries", "Why does chopping an onion make you cry?", "https://www.loc.gov/everyday-mysteries/categories/food-and-nutrition/item/why-does-chopping-an-onion-make-you-cry/", "Respuesta completa",
       ["La cebolla produce el irritante syn-propanotial-S-óxido, que estimula las glándulas lagrimales", "Estudios de Japón (Imai y otros, 2002) probaron que la responsable es la sintasa del factor lacrimógeno, una enzima antes desconocida", "El syn-propanotial-S-óxido pasa al aire y entra en contacto con los ojos; las glándulas lagrimales se irritan y producen lágrimas"],
       ["c3", "c5"], HOY)]))

# =================================================================== 14-12 banco-central (economía)
L = "banco-central"; A = arrow_def(L)
def bank(x, y, w=90, h=70, cls="as-svg__warm"):
    out = shape(f"M{x - 6} {y + 18} L{x + w / 2} {y - 4} L{x + w + 6} {y + 18} Z", "as-svg__fill")
    out += box(x, y + 18, w, h - 18, cls, 2)
    for i in range(4):
        cx = x + 12 + i * (w - 24) / 3
        out += line(cx, y + 26, cx, y + h - 6, 'stroke-width="4"')
    return out
VIS[L] = {
 "c1": svg("El edificio de un banco central y su ley, que fija sus objetivos",
   BG + bank(60, 50, 110, 100) + box(210, 56, 70, 90, "as-svg__soft", 4) + text(245, 80, "ley", 16) +
   line(222, 96, 268, 96) + line(222, 110, 268, 110) + line(222, 124, 268, 124) +
   text(115, 182, "Banco Central de Chile", 15) + text(245, 172, "objetivos", 15)),
 "c2": svg("Velar por la estabilidad de la moneda: mantener la inflación baja y estable en el tiempo",
   BG + A + line(40, 30, 40, 160, 'stroke-width="2"') + line(40, 160, 300, 160, 'stroke-width="2"') +
   box(42, 124, 248, 8, "as-svg__fill", 4) +
   text(170, 108, "inflación baja y estable", 16) + text(170, 186, "en el tiempo", 15) + text(170, 46, "estabilidad de la moneda", 16)),
 "c3": svg("El Banco Central vela por el normal funcionamiento de los pagos internos, dentro del país, y externos, con el exterior",
   BG + A + box(20, 40, 170, 120, "as-svg__soft", 10) + text(105, 30, "dentro del país", 15) +
   box(36, 70, 50, 34, "as-svg__warm", 4) + box(124, 70, 50, 34, "as-svg__warm", 4) + arrow(L, 90, 82, 120, 82, 2) + arrow(L, 120, 94, 90, 94, 2) +
   text(105, 140, "pagos internos", 15) +
   box(240, 70, 60, 34, "as-svg__warm", 4) + arrow(L, 178, 88, 236, 88, 2) + text(270, 130, "pagos", 15) + text(270, 148, "externos", 15) +
   text(160, 186, "que funcionen con normalidad", 15)),
 "c5": svg("La tasa de política monetaria, que se decide en ocho reuniones al año, influye con cierto rezago en los precios",
   BG + A + disc(70, 92, 44, "as-svg__soft") + line(70, 92, 96, 64, 'stroke-width="4"') + disc(70, 92, 5, "as-svg__fill") +
   text(70, 160, "TPM", 18) + arrow(L, 124, 92, 196, 92, 2) + text(160, 78, "con rezago", 15) +
   shape("M206 70 L262 70 L282 92 L262 114 L206 114 Z", "as-svg__warm") + text(240, 97, "precios", 15) +
   "".join(box(190 + i * 14, 148, 10, 14, "as-svg__fill", 2) for i in range(8)) + text(246, 186, "8 reuniones al año", 15)),
 "c7": svg("Línea de tiempo: el Banco Central se creó en 1925 y en 1989 la Ley 18.840 le dio autonomía",
   BG + A + line(30, 110, 290, 110, 'stroke-width="3"') + disc(70, 110, 9, "as-svg__fill") + disc(250, 110, 9, "as-svg__fill") +
   text(70, 86, "1925", 18) + text(70, 140, "se crea", 15) +
   text(250, 86, "1989", 18) + text(250, 140, "autonomía", 15) + text(250, 158, "Ley 18.840", 15) +
   text(160, 186, "independiente de los ciclos políticos", 15)),
 "c8": svg("Si a un banco le falta liquidez por un tiempo, el Banco Central puede prestarle de urgencia hasta por 90 días",
   BG + A + bank(30, 50, 90, 80, "as-svg__soft") + bank(200, 60, 80, 70, "as-svg__warm") +
   arrow(L, 126, 104, 194, 104, 3) + text(160, 92, "préstamo", 15) +
   text(75, 160, "Banco Central", 15) + text(240, 160, "un banco", 15) + text(160, 188, "de urgencia, hasta 90 días", 15)),
}
LOTE.append(lesson(L, "Economía", "economia",
  "¿Qué hace un banco central?", "Cuida el valor de la moneda y que los pagos funcionen.",
  [card("c1", "portada", titulo="¿Qué hace un banco central?", texto="El Banco Central de Chile tiene objetivos fijados por su ley. ¿Cuáles son y cómo los cumple?", fuentes=["bc-funciones"]),
   card("c2", "idea", titulo="Cuidar el valor de la moneda", texto="Su ley le pide velar por la estabilidad de la moneda: mantener la inflación baja y estable en el tiempo.", fuentes=["bc-funciones"]),
   card("c3", "idea", titulo="Que los pagos funcionen", texto="También debe velar por el normal funcionamiento de los pagos internos, dentro del país, y externos, con el exterior.", fuentes=["bc-funciones"]),
   card("c4", "pregunta", pregunta="¿Qué inflación busca el Banco Central de Chile?", correctaId="b", opciones=[
     ("a", "Cero: que los precios no suban nunca", "No: su meta es que la inflación anual esté en torno al 3%, en un horizonte de unos dos años."),
     ("b", "En torno al 3% anual, en un horizonte de unos dos años", "¡Exacto! Esa es la meta de su régimen monetario."),
     ("c", "Alrededor de 10% anual", "No: su meta es que la inflación anual esté en torno al 3%, en un horizonte de unos dos años.")], fuentes=["bc-funciones"]),
   card("c5", "idea", titulo="Su principal herramienta", texto="Es la tasa de política monetaria (TPM), que se decide en ocho reuniones al año. A través de ella influye, con cierto rezago, en los precios.", fuentes=["bc-funciones"]),
   card("c6", "pregunta", pregunta="¿Quién puede emitir billetes y acuñar monedas en Chile?", correctaId="c", opciones=[
     ("a", "Cualquier banco", "No: es una facultad exclusiva del Banco Central."),
     ("b", "El Ministerio de Hacienda", "No: es una facultad exclusiva del Banco Central."),
     ("c", "Solo el Banco Central", "¡Así es! Sus billetes y monedas son los únicos de curso legal en todo el país.")], fuentes=["bc-emision"]),
   card("c7", "revelar", titulo="Un banco autónomo", texto="¿Desde cuándo existe el Banco Central de Chile, y desde cuándo es autónomo?",
        revelado="Se creó por un decreto ley publicado el 22 de agosto de 1925. En 1989, la Ley 18.840 le dio autonomía técnica y patrimonial, para independizarlo de los ciclos políticos.", fuentes=["bc-centenario"]),
   card("c8", "dato", texto="Si a un banco le falta dinero disponible por un tiempo, el Banco Central puede prestarle de urgencia hasta por 90 días. Por eso se le llama prestamista de última instancia.", fuentes=["bc-emision"])],
  ("El Banco Central", ["Vela por la estabilidad de la moneda: inflación baja y estable.",
                        "También cuida que los pagos internos y externos funcionen con normalidad.",
                        "Su principal herramienta es la tasa de política monetaria, y solo él emite billetes y monedas."]),
  [src("bc-funciones", "Banco Central de Chile", "Funciones del Banco", "https://www.bcentral.cl/el-banco/gobierno-corporativo/funciones-del-banco", "Texto completo",
       ["La Ley Orgánica, en su artículo 3°, le da como objetivo velar por la estabilidad de la moneda, esto es, mantener la inflación baja y estable en el tiempo", "También debe promover la estabilidad y eficacia del sistema financiero, velando por el normal funcionamiento de los pagos internos y externos", "El régimen monetario tiene como objetivo que la inflación anual del IPC se ubique en torno al 3% en un horizonte de mediano plazo en torno a dos años", "El principal instrumento es la tasa de política monetaria (TPM), que se determina en cada Reunión de Política Monetaria; tiene efecto, con ciertos rezagos, en los precios", "Durante el año se realizan ocho Reuniones de Política Monetaria"],
       ["c1", "c2", "c3", "c4", "c5"], HOY),
   src("bc-emision", "Banco Central de Chile", "Secciones: funciones del banco (Emisión; Facultades para cautelar la estabilidad del sistema financiero)", "https://www.bcentral.cl/en/content/-/detalle/testnoocupar", "Secciones Emisión y Facultades para cautelar la estabilidad del sistema financiero",
       ["El Banco Central tiene la potestad exclusiva para emitir billetes y acuñar monedas; son los únicos medios de pago con curso legal en todo el país", "Puede conceder a bancos y sociedades financieras créditos de urgencia por un plazo no superior a noventa días, cuando tienen una falta transitoria de liquidez: es la función de prestamista de última instancia"],
       ["c6", "c8"], HOY),
   src("bc-centenario", "Banco Central de Chile", "1925-2025: Banco Central de Chile conmemora sus 100 años con una serie de actividades ciudadanas y académicas", "https://www.bcentral.cl/en/content/-/detalle/1925-2025-bcch-celebra-su-centenario-con-una-serie-de-actividades-ciudadanas-y-academicas", "Sección Creación del Banco Central",
       ["El 22 de agosto de 1925 se publicó en el Diario Oficial el Decreto Ley N° 486, que creó el Banco Central de Chile", "La Ley 18.840 de 1989 consagró la autonomía técnica y patrimonial del Banco, para darle independencia de los ciclos políticos"],
       ["c7"], HOY)]))

# =================================================================== 15-12 volcan-forma (geografía)
L = "volcan-forma"; A = arrow_def(L)
def cone(cx, base, top, w=110, tw=18, cls="as-svg__warm"):
    d = f"M{cx - w} {base} L{cx - tw} {top} L{cx + tw} {top} L{cx + w} {base} Z"
    return shape(d, cls)
VIS[L] = {
 "c1": svg("Un volcán en corte: desde las profundidades sube material que sale por arriba y construye la montaña",
   BG + A + line(0, 150, 320, 150) + cone(160, 150, 60, 120, 18) +
   '<ellipse cx="160" cy="178" rx="50" ry="14" class="as-svg__fill"/>' + line(156, 166, 156, 62, 'stroke-width="2"') + line(164, 166, 164, 62, 'stroke-width="2"') +
   gas(150, 52, 2) + arrow(L, 262, 52, 196, 92, 2) + text(262, 40, "se construye", 15) + text(72, 30, "¿cómo se forma?", 16) +
   text(60, 192, "profundidades", 15)),
 "c2": svg("En las profundidades hace tanto calor que algunas rocas se derriten lentamente y forman magma, una sustancia espesa que fluye",
   BG + A + "".join(box(20 + i * 50, 40, 44, 30, "as-svg__warm", 4) for i in range(6)) +
   '<path d="M40 150 C60 120 120 118 160 130 C210 144 250 120 290 140 L290 176 L40 176 Z" class="as-svg__fill"/>' +
   '<path d="M40 150 C60 120 120 118 160 130 C210 144 250 120 290 140 L290 176 L40 176 Z" class="as-svg__ink"/>' +
   arrow(L, 160, 76, 160, 116, 2) + text(230, 96, "mucho calor", 15) + text(70, 96, "roca", 15) + text(160, 160, "magma", 17) + text(160, 196, "espeso, fluye", 15)),
 "c3": svg("El magma, más liviano que la roca, sube y se junta en una cámara magmática; luego sale por aberturas y grietas, y ya afuera se llama lava",
   BG + A + '<rect x="0" y="110" width="320" height="90" class="as-svg__soft"/>' + line(0, 110, 320, 110, 'stroke-width="2"') +
   '<ellipse cx="120" cy="168" rx="56" ry="18" class="as-svg__fill"/><ellipse cx="120" cy="168" rx="56" ry="18" class="as-svg__ink"/>' +
   arrow(L, 120, 148, 120, 116, 2) + shape("M90 110 C100 96 140 96 160 110 Z", "as-svg__warm") +
   text(120, 86, "lava", 17) + text(250, 160, "cámara", 15) + text(250, 178, "magmática", 15) +
   text(250, 44, "más liviano", 15) + text(250, 62, "que la roca:", 15) + text(250, 80, "sube", 15)),
 "c5": svg("Capa sobre capa: lava, escoria y ceniza se acumulan en las laderas y el volcán crece; un estratovolcán alterna capas de lava y ceniza",
   BG + A + cone(120, 176, 40, 112, 12, "as-svg__warm") + cone(120, 176, 62, 90, 12, "as-svg__fill") + cone(120, 176, 84, 68, 12, "as-svg__warm") + cone(120, 176, 106, 46, 12, "as-svg__fill") +
   text(270, 70, "capa sobre", 15) + text(270, 88, "capa", 15) + text(270, 130, "lava, escoria", 15) + text(270, 148, "y ceniza", 15) +
   arrow(L, 226, 138, 196, 138, 2) + text(120, 194, "estratovolcán", 15)),
 "c7": svg("En 1943 empezó a crecer un volcán en un campo cerca de Parícutin, México; en nueve años formó un cono de unos 366 metros",
   BG + A + '<rect x="0" y="150" width="320" height="50" class="as-svg__soft"/>' + line(0, 150, 320, 150, 'stroke-width="2"') +
   "".join(line(20 + i * 22, 150, 30 + i * 22, 140, 'stroke-width="2"') for i in range(4)) +
   cone(220, 150, 60, 70, 14) + gas(212, 50, 2) +
   text(60, 60, "1943:", 17) + text(60, 80, "un campo", 15) + text(60, 98, "en México", 15) +
   arrow(L, 290, 150, 290, 64, 2) + text(220, 174, "9 años: unos 366 m", 15)),
 "c8": svg("En Chile hay entre 87 y 92 sistemas volcánicos activos; Sernageomin vigila 43 de ellos las 24 horas del día",
   BG + "".join(cone(26 + i * 38, 100, 74, 16, 4, "as-svg__warm") for i in range(8)) +
   line(10, 100, 310, 100, 'stroke-width="2"') + text(160, 46, "87 a 92 volcanes activos", 16) +
   disc(80, 148, 18, "as-svg__soft") + disc(80, 148, 7, "as-svg__fill") + text(200, 142, "43 vigilados", 16) + text(200, 162, "las 24 horas", 15)),
}
LOTE.append(lesson(L, "Ciencias de la Tierra", "geografia",
  "¿Cómo se forma un volcán?", "Roca derretida que sube, sale y se acumula capa sobre capa.",
  [card("c1", "portada", titulo="¿Cómo se forma un volcán?", texto="Un volcán es una montaña que se construye con lo que sale desde las profundidades de la Tierra. ¿Cómo se forma?", fuentes=["usgs-tipos"]),
   card("c2", "idea", titulo="Roca que se derrite", texto="En las profundidades de la Tierra hace tanto calor que algunas rocas se derriten lentamente. Así se forma el magma, una sustancia espesa que fluye.", fuentes=["usgs-erupcion"]),
   card("c3", "idea", titulo="El magma sube", texto="Como es más liviano que la roca sólida que lo rodea, el magma sube y se junta en cámaras magmáticas. Parte de él sale por aberturas y grietas: afuera, se llama lava.", fuentes=["usgs-erupcion"]),
   card("c4", "pregunta", pregunta="¿Cómo se llama el magma cuando ya salió a la superficie?", correctaId="a", opciones=[
     ("a", "Lava", "¡Exacto! El magma que hizo erupción se llama lava."),
     ("b", "Ceniza", "No: el magma que salió a la superficie se llama lava."),
     ("c", "Cráter", "No: el magma que salió a la superficie se llama lava.")], fuentes=["usgs-erupcion"]),
   card("c5", "idea", titulo="Capa sobre capa", texto="El volcán crece al acumularse lo que sale: lava, escoria y ceniza se suman a sus laderas. Los estratovolcanes, conos empinados, alternan capas de lava y de ceniza.", fuentes=["usgs-tipos"]),
   card("c6", "pregunta", pregunta="¿Qué magma produce las erupciones explosivas?", correctaId="b", opciones=[
     ("a", "El líquido y fluido", "No: de ese magma los gases escapan fácilmente y la lava fluye. Las explosivas vienen del magma espeso y pegajoso."),
     ("b", "El espeso y pegajoso, porque sus gases no escapan fácilmente", "¡Así es! La presión aumenta hasta que los gases escapan con violencia."),
     ("c", "Ninguno: las erupciones nunca son explosivas", "No: algunas sí lo son. Las explosivas vienen del magma espeso y pegajoso, que no deja escapar sus gases.")], fuentes=["usgs-erupcion"]),
   card("c7", "revelar", titulo="Un volcán que nació en un campo", texto="¿Se ha visto nacer un volcán?",
        revelado="Sí. En 1943 empezó a crecer un volcán en un campo cerca del pueblo de Parícutin, en México. En nueve años de actividad formó un cono de unos 366 metros (1.200 pies) de alto.", fuentes=["usgs-tipos"]),
   card("c8", "dato", texto="En Chile hay entre 87 y 92 sistemas volcánicos geológicamente activos. Sernageomin vigila 43 de ellos las 24 horas del día.", fuentes=["sernageomin-rnvv"])],
  ("El volcán", ["En las profundidades, algunas rocas se derriten y forman magma.",
                 "El magma, más liviano que la roca, sube y sale por aberturas: afuera se llama lava.",
                 "Capa sobre capa de lava, escoria y ceniza, el volcán crece."]),
  [src("usgs-erupcion", "Servicio Geológico de EE. UU. (USGS)", "How Do Volcanoes Erupt?", "https://www.usgs.gov/faqs/how-do-volcanoes-erupt", "Respuesta completa",
       ["En las profundidades de la Tierra hace tanto calor que algunas rocas se derriten lentamente y forman una sustancia espesa que fluye, el magma", "Como es más liviano que la roca sólida que lo rodea, el magma sube y se junta en cámaras magmáticas; parte sale por aberturas y grietas a la superficie", "El magma que hizo erupción se llama lava", "Si el magma es líquido, los gases escapan fácilmente y la lava fluye; si es espeso y pegajoso, los gases no escapan fácilmente, la presión aumenta y escapan con violencia, en una explosión"],
       ["c2", "c3", "c4", "c6"], HOY),
   src("usgs-tipos", "Servicio Geológico de EE. UU. (USGS)", "Volcanoes: Principal Types of Volcanoes", "https://pubs.usgs.gov/gip/volc/types.html", "Secciones Cinder cones y Composite volcanoes",
       ["El volcán se construye por la acumulación del material que sale por el conducto y crece a medida que lava, escoria, ceniza y otros materiales se suman a sus laderas", "Los volcanes compuestos o estratovolcanes son conos empinados formados por capas alternadas de lava, ceniza volcánica, escoria, bloques y bombas; el magma sube desde un reservorio en la corteza", "En 1943 un cono de escoria empezó a crecer en una granja cerca del pueblo de Parícutin, en México, hasta 1.200 pies de altura; tuvo 9 años de actividad", "Cálculo propio: 1.200 pies × 0,3048 = 365,76 metros, unos 366 metros"],
       ["c1", "c5", "c7"], HOY),
   src("sernageomin-rnvv", "Servicio Nacional de Geología y Minería (Sernageomin)", "Red Nacional de Vigilancia Volcánica (RNVV)", "https://rnvv.sernageomin.cl/rnvv", "Departamento RNVV e Información volcánica",
       ["La RNVV mantiene vigilancia en tiempo real de los volcanes más activos de Chile, con monitoreo instrumental continuo las 24 horas del día, los 7 días de la semana, en 43 volcanes priorizados", "El Ranking de Riesgo Específico de Volcanes Activos de Chile clasifica los 87-92 sistemas volcánicos geológicamente activos del país"],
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
        for c in L_["tarjetas"]:
            for s in re.findall(r'font-size="([0-9.]+)"', c.get("visual", "")):
                assert 15 <= float(s) <= 18, (L_["id"], c["id"], s)
    for lid, rev, sha in write("lote9", LOTE):
        print(f"{lid} r{rev}  {sha[:12]}")
