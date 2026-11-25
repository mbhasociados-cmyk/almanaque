# Lote 8 (opción A, 25-11-2026): 7 lecciones nuevas en tarjetas (esquema 2.0), del 02-12 al 08-12-2026.
# Producidas por Claude bajo la delegación de Max del 20-10-2026. Fuentes abiertas y comprobadas el 25-11-2026.
# Cada ilustración muestra solo lo que dice el texto de su tarjeta.
# Salida: borradores/lote8/
import os, sys, math
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "visuales"))
from almanaque_lib import card, src, lesson, write, validate_visuals
from svgkit import svg, BG, arrow_def, arrow, text, waves, f

HOY = "2026-11-25"
LOTE = []
VIS = {}

def box(x, y, w, h, cls="as-svg__warm", rx=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="as-svg__ink"/>'

def shape(d, cls):
    return f'<path d="{d}" class="{cls}"/><path d="{d}" class="as-svg__ink"/>'

def disc(x, y, r, cls):
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/><circle cx="{x}" cy="{y}" r="{r}" class="as-svg__ink"/>'

def line(x1, y1, x2, y2, extra=""):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" class="as-svg__ink" {extra}/>'

def sun(x, y, r=16):
    rays = "".join(line(x + (r + 4) * math.cos(a), y + (r + 4) * math.sin(a), x + (r + 11) * math.cos(a), y + (r + 11) * math.sin(a))
                   for a in [i * math.pi / 4 for i in range(8)])
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="as-svg__sun"/><circle cx="{x}" cy="{y}" r="{r}" class="as-svg__ink"/>' + rays

def cross(x, y, s=8):
    return line(x - s, y - s, x + s, y + s, 'stroke-width="3"') + line(x - s, y + s, x + s, y - s, 'stroke-width="3"')

def check(x, y, s=10):
    return f'<path d="M{x - s} {y} L{x - s / 3} {y + s * 0.7} L{x + s} {y - s * 0.8}" class="as-svg__ink" stroke-width="3"/>'

def flower(x, y, r=7, cls="as-svg__fill", stem=22):
    petals = "".join(f'<circle cx="{f(x + r * math.cos(a))}" cy="{f(y + r * math.sin(a))}" r="{f(r * 0.75)}" class="{cls}"/>' for a in [i * 2 * math.pi / 5 for i in range(5)])
    return line(x, y + r, x, y + r + stem, 'stroke-width="2"') + petals + f'<circle cx="{x}" cy="{y}" r="{f(r * 0.5)}" class="as-svg__sun"/>'

def wavy(x0, y0, x1, y1, n=5, amp=5):
    """Línea ondulada (onda) de (x0,y0) a (x1,y1)."""
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
    pts = []
    for i in range(n * 8 + 1):
        t = i / (n * 8); s = amp * math.sin(t * n * 2 * math.pi)
        pts.append(f"{f(x0 + dx * t + px * s)} {f(y0 + dy * t + py * s)}")
    return f'<path d="M{" L".join(pts)}" class="as-svg__ink" stroke-width="2"/>'

def flask(cx, top, w=96, h=150, open_top=False, inner="as-svg__soft"):
    """Termo en corte: pared externa, vacío entre paredes, pared interna y cuello angosto."""
    out = box(cx - w / 2, top + 22, w, h - 22, "as-svg__warm", 14)
    out += box(cx - w / 2 + 12, top + 34, w - 24, h - 46, inner, 10)
    out += box(cx - 14, top + 8, 28, 26, "as-svg__warm", 4)
    if not open_top:
        out += box(cx - 18, top - 6, 36, 16, "as-svg__fill", 4)
    return out

# =================================================================== 02-12 termo-funciona (física)
L = "termo-funciona"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Un termo en el centro: mantiene caliente una bebida y fría otra durante horas",
   BG + flask(160, 26, 90, 140) +
   wavy(50, 70, 50, 40, 2, 4) + wavy(66, 70, 66, 40, 2, 4) + text(58, 100, "caliente", 16) +
   text(262, 100, "frío", 16) + line(262, 46, 262, 76, 'stroke-width="2"') + line(249, 54, 275, 68, 'stroke-width="2"') + line(249, 68, 275, 54, 'stroke-width="2"') +
   text(160, 192, "por horas", 16)),
 "c2": svg("Tres formas en que viaja el calor: conducción entre moléculas que se tocan, convección cuando se mueve un fluido caliente como el aire, y radiación sin nada que la transporte",
   BG + A +
   box(16, 66, 40, 40, "as-svg__fill", 4) + box(56, 66, 40, 40, "as-svg__soft", 4) + arrow(L, 30, 120, 82, 120, 2) +
   text(56, 46, "conducción", 15) + text(56, 150, "se tocan", 15) +
   f'<path d="M140 110 C140 60 180 60 180 86 C180 110 150 110 150 90" class="as-svg__ink as-svg__accent" stroke-width="2" marker-end="url(#{L}-ah)"/>' +
   text(160, 46, "convección", 15) + text(160, 150, "un fluido", 15) + text(160, 168, "que se mueve", 15) +
   sun(232, 86, 12) + wavy(254, 86, 296, 86, 3, 4) + line(300, 66, 300, 106, 'stroke-width="3"') +
   text(264, 46, "radiación", 15) + text(268, 150, "no necesita", 15) + text(268, 168, "transporte", 15) +
   text(160, 194, "tres formas de viajar", 15)),
 "c3": svg("Termo en corte: dos paredes y, entre ellas, un espacio sin aire, el vacío, que casi no deja pasar el calor",
   BG + A + flask(110, 24, 110, 152) +
   arrow(L, 228, 100, 172, 100, 2) + text(262, 90, "vacío:", 16) + text(262, 110, "sin aire", 16) +
   arrow(L, 228, 154, 168, 154, 2) + text(262, 150, "dos", 16) + text(262, 168, "paredes", 16) +
   text(110, 196, "casi no deja pasar el calor", 15)),
 "c5": svg("El cuello del termo, la única unión entre las dos paredes, es por donde más se cuela el calor; por eso es angosto",
   BG + A + flask(110, 30, 100, 150) +
   arrow(L, 226, 52, 132, 48, 3) + text(262, 34, "el cuello:", 16) + text(262, 76, "única unión", 15) + text(262, 94, "entre paredes", 15) +
   text(262, 140, "angosto", 16) + text(262, 160, "a propósito", 15)),
 "c7": svg("Un frasco de vacío con un gas licuado muy frío: el calor del ambiente no logra llegar al líquido",
   BG + A + flask(160, 34, 96, 140, inner="as-svg__cool") + text(160, 128, "gas", 16) + text(160, 146, "licuado", 16) +
   arrow(L, 30, 120, 100, 120, 3) + cross(70, 120, 8) + text(56, 84, "calor del", 15) + text(56, 102, "ambiente", 15) +
   text(266, 96, "década", 16) + text(266, 116, "de 1890", 16)),
 "c8": svg("Un frasco de vacío abierto, sin tapa, con nitrógeno líquido que se conserva cerca de un día",
   BG + flask(110, 40, 120, 140, open_top=True, inner="as-svg__cool") + text(110, 128, "nitrógeno", 15) + text(110, 146, "líquido", 15) +
   text(250, 60, "sin tapa", 17) + text(250, 104, "cerca de", 16) + text(250, 124, "un día", 16) +
   text(250, 168, "a unos -196 °C", 15)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Cómo funciona un termo?", "Dos paredes, un espacio sin aire y un cuello angosto frenan el paso del calor.",
  [card("c1", "portada", titulo="¿Cómo funciona un termo?", texto="Un termo mantiene una bebida caliente, o una fría, durante horas. ¿Cómo frena el paso del calor?", fuentes=["brit-termo"]),
   card("c2", "idea", titulo="El calor viaja de tres formas", texto="Por conducción, entre moléculas que se tocan; por convección, cuando se mueve un fluido caliente, como el aire; y por radiación, que no necesita nada que la transporte.", fuentes=["brit-calor"]),
   card("c3", "idea", titulo="Dos paredes y un vacío", texto="El termo tiene dos paredes, y del espacio entre ellas se sacó el aire. Ese vacío casi no conduce el calor.", fuentes=["brit-termo"]),
   card("c4", "pregunta", pregunta="Las paredes de un termo suelen estar plateadas, como un espejo. ¿Para qué?", correctaId="a", opciones=[
     ("a", "Para reducir al mínimo el calor que pasa por radiación", "¡Exacto! El plateado frena la radiación, la forma de viajar del calor que no necesita aire."),
     ("b", "Solo para que se vea más bonito", "No: el plateado tiene una función. Reduce al mínimo el calor que pasa por radiación."),
     ("c", "Para que el termo pese menos", "No: el plateado sirve para reducir al mínimo el calor que pasa por radiación.")], fuentes=["brit-termo"]),
   card("c5", "idea", titulo="El punto débil: el cuello", texto="Por donde más se cuela el calor es por el cuello, la única unión entre las dos paredes. Por eso se hace lo más angosto posible.", fuentes=["brit-termo"]),
   card("c6", "pregunta", pregunta="¿Sirve un termo para mantener fría una bebida helada?", correctaId="b", opciones=[
     ("a", "No: solo sirve para cosas calientes", "No: el termo frena el paso del calor en ambos sentidos."),
     ("b", "Sí: frena el paso del calor en ambos sentidos", "¡Así es! Impide que el calor del ambiente entre, igual que impide que el calor de adentro salga."),
     ("c", "Sí, pero solo si se deja abierto", "No: abierto pierde parte de su efecto. Funciona porque frena el paso del calor en ambos sentidos.")], fuentes=["brit-termo"]),
   card("c7", "revelar", titulo="¿Para qué se inventó?", texto="El químico y físico británico James Dewar inventó el frasco de vacío en la década de 1890. ¿Para qué?",
        revelado="Para conservar gases licuados, que son muy fríos, impidiendo que el calor del ambiente llegara al líquido.", fuentes=["brit-termo"]),
   card("c8", "dato", texto="Un frasco de vacío puede guardar nitrógeno líquido, que hierve a unos 196 grados bajo cero, durante cerca de un día, ¡incluso sin tapa!", fuentes=["gsu-dewar"])],
  ("El termo", ["El calor viaja por conducción, convección y radiación.",
                "El vacío entre las dos paredes casi no conduce el calor, y el plateado reduce la radiación.",
                "El cuello es su punto débil, y funciona en ambos sentidos: con lo caliente y con lo frío."]),
  [src("brit-termo", "Encyclopaedia Britannica", "Vacuum flask", "https://www.britannica.com/technology/vacuum-flask", "Texto principal",
       ["Recipiente de paredes dobles; el espacio entre ellas se vacía (se le saca el aire)", "Lo inventó el químico y físico británico Sir James Dewar en la década de 1890", "Se ideó para conservar gases licuados, impidiendo el paso del calor del entorno al líquido", "El espacio vacío entre las paredes es prácticamente un no conductor del calor; la radiación se reduce al mínimo plateando el vidrio o el acero", "La vía principal del calor es el cuello, la única unión de las paredes, que por eso se hace lo más pequeño posible", "El aislamiento vale igual para el calor: un líquido caliente se mantiene a alta temperatura varias horas"],
       ["c1", "c3", "c4", "c5", "c6", "c7"], HOY),
   src("brit-calor", "Encyclopaedia Britannica", "Heat transfer", "https://www.britannica.com/science/heat-transfer", "Introducción",
       ["Los mecanismos son la convección, la radiación térmica y la conducción", "La conducción transfiere energía entre moléculas vecinas", "La convección implica el movimiento de un fluido calentado, como el aire", "La radiación es la transmisión de energía como radiación electromagnética y no requiere un medio que la transporte"],
       ["c2"], HOY),
   src("gsu-dewar", "Georgia State University, HyperPhysics (R. Nave)", "A Vacuum Flask", "https://hyperphysics.phy-astr.gsu.edu/hbase/thermo/vacfla.html", "Sección A Vacuum Flask",
       ["Un frasco de vacío o de Dewar puede contener líquidos muy fríos, como nitrógeno líquido, por bastante tiempo", "El punto de ebullición del nitrógeno líquido es 77 K", "Se puede guardar nitrógeno líquido cerca de un día incluso sin tapa en el frasco", "Cálculo propio: 77 K − 273,15 = −196,15 °C, unos 196 grados bajo cero"],
       ["c8"], HOY)]))

# =================================================================== 03-12 tsunami-evacuar (geografía)
L = "tsunami-evacuar"; A = arrow_def(L)
def coast(hill=True):
    """Mar a la izquierda, costa baja y un cerro a la derecha."""
    out = '<rect x="0" y="132" width="150" height="68" rx="0" class="as-svg__cool"/>'
    d = "M150 132 L210 132 C240 132 250 70 290 62 L320 62 L320 200 L150 200 Z" if hill else "M150 132 L320 132 L320 200 L150 200 Z"
    return out + shape(d, "as-svg__warm")
VIS[L] = {
 "c1": svg("Un tsunami llega a la costa baja y una flecha indica evacuar hacia un terreno elevado",
   BG + A + coast() + f'<path d="M20 132 C60 132 80 84 120 92 C140 96 150 116 160 132" class="as-svg__ink" stroke-width="3"/>' +
   box(178, 112, 22, 20, "as-svg__soft", 2) + arrow(L, 206, 124, 268, 72, 3) +
   text(262, 40, "zona alta", 16) + text(70, 60, "tsunami", 17) + text(220, 168, "costa", 15)),
 "c2": svg("El fondo del mar se mueve en un sismo y levanta el agua: se forma una serie de olas",
   BG + A + '<rect x="0" y="40" width="320" height="110" class="as-svg__cool"/>' +
   waves(10, 310, 40, 7, 40, "as-svg__ink") +
   shape("M0 150 L150 150 L150 132 L320 132 L320 200 L0 200 Z", "as-svg__warm") +
   arrow(L, 190, 166, 190, 140, 3) + arrow(L, 230, 166, 230, 140, 3) +
   text(160, 26, "una serie de olas", 16) + text(70, 182, "fondo del mar", 15) + text(260, 120, "sismo", 16)),
 "c3": svg("En mar profundo la ola es baja y muy rápida; al llegar a aguas poco profundas frena y gana altura",
   BG + '<path d="M0 60 L320 60 L320 120 C260 120 200 180 120 180 L0 180 Z" class="as-svg__cool"/>' +
   shape("M0 190 L120 190 C200 190 260 130 320 120 L320 200 L0 200 Z", "as-svg__warm") +
   '<path d="M20 60 C40 50 60 50 80 60" class="as-svg__ink" stroke-width="3"/>' +
   '<path d="M226 60 C246 60 256 18 286 22 C300 26 304 46 310 60" class="as-svg__ink" stroke-width="3"/>' +
   text(70, 92, "mar profundo:", 15) + text(70, 110, "casi no se nota,", 15) + text(70, 128, "muy rápida", 15) +
   text(196, 86, "poco profundo:", 15) + text(196, 104, "frena y crece", 15)),
 "c5": svg("Si el sismo es cercano, el tsunami llega en minutos y sus efectos duran horas; si el origen es lejano, tarda horas en llegar",
   BG + A + line(24, 80, 296, 80, 'stroke-width="2"') + disc(40, 80, 8, "as-svg__fill") + text(40, 56, "sismo cercano", 15, anchor="start") +
   arrow(L, 54, 80, 110, 80, 3) + text(82, 106, "minutos", 15) +
   box(130, 74, 160, 12, "as-svg__fill", 4) + text(210, 106, "efectos: varias horas", 15) +
   line(24, 156, 296, 156, 'stroke-width="2"') + disc(40, 156, 8, "as-svg__soft") + text(40, 136, "origen lejano", 15, anchor="start") +
   arrow(L, 54, 156, 260, 156, 3) + text(210, 182, "tarda horas en llegar", 15)),
 "c7": svg("Un edificio de al menos ocho pisos con una flecha hacia arriba: evacuación vertical como segunda alternativa",
   BG + A + box(110, 20, 80, 168, "as-svg__warm", 4) +
   "".join(line(110, 20 + 21 * i, 190, 20 + 21 * i) for i in range(1, 8)) +
   arrow(L, 220, 176, 220, 36, 3) + text(262, 72, "8 pisos", 16) + text(262, 92, "o más", 16) +
   text(56, 90, "segunda", 15) + text(56, 108, "alternativa", 15) + text(272, 150, "lo más", 15) + text(272, 168, "alto", 15)),
 "c8": svg("El tsunami entra varios kilómetros por un río desde su desembocadura: hay que alejarse y no cruzarlo",
   BG + A + '<rect x="0" y="0" width="70" height="200" rx="18" class="as-svg__cool"/>' +
   shape("M70 0 L320 0 L320 200 L70 200 Z", "as-svg__warm") +
   '<path d="M70 92 C130 92 160 70 210 74 C250 78 280 60 320 56 L320 82 C280 88 250 104 210 100 C160 96 130 118 70 118 Z" class="as-svg__cool"/>' +
   arrow(L, 90, 106, 250, 86, 3) + text(190, 140, "varios km río adentro", 16) + text(170, 40, "desembocadura", 15) + line(120, 48, 78, 96) + cross(150, 170, 8) +
   text(220, 176, "no cruzar", 15)),
}
LOTE.append(lesson(L, "Geografía", "geografia",
  "¿Qué es un tsunami y por qué se evacúa hacia zonas altas?", "Una serie de olas que crece al llegar a la costa y puede inundarla.",
  [card("c1", "portada", titulo="¿Qué es un tsunami y por qué se evacúa hacia zonas altas?", texto="Un tsunami puede inundar las zonas costeras. Por eso, ante un tsunami, la indicación es dirigirse a terrenos elevados.", fuentes=["senapred-tsunami"]),
   card("c2", "idea", titulo="Una serie de olas", texto="Un tsunami es una serie de olas. Lo causan sobre todo grandes sismos bajo el mar o cerca de su fondo, y también derrumbes submarinos o erupciones volcánicas.", fuentes=["noaa-tsunami", "senapred-tsunami"]),
   card("c3", "idea", titulo="Crece al llegar a la costa", texto="En mar profundo, un tsunami casi no se nota y puede viajar tan rápido como un avión. Al llegar a aguas poco profundas, frena y gana altura.", fuentes=["noaa-tsunami", "nos-tsunami"]),
   card("c4", "pregunta", pregunta="Estás en una zona de evacuación de la costa y sientes un sismo tan fuerte que te cuesta mantenerte en pie. ¿Qué haces?", correctaId="b", opciones=[
     ("a", "Espero un aviso antes de moverme", "No: SENAPRED indica evacuar de inmediato hacia un terreno elevado."),
     ("b", "Evacúo de inmediato hacia un terreno elevado", "¡Exacto! Ese sismo es la señal: hay que evacuar de inmediato."),
     ("c", "Bajo a la playa a mirar el mar", "No: hay que alejarse del mar y evacuar de inmediato hacia un terreno elevado.")], fuentes=["senapred-tsunami"]),
   card("c5", "idea", titulo="Puede llegar en minutos", texto="Si el sismo ocurre cerca de la costa, el tsunami puede llegar en pocos minutos, y sus efectos pueden durar varias horas. Uno originado lejos puede tardar horas en llegar.", fuentes=["senapred-tsunami"]),
   card("c6", "pregunta", pregunta="Después de un sismo, el mar se retira de forma inusual y deja ver el fondo. ¿Qué significa?", correctaId="a", opciones=[
     ("a", "Es una señal para evacuar de inmediato hacia un lugar alto", "¡Así es! El retiro inusual del mar puede anunciar un tsunami."),
     ("b", "Que el peligro ya pasó", "No: puede anunciar un tsunami. Hay que evacuar de inmediato hacia un lugar alto."),
     ("c", "Que es buen momento para caminar por el fondo", "No, es muy peligroso: hay que evacuar de inmediato hacia un lugar alto.")], fuentes=["senapred-tsunami", "noaa-tsunami"]),
   card("c7", "revelar", titulo="¿Y si no alcanzo a llegar?", texto="Lo primero es evacuar hacia un Punto de Encuentro o un Área de Seguridad. ¿Qué hacer si eso no es posible?",
        revelado="Como segunda alternativa, SENAPRED indica evacuar hacia un edificio de al menos ocho pisos y subir lo más alto posible.", fuentes=["senapred-tsunami"]),
   card("c8", "dato", texto="Un tsunami puede entrar varios kilómetros por los ríos y esteros. Por eso, al evacuar, hay que alejarse de las desembocaduras y no cruzarlos.", fuentes=["senapred-tsunami"])],
  ("El tsunami", ["Un tsunami es una serie de olas, causada sobre todo por grandes sismos bajo el mar.",
                  "Casi no se nota en mar profundo, pero gana altura al llegar a la costa y puede inundarla.",
                  "Si un sismo te impide estar en pie o el mar se retira, evacúa de inmediato hacia lo alto."]),
  [src("senapred-tsunami", "Servicio Nacional de Prevención y Respuesta ante Desastres (SENAPRED)", "Tsunami (Prepárate con SENAPRED)", "https://senapred.cl/tsunami/", "Secciones ¿Qué es un tsunami? y ¿Qué hacer en caso de tsunami?",
       ["Un tsunami se origina por sismos que afectan al fondo oceánico, remociones en masa, derrumbes submarinos, erupciones volcánicas u otros eventos", "Se manifiesta en la costa como una gran masa que puede inundar y causar destrucción en las zonas costeras", "Los tsunamis por sismos cercanos a la costa pueden llegar en pocos minutos y sus efectos pueden prolongarse varias horas", "Los tsunamis originados a cientos o miles de kilómetros tardan horas en llegar", "Si sientes un sismo que te dificulta mantenerte en pie y estás en un Área de Evacuación, evacúa inmediatamente hacia terrenos elevados", "Si después de un sismo el mar se retira de forma inusual, evacúa inmediatamente", "Prioriza la evacuación horizontal; solo como segunda alternativa, evacuación vertical hacia edificios de al menos ocho pisos, subiendo lo más alto posible", "Aléjate de desembocaduras; no cruces esteros o ríos: el tsunami puede ingresar por estos varios kilómetros"],
       ["c1", "c2", "c4", "c5", "c6", "c7", "c8"], HOY),
   src("noaa-tsunami", "NOAA (Administración Nacional Oceánica y Atmosférica de EE. UU.)", "The science behind tsunamis", "https://www.noaa.gov/explainers/science-behind-tsunamis", "Texto principal",
       ["Un tsunami es una serie de olas generada por un desplazamiento grande y repentino del océano", "Los grandes sismos bajo o cerca del fondo del océano son la causa más común", "En aguas profundas las olas pueden pasar inadvertidas; al acercarse a la costa ganan altura a medida que el agua es menos profunda", "Pueden viajar tan rápido como un avión a reacción en aguas profundas y frenan al llegar a aguas someras", "Señales naturales que pueden preceder a un tsunami: un sismo fuerte o largo, una desaparición inusual del agua y el rugido del agua"],
       ["c2", "c3", "c6"], HOY),
   src("nos-tsunami", "NOAA, National Ocean Service", "What is a tsunami?", "https://oceanservice.noaa.gov/facts/tsunami.html", "Texto completo",
       ["En el océano profundo las olas de un tsunami no aumentan mucho de altura", "A medida que avanzan hacia tierra, crecen al disminuir la profundidad", "Pueden viajar tan rápido como un avión a reacción sobre aguas profundas"],
       ["c3"], HOY)]))

# =================================================================== 04-12 desierto-florido (biología)
L = "desierto-florido"; A = arrow_def(L)
def ground(y=120):
    return shape(f"M0 {y} L320 {y} L320 200 L0 200 Z", "as-svg__warm")
def bulb(x, y, s=1.0):
    return shape(f"M{x} {y - 14 * s} C{x + 12 * s} {y - 4 * s} {x + 12 * s} {y + 10 * s} {x} {y + 10 * s} C{x - 12 * s} {y + 10 * s} {x - 12 * s} {y - 4 * s} {x} {y - 14 * s} Z", "as-svg__soft")
def seed(x, y):
    return f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" class="as-svg__fill"/>'
VIS[L] = {
 "c1": svg("El desierto, muy árido, cubierto de flores de colores bajo el sol",
   BG + sun(270, 40, 14) + shape("M0 140 C60 110 120 130 170 120 C220 110 270 126 320 116 L320 200 L0 200 Z", "as-svg__warm") +
   "".join(flower(x, y, 6, c) for x, y, c in ((40, 120, "as-svg__fill"), (80, 136, "as-svg__soft"), (120, 118, "as-svg__fill"), (160, 138, "as-svg__fill"), (200, 116, "as-svg__soft"), (240, 132, "as-svg__fill"), (282, 112, "as-svg__fill"))) +
   text(120, 46, "el desierto", 16) + text(120, 66, "más árido", 16) + text(160, 188, "se llena de colores", 16)),
 "c2": svg("Bajo el suelo esperan semillas latentes y bulbos o tubérculos",
   BG + ground(70) + text(160, 50, "suelo", 15) +
   "".join(seed(x, y) for x, y in ((40, 100), (70, 120), (110, 96), (140, 130), (60, 160), (120, 168))) +
   bulb(220, 120, 1.3) + bulb(270, 150, 1.1) + line(220, 102, 220, 70) + line(270, 134, 270, 70) +
   text(90, 192, "semillas", 15) + text(246, 192, "bulbos", 15)),
 "c3": svg("Cae lluvia sobre el desierto y las plantas en latencia despiertan y brotan",
   BG + A + shape("M40 50 C40 30 70 24 84 36 C96 18 130 22 132 44 C150 44 150 66 132 66 L50 66 C34 66 30 52 40 50 Z", "as-svg__soft") +
   "".join(line(x, 76, x - 6, 94, 'stroke-width="2"') for x in (56, 76, 96, 116)) +
   ground(140) + seed(80, 162) + arrow(L, 150, 110, 196, 110, 3) +
   flower(240, 92, 8) + seed(240, 162) + line(240, 162, 240, 122, 'stroke-width="2"') +
   text(86, 128, "lluvia", 16) + text(250, 46, "despiertan", 16) + text(160, 190, "latencia: a veces décadas", 15)),
 "c5": svg("Franja del norte de Chile: hay floraciones desde Arica y Parinacota hasta Coquimbo, y la gran floración ocurre en Atacama, entre Caldera y Chañaral de Aceituno",
   BG + '<rect x="40" y="16" width="50" height="170" rx="8" class="as-svg__soft"/>' + '<rect x="40" y="16" width="50" height="170" rx="8" class="as-svg__ink"/>' +
   box(40, 90, 50, 54, "as-svg__fill", 4) +
   text(100, 30, "Arica y Parinacota", 15, anchor="start") + text(100, 182, "Coquimbo", 15, anchor="start") +
   line(92, 92, 118, 92) + line(92, 142, 118, 142) +
   text(122, 98, "Caldera", 15, anchor="start") + text(122, 148, "Chañaral de Aceituno", 15, anchor="start") +
   text(200, 124, "gran floración", 15)),
 "c7": svg("Un guanaco come flores y ayuda a llevar las semillas a otras zonas: el jardinero del desierto florido",
   BG + A + shape("M60 120 C60 100 80 96 110 98 C130 98 140 100 146 110 L146 124 C140 130 70 132 60 120 Z", "as-svg__warm") +
   shape("M138 104 L150 50 L164 46 L168 56 L158 60 L150 110 Z", "as-svg__warm") +
   line(74, 126, 72, 160, 'stroke-width="4"') + line(92, 128, 92, 160, 'stroke-width="4"') + line(122, 128, 124, 160, 'stroke-width="4"') + line(138, 126, 140, 160, 'stroke-width="4"') +
   flower(186, 70, 7) + arrow(L, 190, 140, 280, 140, 3) + seed(214, 128) + seed(238, 128) + seed(262, 128) + flower(292, 104, 7) +
   text(110, 186, "guanaco", 16) + text(238, 176, "semillas a otras zonas", 15) + text(234, 34, "el jardinero", 16)),
 "c8": svg("La garra de león solo crece en un tramo corto de costa, entre la quebrada Tototal al norte y la quebrada Carrizal al sur",
   BG + '<rect x="0" y="0" width="90" height="200" rx="18" class="as-svg__cool"/>' +
   shape("M90 0 C80 50 100 100 86 150 C80 180 92 200 92 200 L320 200 L320 0 Z", "as-svg__warm") +
   '<ellipse cx="94" cy="100" rx="8" ry="32" class="as-svg__fill"/><ellipse cx="94" cy="100" rx="8" ry="32" class="as-svg__ink"/>' +
   line(96, 70, 130, 64) + line(96, 130, 130, 136) +
   text(134, 60, "quebrada Tototal", 15, anchor="start") + text(134, 142, "quebrada Carrizal", 15, anchor="start") +
   flower(250, 96, 9) + text(250, 30, "garra de león", 16) + text(220, 186, "solo en este tramo", 15)),
}
LOTE.append(lesson(L, "Biología", "biologia",
  "¿Por qué florece a veces el desierto de Atacama?", "Semillas y bulbos que esperan bajo el suelo hasta que llega la lluvia.",
  [card("c1", "portada", titulo="¿Por qué florece a veces el desierto de Atacama?", texto="Cada cierto tiempo, el desierto de Atacama, el más árido del mundo, se llena de colores. ¿Cómo es posible?", fuentes=["gob-florido"]),
   card("c2", "idea", titulo="Vida que espera bajo el suelo", texto="Bajo el suelo esperan semillas y bulbos. Algunas plantas germinan de semillas latentes, que esperan las lluvias, y otras crecen de bulbos o tubérculos.", fuentes=["gob-florido"]),
   card("c3", "idea", titulo="La lluvia las despierta", texto="Cuando llueve en el desierto se activan plantas que, en algunos sitios, permanecen en latencia durante décadas.", fuentes=["gob-florido"]),
   card("c4", "pregunta", pregunta="¿Cuántas especies de plantas pueden florecer en el desierto florido de Atacama?", correctaId="b", opciones=[
     ("a", "Unas pocas, menos de diez", "No: son muchas más. Se han contado más de 200 especies nativas."),
     ("b", "Más de 200", "¡Exacto! Se han contado más de 200 especies nativas de plantas."),
     ("c", "Solo una", "No: se han contado más de 200 especies nativas de plantas.")], fuentes=["gob-florido"]),
   card("c5", "idea", titulo="Dónde ocurre", texto="Puede haber floraciones desde la región de Arica y Parinacota hasta la de Coquimbo. Pero la gran floración ocurre en la región de Atacama, entre Chañaral de Aceituno y Caldera.", fuentes=["gob-florido"]),
   card("c6", "pregunta", pregunta="Visitas el desierto florido. ¿Qué es lo correcto?", correctaId="c", opciones=[
     ("a", "Llevarse unos bulbos para plantarlos en casa", "No: las semillas y bulbos solo crecen en su ambiente natural. Lo correcto es mirar sin pisar ni cortar."),
     ("b", "Cortar algunas flores para un ramo", "No: si se cortan o se aplastan las flores, el fenómeno dura menos."),
     ("c", "Mirar y fotografiar, sin pisar ni cortar plantas", "¡Así es! El mejor recuerdo se lo lleva la cámara, no las manos.")], fuentes=["gob-florido"]),
   card("c7", "revelar", titulo="El jardinero del desierto", texto="A un animal nativo se le considera el jardinero del desierto florido. ¿Cuál es, y por qué?",
        revelado="El guanaco. Los animales nativos se alimentan de las flores y así ayudan a llevar las semillas a otras zonas, donde pueden germinar.", fuentes=["gob-florido"]),
   card("c8", "dato", texto="La garra de león, llamada la reina de las flores, solo se puede ver en un pequeño tramo de costa, entre la quebrada Carrizal y la quebrada Tototal.", fuentes=["gob-florido"])],
  ("El desierto florido", ["Bajo el suelo del desierto esperan semillas y bulbos en latencia.",
                           "Cuando llueve, despiertan y pueden florecer más de 200 especies nativas.",
                           "La gran floración ocurre en Atacama; para cuidarla, no se pisan ni se cortan las flores."]),
  [src("gob-florido", "Gobierno de Chile (gob.cl), con información de CONAF", "Vive el Desierto Florido: infórmate, disfruta y cuida este fenómeno natural único y maravilloso de la región de Atacama", "https://www.gob.cl/noticias/vive-el-desierto-florido-informate-disfruta-y-cuida-este-fenomeno-natural-unico-y-maravilloso-de-la-region-de-atacama/", "Texto completo",
       ["Cada cierto tiempo el desierto de Atacama, el más árido del mundo, se llena de colores", "Cuando llueve se activan plantas anuales y otras estructuras que permanecen en latencia durante décadas en algunos sitios, desde la región de Arica y Parinacota hasta la de Coquimbo", "Las más de 200 especies con grandes extensiones de flores se dan en la región de Atacama, desde Chañaral de Aceituno por el sur hasta Caldera por el norte", "Se han contabilizado más de 200 especies nativas; algunas germinan de semillas latentes que esperan las lluvias y otras crecen de bulbos o tubérculos", "No pisar las plantas, no cortar flores ni recolectar semillas ni bulbos: solo crecerán en su ambiente natural; si se cortan o aplastan, la vida del fenómeno disminuirá", "Los animales nativos se alimentan de las flores y facilitan el transporte de semillas y su germinación en otras zonas; el guanaco es considerado el jardinero del desierto florido", "La garra de león, la reina de las flores, solo se puede observar en un pequeño tramo costero entre la quebrada Carrizal por el sur y la quebrada Tototal por el norte"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8"], HOY)]))

# =================================================================== 05-12 microondas-calienta (tecnología)
L = "microondas-calienta"; A = arrow_def(L)
def oven(x, y, w=200, h=120):
    return (box(x, y, w, h, "as-svg__warm", 10) + box(x + 12, y + 12, w - 64, h - 24, "as-svg__soft", 6) +
            box(x + w - 40, y + 16, 26, 40, "as-svg__fill", 4) + disc(x + w - 27, y + 78, 7, "as-svg__soft"))
def plate(x, y, w=60):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="7" class="as-svg__fill"/><ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="7" class="as-svg__ink"/>'
VIS[L] = {
 "c1": svg("Un horno microondas con un plato adentro, más rápido que un horno común",
   BG + oven(60, 40, 200, 120) + plate(128, 128, 70) + wavy(100, 70, 156, 70, 3, 4) + wavy(100, 92, 156, 92, 3, 4) +
   text(160, 26, "¿qué pasa dentro?", 16) + text(160, 186, "más rápido que un horno común", 15)),
 "c2": svg("Dentro del horno, un aparato llamado magnetrón produce microondas, ondas de energía parecidas a las de radio",
   BG + A + box(24, 70, 90, 60, "as-svg__fill", 8) + text(69, 150, "magnetrón", 16) +
   wavy(124, 84, 290, 84, 6, 6) + wavy(124, 116, 290, 116, 6, 6) +
   text(206, 50, "microondas", 17) + text(206, 160, "parecidas a las", 15) + text(206, 178, "ondas de radio", 15)),
 "c3": svg("El metal refleja las microondas, el vidrio, el papel y el plástico las dejan pasar, y los alimentos las absorben",
   BG + A +
   box(70, 50, 14, 80, "as-svg__ink", 2) + arrow(L, 20, 70, 66, 90, 2) + arrow(L, 66, 92, 20, 112, 2) + text(52, 160, "metal:", 15) + text(52, 178, "rebotan", 15) +
   box(150, 50, 14, 80, "as-svg__soft", 2) + arrow(L, 116, 90, 196, 90, 2) + text(156, 160, "vidrio, papel,", 15) + text(156, 178, "plástico: pasan", 15) +
   box(250, 60, 50, 60, "as-svg__fill", 10) + arrow(L, 210, 90, 246, 90, 2) + text(268, 160, "alimento:", 15) + text(268, 178, "absorbe", 15)),
 "c5": svg("Un alimento grueso en corte: las capas de afuera se calientan primero y el calor pasa hacia el centro",
   BG + A + '<ellipse cx="120" cy="100" rx="90" ry="64" class="as-svg__fill"/><ellipse cx="120" cy="100" rx="56" ry="38" class="as-svg__soft"/><ellipse cx="120" cy="100" rx="90" ry="64" class="as-svg__ink"/><ellipse cx="120" cy="100" rx="56" ry="38" class="as-svg__ink"/>' +
   arrow(L, 46, 100, 72, 100, 2) + arrow(L, 194, 100, 168, 100, 2) + arrow(L, 120, 44, 120, 66, 2) +
   text(120, 106, "centro", 15) + text(266, 70, "afuera:", 15) + text(266, 88, "microondas", 15) + text(266, 130, "centro:", 15) + text(266, 148, "calor que pasa", 15) +
   text(120, 190, "no de adentro hacia afuera", 15)),
 "c7": svg("Un plato con comida: la energía de las microondas se transforma en calor y la comida no queda radiactiva",
   BG + A + plate(90, 120, 110) + '<ellipse cx="90" cy="110" rx="34" ry="14" class="as-svg__warm"/><ellipse cx="90" cy="110" rx="34" ry="14" class="as-svg__ink"/>' +
   text(220, 60, "energía", 16) + arrow(L, 220, 70, 220, 100, 2) + text(220, 122, "calor", 16) + check(220, 158, 10) +
   text(160, 192, "no queda radiactiva", 16)),
 "c8": svg("Una taza con agua sola puede saltar de golpe al moverla; con café o azúcar agregados antes, el riesgo baja",
   BG + box(44, 70, 64, 70, "as-svg__soft", 8) + '<path d="M108 88 C126 88 126 120 108 120" class="as-svg__ink" stroke-width="3"/>' +
   line(60, 58, 52, 40, 'stroke-width="2"') + line(76, 56, 76, 34, 'stroke-width="2"') + line(92, 58, 100, 40, 'stroke-width="2"') +
   text(80, 166, "agua sola:", 15) + text(80, 184, "puede saltar", 15) +
   box(200, 70, 64, 70, "as-svg__fill", 8) + '<path d="M264 88 C282 88 282 120 264 120" class="as-svg__ink" stroke-width="3"/>' +
   text(240, 166, "con café o azúcar", 15) + text(240, 184, "antes: menos riesgo", 15)),
}
LOTE.append(lesson(L, "Tecnología", "tecnologia",
  "¿Cómo calienta la comida un horno microondas?", "Ondas que rebotan en el metal y hacen vibrar el agua de los alimentos.",
  [card("c1", "portada", titulo="¿Cómo calienta la comida un horno microondas?", texto="El horno microondas cocina la comida más rápido que un horno común. ¿Qué pasa adentro?", fuentes=["fda-microondas"]),
   card("c2", "idea", titulo="Ondas parecidas a las de radio", texto="Las microondas son ondas de energía, parecidas a las ondas de radio. Dentro del horno las produce un aparato llamado magnetrón.", fuentes=["fda-microondas"]),
   card("c3", "idea", titulo="Rebotan, pasan o se absorben", texto="El metal refleja las microondas; el vidrio, el papel y el plástico las dejan pasar; y los alimentos las absorben.", fuentes=["fda-microondas"]),
   card("c4", "pregunta", pregunta="¿Qué hacen las microondas dentro de la comida?", correctaId="a", opciones=[
     ("a", "Hacen vibrar sus moléculas de agua, y esa vibración produce calor", "¡Exacto! Por eso los alimentos con mucha agua, como las verduras frescas, se cocinan más rápido."),
     ("b", "La calientan con una resistencia, como una tostadora", "No: las microondas hacen vibrar las moléculas de agua de la comida, y eso produce calor."),
     ("c", "La vuelven radiactiva", "No: la energía se transforma en calor. Las microondas hacen vibrar las moléculas de agua.")], fuentes=["fda-microondas"]),
   card("c5", "idea", titulo="No calienta de adentro hacia afuera", texto="En un alimento grueso, las microondas calientan sobre todo las capas de afuera. El centro se cocina después, con el calor que pasa desde esas capas.", fuentes=["fda-microondas"]),
   card("c6", "pregunta", pregunta="¿Por qué no se recomienda usar ollas de metal o papel aluminio en el microondas?", correctaId="b", opciones=[
     ("a", "Porque el metal se derrite al instante", "No: el problema es que el metal refleja las microondas."),
     ("b", "Porque reflejan las microondas: la comida se cocina dispareja y el horno se puede dañar", "¡Así es! Por eso se usan recipientes de vidrio, papel, cerámica o plástico apto."),
     ("c", "Porque el metal enfría la comida", "No: el metal refleja las microondas, la comida se cocina dispareja y el horno se puede dañar.")], fuentes=["fda-microondas"]),
   card("c7", "revelar", titulo="¿Queda radiactiva la comida?", texto="Hay quienes temen que el microondas deje la comida radiactiva. ¿Es así?",
        revelado="No. La energía de las microondas se transforma en calor cuando la comida la absorbe, y no la vuelve radiactiva ni la contamina.", fuentes=["fda-microondas"]),
   card("c8", "dato", texto="El agua sola, en una taza limpia, puede pasar su punto de hervor sin burbujear y saltar de golpe al mover la taza. Agregar café o azúcar antes de calentarla reduce mucho ese riesgo.", fuentes=["fda-microondas"])],
  ("El microondas", ["El magnetrón produce microondas: el metal las refleja y el vidrio, el papel y el plástico las dejan pasar.",
                     "Los alimentos las absorben: hacen vibrar el agua, y esa vibración produce calor.",
                     "Las capas de afuera se calientan primero; el centro se cocina con el calor que pasa desde ellas."]),
  [src("fda-microondas", "Administración de Alimentos y Medicamentos de EE. UU. (FDA)", "Microwave Ovens", "https://www.fda.gov/radiation-emitting-products/resources-you-radiation-emitting-products/microwave-ovens", "Introducción y secciones What is Microwave Radiation?, Cooking with Microwaves y Avoiding Injuries from Super-Heated Water",
       ["Los hornos microondas calientan la comida con microondas, una forma de radiación electromagnética parecida a las ondas de radio", "Un aparato llamado magnetrón produce las microondas dentro del horno", "Las microondas se reflejan en el metal, atraviesan el vidrio, el papel, el plástico y materiales similares, y son absorbidas por los alimentos", "Las microondas hacen vibrar las moléculas de agua de los alimentos, lo que produce el calor que los cocina; los alimentos con mucha agua, como las verduras frescas, se cocinan más rápido", "La energía se transforma en calor al ser absorbida y no vuelve la comida radiactiva ni contaminada", "No cocinan de adentro hacia afuera: en alimentos gruesos las capas externas se calientan sobre todo por microondas y el interior por conducción del calor desde esas capas", "Los alimentos se cocinan más rápido que en la cocina convencional", "Las ollas de metal o el papel aluminio reflejan las microondas, lo que cocina la comida en forma dispareja y puede dañar el horno; se usan recipientes de vidrio, papel, cerámica o plástico", "El agua sobrecalentada en una taza limpia no parece hervir y puede estallar al moverla; agregar café instantáneo o azúcar antes de calentar reduce mucho el riesgo"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8"], HOY)]))

# =================================================================== 06-12 pan-tostado (cocina)
L = "pan-tostado"; A = arrow_def(L)
def slice_(x, y, s=1.0, cls="as-svg__warm"):
    d = (f"M{x - 34 * s} {y + 40 * s} L{x - 34 * s} {y - 10 * s} C{x - 50 * s} {y - 14 * s} {x - 48 * s} {y - 44 * s} {x - 20 * s} {y - 42 * s} "
         f"C{x - 8 * s} {y - 56 * s} {x + 8 * s} {y - 56 * s} {x + 20 * s} {y - 42 * s} C{x + 48 * s} {y - 44 * s} {x + 50 * s} {y - 14 * s} {x + 34 * s} {y - 10 * s} "
         f"L{x + 34 * s} {y + 40 * s} Z")
    return shape(d, cls)
def flame(x, y, s=1.0):
    return shape(f"M{x} {y - 24 * s} C{x + 14 * s} {y - 8 * s} {x + 14 * s} {y + 10 * s} {x} {y + 12 * s} C{x - 14 * s} {y + 10 * s} {x - 14 * s} {y - 8 * s} {x} {y - 24 * s} Z", "as-svg__sun")
VIS[L] = {
 "c1": svg("Una rebanada de pan clara y, tras el calor, una tostada café",
   BG + A + slice_(70, 96, 1.0, "as-svg__soft") + arrow(L, 122, 96, 196, 96, 3) + flame(159, 70, 0.8) + slice_(250, 96, 1.0, "as-svg__fill") +
   text(70, 168, "pan", 16) + text(250, 168, "tostada", 16) + text(160, 192, "cambia el color y el sabor", 15)),
 "c2": svg("Proteínas y azúcares del alimento, con calor, reaccionan y dan color café y un sabor distinto: la reacción de Maillard",
   BG + A + box(20, 40, 100, 40, "as-svg__soft", 8) + text(70, 66, "proteínas", 15) +
   box(20, 100, 100, 40, "as-svg__soft", 8) + text(70, 126, "azúcares", 15) +
   flame(150, 90, 0.9) + arrow(L, 172, 90, 206, 90, 3) +
   box(210, 60, 96, 60, "as-svg__fill", 8) + text(258, 86, "color café", 15) + text(258, 106, "y sabor", 15) +
   text(160, 180, "reacción de Maillard", 17)),
 "c3": svg("Un termómetro con la marca de 140 grados: la reacción en general empieza por sobre esa temperatura y depende del calor, la humedad y el tiempo",
   BG + box(60, 20, 26, 130, "as-svg__soft", 13) + disc(73, 158, 18, "as-svg__fill") + '<rect x="66" y="70" width="14" height="80" class="as-svg__fill"/>' +
   line(90, 70, 120, 70, 'stroke-width="2"') + text(124, 76, "140 °C", 17, anchor="start") +
   text(124, 100, "en general empieza", 15, anchor="start") + text(124, 118, "por sobre esta marca", 15, anchor="start") +
   text(206, 166, "depende del calor,", 15) + text(206, 184, "la humedad y el tiempo", 15)),
 "c5": svg("De la reacción salen cientos de compuestos de sabor; cada alimento forma su propio conjunto",
   BG + A + flame(60, 110, 1.2) + arrow(L, 86, 104, 128, 104, 3) +
   "".join(disc(x, y, r, c) for x, y, r, c in ((160, 70, 10, "as-svg__fill"), (196, 58, 8, "as-svg__soft"), (230, 76, 12, "as-svg__fill"), (268, 60, 9, "as-svg__soft"),
                                             (176, 108, 9, "as-svg__soft"), (214, 116, 11, "as-svg__fill"), (254, 104, 8, "as-svg__soft"), (288, 118, 10, "as-svg__fill"), (196, 146, 8, "as-svg__fill"), (244, 146, 9, "as-svg__soft"))) +
   text(224, 30, "cientos de sabores", 16) + text(160, 186, "cada alimento, su propio conjunto", 15)),
 "c7": svg("Un matraz de laboratorio con la etiqueta del químico francés Maillard, que da nombre a la reacción",
   BG + shape("M140 30 L180 30 L180 40 L174 40 L174 82 L214 150 C220 162 212 170 200 170 L120 170 C108 170 100 162 106 150 L146 82 L146 40 L140 40 Z", "as-svg__soft") +
   '<path d="M126 132 L194 132 L208 156 C212 164 206 168 198 168 L122 168 C114 168 108 164 112 156 Z" class="as-svg__fill"/>' +
   text(160, 194, "Louis Camille Maillard, químico francés", 15)),
 "c8": svg("La misma reacción que dora el pan da color al café, al chocolate y al jarabe de arce",
   BG + box(30, 70, 60, 60, "as-svg__fill", 6) + '<path d="M90 86 C108 86 108 114 90 114" class="as-svg__ink" stroke-width="3"/>' + text(60, 160, "café", 16) +
   box(130, 66, 60, 70, "as-svg__fill", 4) + line(130, 89, 190, 89) + line(130, 112, 190, 112) + line(160, 66, 160, 136) + text(160, 160, "chocolate", 16) +
   shape("M246 136 L246 82 L256 70 L256 54 L270 54 L270 70 L280 82 L280 136 Z", "as-svg__fill") + text(263, 160, "jarabe", 16) + text(263, 178, "de arce", 16) +
   text(160, 34, "la misma reacción", 16)),
}
LOTE.append(lesson(L, "Química en la cocina", "cocina",
  "¿Por qué el pan tostado se pone café?", "Proteínas y azúcares que reaccionan con el calor y crean color y sabor.",
  [card("c1", "portada", titulo="¿Por qué el pan tostado se pone café?", texto="Al tostar el pan, cambian su color y su sabor. Detrás hay una reacción química.", fuentes=["illinois-maillard"]),
   card("c2", "idea", titulo="La reacción de Maillard", texto="Al calentarse, las proteínas y los azúcares del alimento reaccionan entre sí. Así aparecen el color café y un sabor distinto: es la reacción de Maillard.", fuentes=["illinois-maillard", "kstate-maillard"]),
   card("c3", "idea", titulo="Hace falta mucho calor", texto="En general, la reacción de Maillard comienza recién por sobre los 140 °C. Depende del calor, de la humedad y del tiempo.", fuentes=["kstate-maillard", "illinois-maillard"]),
   card("c4", "pregunta", pregunta="¿Por qué una papa asada se dora y una papa hervida no?", correctaId="a", opciones=[
     ("a", "Porque la hervida conserva mucha agua y no llega a temperaturas tan altas", "¡Exacto! El asado en seco alcanza altas temperaturas y evapora el agua."),
     ("b", "Porque la papa hervida no tiene azúcares", "No: es la misma papa. La hervida conserva mucha agua y no llega a temperaturas tan altas."),
     ("c", "Porque el agua le borra el color café", "No: la hervida nunca llega a dorarse, porque conserva mucha agua y no alcanza temperaturas tan altas.")], fuentes=["illinois-maillard"]),
   card("c5", "idea", titulo="Cientos de sabores", texto="En el proceso se forman cientos de compuestos de sabor distintos. Cada tipo de alimento forma su propio conjunto.", fuentes=["kstate-maillard"]),
   card("c6", "pregunta", pregunta="¿En qué se diferencia la caramelización de la reacción de Maillard?", correctaId="b", opciones=[
     ("a", "Son exactamente lo mismo", "No: se parecen, pero la caramelización ocurre solo con azúcares."),
     ("b", "La caramelización ocurre solo con azúcares; la de Maillard junta azúcares y proteínas", "¡Así es! Ambas doran los alimentos, pero son reacciones distintas."),
     ("c", "La caramelización ocurre sin calor", "No: también necesita calor. La diferencia es que ocurre solo con azúcares.")], fuentes=["kstate-maillard"]),
   card("c7", "revelar", titulo="¿Por qué se llama así?", texto="El nombre de esta reacción viene de una persona. ¿De quién?",
        revelado="Del químico francés Louis Camille Maillard.", fuentes=["illinois-maillard"]),
   card("c8", "dato", texto="La misma reacción que dora el pan da su color a otros alimentos, como el café, el chocolate y el jarabe de arce.", fuentes=["kstate-maillard", "illinois-maillard"])],
  ("El pan tostado", ["Al calentar el pan, sus proteínas y azúcares reaccionan: es la reacción de Maillard.",
                      "En general empieza por sobre los 140 °C y depende del calor, la humedad y el tiempo.",
                      "Produce el color café y cientos de compuestos de sabor."]),
  [src("illinois-maillard", "Illinois Extension (University of Illinois)", "Maillard reactions change the tastes of your food", "https://extension.illinois.edu/blogs/simply-nutritious-quick-and-delicious/2021-11-19-maillard-reactions-change-tastes-your-food", "Texto principal",
       ["La reacción de Maillard convierte el pan en tostada y tuesta el café", "Lleva el nombre del químico francés Louis Camille Maillard", "Ocurre cuando se calientan las proteínas y los azúcares de los alimentos, y produce un color café y un sabor característico", "La reacción depende del calor, la humedad y el tiempo", "Una papa asada, con calor seco y alta temperatura que evapora el agua, tiene reacción de Maillard; una papa hervida o al vapor no, por el menor tiempo, la menor temperatura y el alto nivel de agua"],
       ["c1", "c2", "c3", "c4", "c7", "c8"], HOY),
   src("kstate-maillard", "Kansas State University, K-State Research and Extension", "The Maillard Reaction", "https://www.k-state.edu/news/wild-west-district/articles/2022/08/the-maillard-reaction.html", "Texto principal",
       ["El dorado, o reacción de Maillard, crea sabor y cambia el color de los alimentos", "En general comienza recién por sobre los 140 °C (285 °F)", "Es una reacción química entre un aminoácido y un azúcar reductor, que suele requerir calor", "Se crean cientos de compuestos de sabor distintos; cada tipo de alimento tiene su propio conjunto", "Es responsable del dorado del pan al tostarlo y del color del café, el chocolate, la cerveza y el jarabe de arce", "No debe confundirse con la caramelización, que ocurre con azúcares"],
       ["c2", "c3", "c5", "c6", "c8"], HOY)]))

# =================================================================== 07-12 eco-sonido (física)
L = "eco-sonido"; A = arrow_def(L)
def arcs(x, y, n=3, r0=12, step=10, right=True):
    sw = 1 if right else 0
    return "".join(f'<path d="M{x} {y - r0 - i * step} A{r0 + i * step} {r0 + i * step} 0 0 {sw} {x} {y + r0 + i * step}" class="as-svg__ink" stroke-width="2"/>' for i in range(n))
def dolphin(x, y, s=1.0):
    d = (f"M{x - 50 * s} {y} C{x - 30 * s} {y - 22 * s} {x + 20 * s} {y - 24 * s} {x + 44 * s} {y - 6 * s} L{x + 60 * s} {y - 4 * s} "
         f"L{x + 46 * s} {y + 4 * s} C{x + 20 * s} {y + 16 * s} {x - 30 * s} {y + 14 * s} {x - 50 * s} {y} Z")
    tail = f"M{x - 48 * s} {y} L{x - 64 * s} {y - 12 * s} L{x - 60 * s} {y} L{x - 64 * s} {y + 12 * s} Z"
    fin = f"M{x - 4 * s} {y - 18 * s} L{x - 14 * s} {y - 34 * s} L{x + 10 * s} {y - 20 * s} Z"
    return shape(tail, "as-svg__cool") + shape(fin, "as-svg__cool") + shape(d, "as-svg__cool") + f'<circle cx="{f(x + 34 * s)}" cy="{f(y - 8 * s)}" r="2" class="as-svg__label"/>'
VIS[L] = {
 "c1": svg("Una voz entre las paredes de un cañón: el sonido va, choca con la pared y vuelve repetido",
   BG + A + shape("M0 0 L60 0 L70 60 L54 120 L66 200 L0 200 Z", "as-svg__warm") + shape("M320 0 L250 0 L262 70 L246 130 L258 200 L320 200 Z", "as-svg__warm") +
   disc(110, 110, 10, "as-svg__fill") + text(110, 140, "tú", 15) + arcs(124, 110, 3, 10, 10) +
   arrow(L, 150, 96, 236, 96, 2) + arrow(L, 236, 124, 150, 124, 2) +
   text(192, 86, "va", 15) + text(192, 150, "vuelve", 15) + text(160, 190, "¿una segunda voz?", 16)),
 "c2": svg("El eco es sonido reflejado: rebota en una superficie, como la pared de un cañón, y vuelve",
   BG + A + box(270, 20, 30, 160, "as-svg__warm", 4) + text(285, 196, "pared", 15) +
   disc(50, 100, 10, "as-svg__fill") + arcs(64, 100, 2, 10, 10) +
   arrow(L, 90, 86, 262, 86, 3) + arrow(L, 262, 114, 90, 114, 3) +
   text(176, 72, "sonido", 16) + text(176, 140, "eco: vuelve", 16)),
 "c3": svg("Como un espejo con la luz, una superficie dura refleja el sonido con el mismo ángulo con que llegó",
   BG + A + '<rect x="30" y="150" width="260" height="14" class="as-svg__warm"/><rect x="30" y="150" width="260" height="14" class="as-svg__ink"/>' +
   line(160, 150, 160, 40, 'stroke-dasharray="4 4"') +
   arrow(L, 70, 60, 156, 146, 3) + arrow(L, 164, 146, 250, 60, 3) +
   '<path d="M146 122 A30 30 0 0 1 160 118" class="as-svg__ink" stroke-width="2"/><path d="M160 118 A30 30 0 0 1 174 122" class="as-svg__ink" stroke-width="2"/>' +
   text(88, 124, "llega", 15) + text(232, 124, "sale", 15) + text(160, 186, "superficie dura", 15) + text(160, 30, "mismo ángulo", 16)),
 "c5": svg("Una pared cercana devuelve el eco pronto; una lejana, más tarde",
   BG + A + disc(36, 60, 9, "as-svg__fill") + box(120, 40, 16, 40, "as-svg__warm", 2) + arrow(L, 50, 54, 114, 54, 2) + arrow(L, 114, 68, 50, 68, 2) +
   text(220, 64, "cerca: vuelve pronto", 15) +
   disc(36, 140, 9, "as-svg__fill") + box(280, 120, 16, 40, "as-svg__warm", 2) + arrow(L, 50, 134, 274, 134, 2) + arrow(L, 274, 148, 50, 148, 2) +
   text(160, 182, "lejos: tarda más", 15)),
 "c7": svg("Un delfín emite clics que rebotan en un pez y vuelven como eco: así sabe a qué distancia está",
   BG + A + dolphin(80, 100, 1.0) + arcs(146, 96, 3, 8, 9) + arrow(L, 176, 86, 240, 86, 2) + arrow(L, 240, 110, 176, 110, 2) +
   shape("M250 98 C262 84 286 84 296 98 C286 112 262 112 250 98 Z", "as-svg__fill") + '<path d="M296 98 L310 88 L310 108 Z" class="as-svg__fill"/>' +
   text(208, 70, "clics", 15) + text(208, 134, "eco", 15) + text(160, 182, "distancia por el eco", 16)),
 "c8": svg("Un delfín detecta con su eco una pelota del tamaño de una de golf a casi una cancha de fútbol americano de distancia",
   BG + dolphin(70, 90, 0.8) + disc(290, 90, 6, "as-svg__soft") +
   line(70, 130, 290, 130, 'stroke-dasharray="6 5"') + line(70, 122, 70, 138) + line(290, 122, 290, 138) +
   text(180, 156, "casi una cancha", 15) + text(180, 174, "de fútbol americano", 15) + text(260, 60, "pelota de golf", 15)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Por qué se produce el eco?", "El sonido rebota en las superficies duras y vuelve a nuestros oídos.",
  [card("c1", "portada", titulo="¿Por qué se produce el eco?", texto="En un cañón, un túnel o una sala grande, a veces la voz se repite. ¿De dónde sale esa segunda voz?", fuentes=["dosits-reflexion"]),
   card("c2", "idea", titulo="Sonido que rebota", texto="El eco es sonido reflejado: el sonido rebota en una superficie, como la pared de un cañón, y vuelve hasta ti.", fuentes=["dosits-reflexion"]),
   card("c3", "idea", titulo="Como un espejo", texto="Así como un espejo refleja la luz, las superficies duras reflejan el sonido. El sonido sale rebotado con el mismo ángulo con que llegó.", fuentes=["dosits-reflexion"]),
   card("c4", "pregunta", pregunta="En el fondo del mar, ¿qué refleja mejor el sonido?", correctaId="a", opciones=[
     ("a", "Un fondo de roca dura", "¡Exacto! La roca dura refleja mejor el sonido que la arena con agua."),
     ("b", "Un fondo de arena con agua", "No: la arena con agua deja pasar más sonido. La roca dura lo refleja mejor."),
     ("c", "Los dos reflejan igual", "No: la roca dura refleja mejor el sonido que la arena con agua.")], fuentes=["dosits-reflexion"]),
   card("c5", "idea", titulo="Más lejos, más demora", texto="Mientras más lejos está lo que refleja el sonido, más tarda en volver el eco.", fuentes=["dosits-usos"]),
   card("c6", "pregunta", pregunta="Un barco envía un sonido hacia el fondo y el eco vuelve 4 segundos después. En el mar, el sonido recorre en promedio 1.500 metros por segundo. ¿A qué profundidad está el fondo?", correctaId="b", opciones=[
     ("a", "A 6.000 metros", "No: esos 4 segundos incluyen la ida y la vuelta. La ida dura 2 segundos: 2 × 1.500 = 3.000 metros."),
     ("b", "A 3.000 metros", "¡Así es! La ida dura la mitad, 2 segundos: 2 × 1.500 = 3.000 metros. Así mide profundidades el sonar."),
     ("c", "A 1.500 metros", "No: la ida dura 2 segundos, y en ese tiempo el sonido recorre 2 × 1.500 = 3.000 metros.")], fuentes=["dosits-usos", "nos-sonar"]),
   card("c7", "revelar", titulo="Ver con el oído", texto="Los delfines encuentran alimento de noche o en aguas turbias, donde no se ve bien. ¿Cómo lo hacen?",
        revelado="Con ecolocalización: emiten clics y escuchan el eco que vuelve. Por el tiempo que tarda el eco, saben a qué distancia está un objeto.", fuentes=["dosits-usos"]),
   card("c8", "dato", texto="Con su eco, un delfín puede detectar un objeto del tamaño de una pelota de golf a casi una cancha de fútbol americano de distancia.", fuentes=["dosits-usos"])],
  ("El eco", ["El eco es sonido que rebota en una superficie y vuelve.",
              "Las superficies duras reflejan mejor el sonido, como un espejo refleja la luz.",
              "Mientras más lejos está lo que refleja, más tarda el eco: así miden distancias el sonar y los delfines."]),
  [src("dosits-reflexion", "University of Rhode Island, Discovery of Sound in the Sea (DOSITS)", "Reflection", "https://dosits.org/science/movement/how-does-sound-move/reflection/", "Texto completo",
       ["Los ecos se oyen cuando la voz se repite en salas grandes, cañones o túneles", "Los ecos son reflexiones: el sonido rebota en una superficie, como las paredes de un cañón, y vuelve", "Así como un espejo refleja la luz, las superficies duras reflejan el sonido", "El ángulo de incidencia es igual al ángulo de reflexión", "Un fondo marino de roca dura refleja mejor el sonido que la arena con agua"],
       ["c1", "c2", "c3", "c4"], HOY),
   src("dosits-usos", "University of Rhode Island, Discovery of Sound in the Sea (DOSITS)", "How do people and animals use sound in the sea?", "https://dosits.org/science/sounds-in-the-sea/people-animals-use/", "Texto completo",
       ["La distancia a un objeto se calcula midiendo el tiempo entre el envío del sonido y la llegada del eco", "Ejemplo: si pasan 4 segundos, el sonido tardó 2 en ir y 2 en volver; con una velocidad media de 1.500 m/s en el agua de mar, el objeto está a unos 3.000 metros", "La ecolocalización permite a los mamíferos marinos navegar y alimentarse de noche y en aguas profundas o turbias", "Emiten clics que rebotan en los objetos; mientras más lejos está el objeto, más tarda en volver el eco", "Los delfines detectan objetos del tamaño de una pelota de golf a casi un campo de fútbol (americano) de distancia"],
       ["c5", "c6", "c7", "c8"], HOY),
   src("nos-sonar", "NOAA, National Ocean Service", "What is sonar?", "https://oceanservice.noaa.gov/facts/sonar.html", "Sección Active Sonar",
       ["El sonar activo emite un pulso de sonido; si hay un objeto en su camino, el sonido rebota y vuelve como eco", "Midiendo el tiempo entre la emisión y la recepción del pulso, se determina la distancia al objeto", "NOAA usa el sonar para cartografiar el fondo marino"],
       ["c6"], HOY)]))

# =================================================================== 08-12 violeta-parra (arte)
L = "violeta-parra"; A = arrow_def(L)
def guitar(x, y, s=1.0):
    body = (f"M{x} {y - 30 * s} C{x + 22 * s} {y - 30 * s} {x + 22 * s} {y - 8 * s} {x + 14 * s} {y} C{x + 30 * s} {y + 8 * s} {x + 30 * s} {y + 44 * s} {x} {y + 44 * s} "
            f"C{x - 30 * s} {y + 44 * s} {x - 30 * s} {y + 8 * s} {x - 14 * s} {y} C{x - 22 * s} {y - 8 * s} {x - 22 * s} {y - 30 * s} {x} {y - 30 * s} Z")
    return (shape(body, "as-svg__warm") + f'<circle cx="{x}" cy="{f(y + 14 * s)}" r="{f(8 * s)}" class="as-svg__ink"/>' +
            box(x - 4 * s, y - 92 * s, 8 * s, 64 * s, "as-svg__fill", 2) + line(x, y - 90 * s, x, y + 34 * s))
def note(x, y):
    return f'<ellipse cx="{x}" cy="{y}" rx="6" ry="4.5" class="as-svg__label"/>' + line(x + 6, y, x + 6, y - 22, 'stroke-width="2"') + line(x + 6, y - 22, x + 14, y - 16, 'stroke-width="2"')
def arpillera(x, y, w=110, h=80):
    out = box(x, y, w, h, "as-svg__soft", 4)
    out += f'<rect x="{x + 6}" y="{y + 6}" width="{w - 12}" height="{h - 12}" rx="2" class="as-svg__ink" stroke-dasharray="3 3"/>'
    r = min(7, h / 8)
    q = lambda v: round(v, 1)
    out += sun(q(x + w * 0.74), q(y + max(h * 0.3, r + 12)), q(r)) + flower(q(x + w * 0.24), q(y + h * 0.45), q(min(6, h / 9)), "as-svg__fill", q(h * 0.25)) + flower(q(x + w * 0.45), q(y + h * 0.5), q(min(5, h / 10)), "as-svg__fill", q(h * 0.2))
    return out
VIS[L] = {
 "c1": svg("Una guitarra y notas musicales: referente de la música popular chilena para el mundo",
   BG + guitar(90, 110, 0.9) + note(170, 60) + note(200, 44) + note(230, 64) +
   text(232, 120, "música popular", 16) + text(232, 140, "chilena", 16) + text(232, 172, "para el mundo", 15)),
 "c2": svg("Cinco facetas de su obra: artista de radio, compositora, recopiladora folclórica, artista plástica y poeta",
   BG + box(20, 30, 50, 34, "as-svg__warm", 6) + disc(36, 47, 8, "as-svg__soft") + line(52, 40, 64, 40) + line(52, 50, 64, 50) + text(45, 84, "radio", 15) +
   note(146, 56) + note(170, 46) + text(160, 84, "compositora", 15) +
   box(244, 26, 40, 40, "as-svg__soft", 4) + line(252, 38, 276, 38) + line(252, 48, 276, 48) + line(252, 58, 270, 58) + text(264, 84, "recopiladora", 15) +
   arpillera(46, 104, 64, 46) + text(78, 174, "artista plástica", 15) +
   line(210, 150, 250, 106, 'stroke-width="3"') + '<path d="M250 106 L262 98 L256 112 Z" class="as-svg__fill"/>' + text(232, 174, "poeta", 15)),
 "c3": svg("Un camino por campos y poblaciones cercanas a Santiago, con un cuaderno: recopilar la cultura popular desde cerca de 1953 para enseñarla al mundo",
   BG + A + shape("M0 140 C60 120 100 150 160 132 C220 116 260 140 320 126 L320 200 L0 200 Z", "as-svg__warm") +
   '<path d="M20 180 C80 160 120 176 170 160 C220 146 260 160 300 150" class="as-svg__ink" stroke-dasharray="6 5"/>' +
   box(40, 112, 24, 20, "as-svg__soft", 2) + box(70, 118, 18, 14, "as-svg__soft", 2) + flower(240, 108, 5, "as-svg__fill", 12) + flower(262, 112, 5, "as-svg__fill", 10) +
   box(140, 30, 56, 44, "as-svg__soft", 4) + line(150, 44, 186, 44) + line(150, 54, 186, 54) + line(150, 64, 176, 64) +
   text(168, 96, "recopilar", 16) + text(54, 30, "desde 1953", 15) + text(270, 30, "al mundo", 15) + arrow(L, 206, 50, 248, 40, 2)),
 "c5": svg("Una arpillera bordada, una figura de alambre y una pieza de greda: sus otras artes",
   BG + arpillera(20, 40, 120, 90) + text(80, 156, "arpillera", 16) +
   '<path d="M190 110 L190 70 M190 80 L174 96 M190 80 L206 96 M190 110 L178 136 M190 110 L202 136" class="as-svg__ink" stroke-width="2.5"/>' + '<circle cx="190" cy="60" r="9" class="as-svg__ink" stroke-width="2.5"/>' +
   text(190, 156, "alambre", 16) +
   shape("M250 136 C236 136 232 110 244 96 L240 82 L276 82 L272 96 C284 110 280 136 266 136 Z", "as-svg__fill") + text(258, 156, "greda", 16) +
   text(160, 186, "géneros, lanas e hilos de colores", 15)),
 "c7": svg("Una sala de museo en París, 1964, con arpilleras colgadas junto a obras clásicas: la primera vez de un artista chileno",
   BG + shape("M40 70 L160 30 L280 70 Z", "as-svg__warm") + box(40, 70, 240, 90, "as-svg__soft", 0) +
   arpillera(60, 84, 70, 52) + box(150, 84, 50, 52, "as-svg__warm", 2) + box(220, 84, 44, 52, "as-svg__warm", 2) +
   text(160, 60, "París, 1964", 15) + text(160, 182, "primera vez: un artista chileno", 15)),
 "c8": svg("Una sala con arpilleras colgadas: la Sala Violeta Parra, desde 2008",
   BG + box(20, 40, 280, 110, "as-svg__warm", 6) + arpillera(36, 60, 74, 56) + arpillera(124, 60, 74, 56) + arpillera(212, 60, 74, 56) +
   text(160, 176, "Sala Violeta Parra", 17) + text(160, 196, "desde 2008", 15) + text(160, 30, "Centro Cultural Palacio La Moneda", 15)),
}
LOTE.append(lesson(L, "Arte y cultura", "arte",
  "¿Qué distingue la obra de Violeta Parra?", "Música, poesía, recopilación y arpilleras: una artista de muchas vetas.",
  [card("c1", "portada", titulo="¿Qué distingue la obra de Violeta Parra?", texto="Violeta Parra (1917-1967) es un referente de la música popular chilena para el mundo.", fuentes=["mc-violeta"]),
   card("c2", "idea", titulo="Muchas artes a la vez", texto="Su talento tomó muchas formas: fue artista de radio, compositora, recopiladora folclórica, artista plástica y poeta.", fuentes=["mc-violeta"]),
   card("c3", "idea", titulo="Recopiladora", texto="Desde alrededor de 1953 recorrió poblaciones y campos cercanos a Santiago para recopilar la cultura popular chilena. Su meta era recopilarla y enseñarla al resto del mundo.", fuentes=["mc-viajes"]),
   card("c4", "pregunta", pregunta="En 1958, mientras trabajaba en Concepción, Violeta Parra fundó una institución. ¿Cuál?", correctaId="a", opciones=[
     ("a", "El Museo Nacional del Arte Folclórico Chileno", "¡Exacto! Lo fundó el 22 de enero de 1958, cuando la universidad local la contrató para recopilar canciones y costumbres de la zona."),
     ("b", "La primera radio de Chile", "No: fundó el Museo Nacional del Arte Folclórico Chileno."),
     ("c", "Un conservatorio de música clásica", "No: fundó el Museo Nacional del Arte Folclórico Chileno.")], fuentes=["mc-viajes"]),
   card("c5", "idea", titulo="Arpilleras, greda y alambre", texto="De niña ayudaba a su madre costurera, y los géneros, lanas e hilos de colores le abrieron un mundo. Más tarde creó arpilleras bordadas y figuras de greda y de alambre.", fuentes=["mc-plastica"]),
   card("c6", "pregunta", pregunta="En 1964, Violeta Parra expuso sus arpilleras y esculturas en París. ¿Dónde?", correctaId="c", opciones=[
     ("a", "En una feria callejera junto al río Sena", "No: expuso en el Pabellón Marsan del Museo de Artes Decorativas del Louvre."),
     ("b", "En la Torre Eiffel", "No: expuso en el Pabellón Marsan del Museo de Artes Decorativas del Louvre."),
     ("c", "En el Museo de Artes Decorativas del Louvre", "¡Así es! La muestra estuvo del 18 de abril al 11 de mayo de 1964.")], fuentes=["mc-plastica"]),
   card("c7", "revelar", titulo="Una primera vez", texto="¿Qué tuvo de especial esa exposición en el Louvre?",
        revelado="Fue la primera vez que un artista chileno lo conseguía, y el arte popular latinoamericano ocupó el mismo espacio que las obras clásicas.", fuentes=["mc-plastica"]),
   card("c8", "dato", texto="Desde 2008, el Centro Cultural Palacio La Moneda tiene una Sala Violeta Parra, donde se expone una selección de sus arpilleras.", fuentes=["mc-plastica"])],
  ("Violeta Parra", ["Fue compositora, recopiladora folclórica, poeta, artista de radio y artista plástica.",
                     "Recorrió Chile para recopilar la cultura popular y enseñarla al mundo.",
                     "En 1964 expuso sus arpilleras en el Louvre: la primera vez de un artista chileno."]),
  [src("mc-violeta", "Memoria Chilena, Biblioteca Nacional de Chile", "Violeta Parra (1917-1967): presentación", "https://www.memoriachilena.gob.cl/602/w3-article-7683.html", "Presentación del minisitio",
       ["Violeta Parra (1917-1967) constituye un referente de la música popular chilena para el mundo", "Su veta artística se plasmó en numerosos matices: artista de radio, compositora y recopiladora folclórica, artista plástica, poeta"],
       ["c1", "c2"], HOY),
   src("mc-viajes", "Memoria Chilena, Biblioteca Nacional de Chile", "Viajes (minisitio Violeta Parra)", "https://www.memoriachilena.gob.cl/602/w3-article-98205.html", "Texto completo",
       ["Sus viajes en la edad adulta respondieron a un objetivo claro: recopilar y enseñar la cultura popular chilena al resto del mundo", "Los viajes de recopiladora los inició alrededor de 1953, recorriendo poblaciones y campos aledaños a Santiago", "En 1957 fue contratada por la universidad de Concepción para recopilar canciones y costumbres de la zona", "En ese contexto fundó el Museo Nacional del Arte Folclórico Chileno, el 22 de enero de 1958"],
       ["c3", "c4"], HOY),
   src("mc-plastica", "Memoria Chilena, Biblioteca Nacional de Chile", "Artista plástica (minisitio Violeta Parra)", "https://www.memoriachilena.gob.cl/602/w3-article-98198.html", "Texto completo",
       ["Desarrolló la arpillería y la artesanía en greda y alambre", "Desde niña ayudaba a su madre en sus labores de costurera; el contacto con géneros, lanas e hilos de colores fue una fuente de posibilidades expresivas", "Expuso en París, del 18 de abril al 11 de mayo de 1964, en el Pabellón Marsan del Museo de Artes Decorativas del Louvre, con arpilleras y esculturas en alambre y greda", "Fue la primera vez que un artista chileno obtenía ese merecimiento, y una manifestación artística popular latinoamericana ocupaba el mismo espacio que obras clásicas", "En 2008 se creó en el Centro Cultural Palacio La Moneda la Sala Violeta Parra, donde se expone una selección de sus arpilleras"],
       ["c5", "c6", "c7", "c8"], HOY)]))

# Agrega las ilustraciones a la portada y a las tarjetas idea, revelar y dato.
for L_ in LOTE:
    for c in L_["tarjetas"]:
        if c["tipo"] in ("portada", "idea", "revelar", "dato"):
            c["visual"] = VIS[L_["id"]][c["id"]]

if __name__ == "__main__":
    for L_ in LOTE:
        validate_visuals(L_)
    for lid, rev, sha in write("lote8", LOTE):
        print(f"{lid} r{rev}  {sha[:12]}")
