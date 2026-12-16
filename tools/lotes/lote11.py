# Lote 11 (opción A, 16-12-2026): 7 lecciones nuevas en tarjetas (esquema 2.0), del 23-12 al 29-12-2026.
# Producidas por Claude bajo la delegación de Max del 20-10-2026. Fuentes abiertas y comprobadas el 16-12-2026.
# Cada ilustración muestra solo lo que dice el texto de su tarjeta.
# Salida: borradores/lote11/
import os, sys, math, re
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "visuales"))
from almanaque_lib import card, src, lesson, write, validate_visuals
from svgkit import svg, BG, arrow_def, arrow, text, f

HOY = "2026-12-16"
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
    return f'<path d="M{f(x - s)} {f(y)} L{f(x - s / 3)} {f(y + s * 0.7)} L{f(x + s)} {f(y - s * 0.8)}" class="as-svg__ink" stroke-width="3"/>'

def dot(x, y, r=2, cls="as-svg__fill"):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" class="{cls}"/>'

def wavy(x0, y0, x1, y1, n=5, amp=5, w=2):
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
    pts = []
    for i in range(n * 8 + 1):
        t = i / (n * 8); s = amp * math.sin(t * n * 2 * math.pi)
        pts.append(f"{f(x0 + dx * t + px * s)} {f(y0 + dy * t + py * s)}")
    return f'<path d="M{" L".join(pts)}" class="as-svg__ink" stroke-width="{w}"/>'

def sine(x0, x1, y, amp, periods, inv=False, cls="as-svg__ink", w=2.5):
    pts = []
    n = 60
    for i in range(n + 1):
        t = i / n; s = amp * math.sin(t * periods * 2 * math.pi) * (-1 if inv else 1)
        pts.append(f"{f(x0 + (x1 - x0) * t)} {f(y - s)}")
    return f'<path d="M{" L".join(pts)}" class="{cls}" stroke-width="{w}"/>'

def doc(x, y, w=80, h=100, cls="as-svg__soft", lines=4):
    d = f"M{x} {y} L{x + w - 18} {y} L{x + w} {y + 18} L{x + w} {y + h} L{x} {y + h} Z"
    out = shape(d, cls)
    for i in range(lines):
        out += line(x + 10, y + 30 + i * 14, x + w - 12, y + 30 + i * 14)
    return out

def sea(y, amp=10, step=80, cls="as-svg__cool", x0=0, x1=320, bottom=200):
    d = f"M{x0} {y}"; x = x0
    while x < x1:
        d += f" q{step / 4} {-2 * amp} {step / 2} 0 t{step / 2} 0"; x += step
    return shape(d + f" L{x1} {bottom} L{x0} {bottom} Z", cls)

def star(x, y, r=10, cls="as-svg__sun"):
    pts = [(x + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5)) for i in range(10)]
    return shape("M" + " L".join(f"{f(a)} {f(b)}" for a, b in pts) + " Z", cls)

def q(x, y):
    return text(x, y, "?", 18)

# =================================================================== 23-12 olas-mar (geografía)
L = "olas-mar"; A = arrow_def(L)
def wind(x, y, w=60):
    return arrow(L, x, y, x + w, y, 2.5)
VIS[L] = {
 "c1": svg("Olas que llegan una tras otra a la playa",
   BG + A + sea(110, 12, 80, x1=240) + shape("M200 200 L240 116 L320 96 L320 200 Z", "as-svg__warm") +
   text(120, 50, "una ola tras otra", 17) + arrow(L, 80, 70, 180, 70, 2.5) + text(276, 160, "playa", 16)),
 "c2": svg("El viento roza la superficie del agua y le entrega parte de su energía",
   BG + A + wind(30, 50, 90) + wind(150, 50, 90) + wind(60, 74, 90) + wind(180, 74, 90) + text(160, 34, "viento", 17) +
   sea(124, 8, 80) + text(160, 170, "el agua recibe energía", 16)),
 "c4": svg("Una boya sobre las olas sigue un camino circular: el agua gira y vuelve casi al punto de partida",
   BG + A + sea(120, 10, 80) +
   '<circle cx="90" cy="110" r="44" class="as-svg__ink" stroke-dasharray="5 4"/>' + arrow(L, 88, 66, 96, 66, 2) + arrow(L, 92, 154, 84, 154, 2) +
   shape("M74 108 L106 108 L98 124 L82 124 Z", "as-svg__fill") + shape("M84 108 L90 84 L96 108 Z", "as-svg__warm") +
   text(90, 40, "la boya gira", 16) + text(234, 60, "el agua vuelve", 16) + text(234, 80, "casi al mismo lugar", 16)),
 "c5": svg("Tres cosas que hacen crecer las olas: viento fuerte, mucho tiempo y una larga distancia",
   BG + A + box(12, 30, 92, 110, "as-svg__warm") + box(114, 30, 92, 110, "as-svg__soft") + box(216, 30, 92, 110, "as-svg__warm") +
   wind(30, 62, 50) + wind(30, 82, 50) + wind(30, 102, 50) + disc(160, 82, 26, "as-svg__sun") + line(160, 82, 160, 64) + line(160, 82, 173, 88) +
   line(230, 70, 230, 94) + line(294, 70, 294, 94) + arrow(L, 234, 82, 286, 82, 2) +
   text(58, 162, "fuerte", 16) + text(160, 162, "mucho rato", 16) + text(262, 162, "gran trecho", 16)),
 "c7": svg("El mar de fondo: olas como colinas que ruedan y viajan miles de kilómetros",
   BG + A + sea(120, 9, 160) + text(160, 44, "miles de kilómetros", 17) + arrow(L, 40, 66, 280, 66, 3) + text(160, 172, "como colinas que ruedan", 16)),
 "c8": svg("Un tsunami nace de un movimiento bajo el agua; la marea nace de la atracción de la Luna y el Sol",
   BG + A + line(160, 20, 160, 180) + text(80, 38, "tsunami", 17) + sea(90, 8, 70, x0=10, x1=150, bottom=150) +
   shape("M10 150 L70 150 L80 138 L90 150 L150 150 L150 180 L10 180 Z", "as-svg__warm") + arrow(L, 80, 132, 80, 104, 3) + text(80, 172, "sismo", 15) +
   text(240, 38, "marea", 17) + disc(204, 72, 18, "as-svg__sun") + disc(272, 72, 12, "as-svg__soft") + text(204, 110, "Sol", 15) + text(272, 110, "Luna", 15) +
   sea(144, 5, 70, x0=170, x1=310, bottom=180)),
}
LOTE.append(lesson(L, "Ciencias de la Tierra", "geografia",
  "¿Cómo se forman las olas del mar?", "El viento las empuja y lo que viaja es la energía.",
  [card("c1", "portada", titulo="¿Cómo se forman las olas del mar?", texto="Las olas llegan a la playa una tras otra. ¿Quién las empuja? ¿Y qué es lo que viaja con ellas?", fuentes=["noaa-olas"]),
   card("c2", "idea", titulo="Todo empieza con el viento", texto="Por lo común, las olas nacen del viento. Al soplar, el viento roza la superficie del agua y le entrega parte de su energía.", fuentes=["noaa-olas", "ndbc-olas"]),
   card("c3", "pregunta", pregunta="Cuando una ola cruza el mar, ¿qué es lo que viaja?", correctaId="b", opciones=[
     ("a", "El agua, que se traslada de un lado a otro del océano", "No: las olas transmiten energía, no agua, a través del océano."),
     ("b", "La energía, que pasa a través del agua", "¡Exacto! Las olas transmiten energía, no agua, a través del océano."),
     ("c", "La arena del fondo", "No: lo que viaja con la ola es energía, que pasa a través del agua.")], fuentes=["noaa-olas"]),
   card("c4", "idea", titulo="El agua da vueltas", texto="Cuando pasa una ola, el agua se mueve en círculos y vuelve casi al mismo lugar donde partió. Se nota al mirar una boya: sube y baja siguiendo un camino circular.", fuentes=["whoi-olas", "noaa-olas"]),
   card("c5", "idea", titulo="La receta de una ola grande", texto="Las olas crecen cuando el viento sopla fuerte, durante mucho tiempo y sobre un gran trecho de mar sin cambiar de dirección.", fuentes=["noaa-jetstream"]),
   card("c6", "pregunta", pregunta="¿Por qué revienta una ola al llegar a la orilla?", correctaId="a", opciones=[
     ("a", "Porque el agua roza el fondo, se frena y la de atrás se amontona", "¡Así es! El agua se amontona, la cresta se curva y la ola cae sobre sí misma."),
     ("b", "Porque choca con el aire de la playa", "No: el agua que gira roza el fondo y se frena. La de atrás se amontona y la ola cae sobre sí misma."),
     ("c", "Porque se queda sin sal", "No: revienta porque el agua roza el fondo y se frena, y la de atrás se amontona.")], fuentes=["whoi-olas"]),
   card("c7", "revelar", titulo="Olas viajeras", texto="Hay olas largas y suaves, que parecen colinas que ruedan. ¿Hasta dónde pueden llegar?",
        revelado="Se llaman mar de fondo, o swell en inglés. Pueden viajar miles de kilómetros sin cambiar de altura.", fuentes=["noaa-jetstream", "whoi-olas"]),
   card("c8", "dato", texto="No todas las olas nacen del viento. Un tsunami se forma por movimientos bajo el agua, como un sismo, y las mareas, por la atracción de la Luna y el Sol.", fuentes=["noaa-olas"])],
  ("Las olas del mar", ["Por lo común, las olas nacen cuando el viento roza el agua y le entrega energía.",
                        "La ola transporta energía: el agua gira y vuelve casi al mismo lugar.",
                        "Cerca de la orilla el agua roza el fondo, se frena, se amontona y la ola revienta."]),
  [src("noaa-olas", "NOAA, National Ocean Service", "Why does the ocean have waves?", "https://oceanservice.noaa.gov/facts/wavesinocean.html", "Texto completo",
       ["Las olas se crean por energía que pasa a través del agua y la hace moverse en círculos", "Las olas transmiten energía, no agua, a través del océano", "Las olas de superficie se crean por el roce entre el viento y el agua superficial; son causadas comúnmente por el viento", "Los tsunamis se deben a perturbaciones bajo el agua, como sismos, deslizamientos o erupciones", "La atracción gravitacional del Sol y la Luna causa las mareas"],
       ["c1", "c2", "c3", "c4", "c8"], HOY),
   src("ndbc-olas", "NOAA, National Data Buoy Center", "What causes ocean surface waves?", "https://www.ndbc.noaa.gov/education/pacwave.shtml", "Texto completo",
       ["El viento transfiere parte de su energía al agua, debido al roce entre ambos"],
       ["c2"], HOY),
   src("whoi-olas", "Woods Hole Oceanographic Institution", "What causes ocean waves?", "https://www.whoi.edu/know-your-ocean/did-you-know/what-causes-ocean-waves", "Texto completo",
       ["El agua se mueve en círculos y vuelve a su punto de partida o muy cerca de él; una boya sigue ese camino circular", "Cerca de la costa, el flujo circular roza el fondo y se frena; el agua de atrás se amontona y la cresta se curva y cae sobre sí misma", "El mar de fondo (swell) parece colinas que ruedan"],
       ["c4", "c6", "c7"], HOY),
   src("noaa-jetstream", "NOAA, National Weather Service (JetStream)", "Waves", "https://www.noaa.gov/jetstream/ocean/waves", "Secciones sobre olas de viento y mar de fondo",
       ["El tamaño de las olas depende de la fuerza del viento, de su duración y de la distancia sobre la que sopla sin cambiar mayormente de dirección", "El mar de fondo puede viajar miles de millas sin cambiar de altura ni de período"],
       ["c5", "c7"], HOY)]))

# =================================================================== 24-12 gatos-oscuridad (biología)
L = "gatos-oscuridad"; A = arrow_def(L)
def cat(x, y, s=1.0, pr=9):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += shape("M-50 -20 L-46 -66 L-18 -46 Q0 -50 18 -46 L46 -66 L50 -20 Q54 40 0 48 Q-54 40 -50 -20 Z", "as-svg__warm")
    for e in (-22, 22):
        g += disc(e, -6, 15, "as-svg__sun") + f'<ellipse cx="{e}" cy="-6" rx="{pr * 0.6}" ry="{pr}" class="as-svg__label"/>'
    g += shape("M-6 16 L6 16 L0 23 Z", "as-svg__fill") + line(0, 23, 0, 30) + line(-20, 22, -48, 18) + line(-20, 27, -48, 30) + line(20, 22, 48, 18) + line(20, 27, 48, 30)
    return g + "</g>"
VIS[L] = {
 "c1": svg("Un gato de noche, con los ojos bien abiertos",
   BG + cat(110, 110, 1.15) + shape("M262 40 A26 26 0 1 0 282 82 A22 22 0 0 1 262 40 Z", "as-svg__sun") + star(220, 40, 8) + star(296, 120, 7) +
   text(236, 150, "poca luz", 17) + text(236, 172, "y aun así ve", 16)),
 "c2": svg("La pupila del gato se agranda con poca luz y puede ser hasta un 50 % más grande que la humana",
   BG + disc(90, 88, 46, "as-svg__soft") + '<circle cx="90" cy="88" r="20" class="as-svg__label"/>' + disc(230, 88, 46, "as-svg__sun") + '<circle cx="230" cy="88" r="30" class="as-svg__label"/>' +
   text(90, 158, "persona", 16) + text(230, 158, "gato", 16) + text(160, 184, "con poca luz: hasta 50 % más grande", 16)),
 "c3": svg("Los bastones, células que captan la luz débil: el gato tiene más que una persona",
   BG + box(20, 40, 126, 100, "as-svg__soft") + box(174, 40, 126, 100, "as-svg__soft") +
   "".join(box(40 + i * 25, 62, 9, 56, "as-svg__warm", 4) for i in range(4)) +
   "".join(box(184 + i * 14, 62, 9, 56, "as-svg__fill", 4) for i in range(8)) +
   text(83, 162, "persona", 16) + text(237, 162, "gato", 16) + text(160, 28, "bastones", 17)),
 "c5": svg("La luz que no fue captada rebota en la capa espejo y vuelve a pasar por la retina",
   BG + A + box(168, 40, 26, 120, "as-svg__fill", 4) + box(212, 40, 14, 120, "as-svg__sun", 4) +
   arrow(L, 30, 76, 204, 76, 3) + arrow(L, 208, 122, 60, 122, 3) +
   text(86, 62, "luz", 16) + text(98, 146, "segunda vez", 16) + text(176, 30, "retina", 16) + text(268, 96, "capa", 16) + text(268, 116, "espejo", 16)),
 "c7": svg("La luz de una lámpara llega al ojo del gato, rebota en la capa espejo y sale: por eso los ojos brillan",
   BG + A + cat(226, 110, 1.0, 11) + box(20, 92, 44, 24, "as-svg__soft") + shape("M64 88 L78 80 L78 128 L64 120 Z", "as-svg__warm") +
   arrow(L, 88, 92, 160, 92, 2.5) + arrow(L, 160, 118, 92, 118, 2.5) + text(112, 78, "entra", 16) + text(112, 144, "rebota", 16) + text(160, 186, "por eso brillan", 16)),
 "c8": svg("Para ver algo con la misma nitidez que una persona con buena luz, el gato debe estar siete veces más cerca",
   BG + A + disc(280, 70, 12, "as-svg__sun") + disc(280, 140, 12, "as-svg__sun") + disc(40, 56, 11, "as-svg__soft") + shape("M24 92 Q24 70 40 70 Q56 70 56 92 Z", "as-svg__soft") +
   arrow(L, 66, 74, 260, 74, 2) + text(160, 62, "persona", 16) + cat(218, 144, 0.42) + arrow(L, 242, 144, 264, 144, 2) + text(108, 142, "gato: 7 veces", 16) + text(108, 162, "más cerca", 16)),
}
LOTE.append(lesson(L, "Biología", "biologia",
  "¿Por qué los gatos ven en la oscuridad?", "Sus ojos aprovechan la luz dos veces.",
  [card("c1", "portada", titulo="¿Por qué los gatos ven en la oscuridad?", texto="Un gato puede ver con mucha menos luz que una persona. ¿Qué tienen de especial sus ojos?", fuentes=["utk-gatos"]),
   card("c2", "idea", titulo="Una entrada más grande", texto="La pupila es la abertura por donde entra la luz al ojo, y se agranda cuando hay poca. Con luz débil, la del gato puede llegar a ser hasta un 50 % más grande que la nuestra.", fuentes=["utk-gatos"]),
   card("c3", "idea", titulo="Más captadores de luz", texto="En el fondo del ojo hay unas células llamadas bastones, que captan la luz débil. Los gatos tienen más bastones que nosotros.", fuentes=["utk-gatos"]),
   card("c4", "pregunta", pregunta="Detrás de la retina, el gato tiene una capa que las personas no tenemos. ¿Como qué funciona?", correctaId="c", opciones=[
     ("a", "Como una linterna que fabrica luz", "No: esa capa no es una fuente de luz. Refleja, como un espejo, la que ya entró al ojo."),
     ("b", "Como una cortina que tapa la luz", "Al revés: funciona como un espejo que devuelve la luz hacia la retina."),
     ("c", "Como un espejo que refleja la luz", "¡Correcto! Se llama tapetum lucidum y devuelve la luz hacia la retina.")], fuentes=["utk-gatos", "npr-ojos"]),
   card("c5", "idea", titulo="Una segunda oportunidad", texto="Parte de la luz atraviesa la retina sin ser captada. La capa espejo la hace rebotar y le da a la retina una segunda oportunidad de aprovecharla.", fuentes=["npr-ojos", "csu-ojos"]),
   card("c6", "pregunta", pregunta="Comparado con una persona, ¿con cuánta luz puede ver un gato doméstico?", correctaId="b", opciones=[
     ("a", "Con la misma luz", "No: le basta cerca de la sexta parte de la luz que necesita una persona."),
     ("b", "Con cerca de la sexta parte", "¡Así es! Puede ver con apenas el 16 % de la luz que necesita una persona."),
     ("c", "Con el doble de luz", "Al revés: necesita mucha menos, cerca de la sexta parte.")], fuentes=["utk-gatos"]),
   card("c7", "revelar", titulo="Ojos que brillan", texto="En las fotos tomadas con poca luz, los ojos del gato suelen verse brillantes. ¿Por qué?",
        revelado="Porque la capa espejo refleja la luz que entra al ojo. Su color suele ser verde amarillento o anaranjado.", fuentes=["utk-gatos", "npr-ojos"]),
   card("c8", "dato", texto="Ver bien con poca luz tiene un costo: se pierde algo de nitidez. Un gato debe estar siete veces más cerca de un objeto para verlo tan nítido como una persona con buena luz.", fuentes=["utk-gatos"])],
  ("Los ojos del gato", ["Con poca luz, sus pupilas se agrandan mucho, y tienen más células que captan la luz débil.",
                         "Detrás de la retina, una capa espejo les permite aprovechar la luz dos veces.",
                         "Pueden ver con cerca de la sexta parte de la luz que necesita una persona, pero con menos nitidez."]),
  [src("utk-gatos", "Braidee Foote, oftalmología veterinaria, University of Tennessee (The Conversation, en SciTechDaily)", "Why Cats' Eyes Glow in the Dark", "https://scitechdaily.com/why-cats-eyes-glow-in-the-dark/", "Texto completo",
       ["Los gatos domésticos pueden ver en condiciones con solo un 16 % del brillo que requieren los humanos (cálculo propio: 16 % es cerca de 1/6, que equivale a 16,7 %)", "Con luz tenue, las pupilas del gato pueden ser hasta un 50 % más grandes que las humanas", "Tienen mayor número de bastones, células que captan la luz débil", "El tapetum lucidum refleja la luz de vuelta a la retina, como un espejo; los humanos no lo tienen", "Los ojos de los gatos suelen brillar en fotos con poca luz; el color más frecuente es verde amarillento o amarillo anaranjado", "Se sacrifica algo de agudeza visual: un gato debe estar siete veces más cerca para ver un objeto tan nítido como una persona en un lugar bien iluminado"],
       ["c1", "c2", "c3", "c4", "c6", "c7", "c8"], HOY),
   src("npr-ojos", "NPR, con la Dra. Cynthia Powell, oftalmóloga veterinaria de Colorado State University", "Why Do Animals' Eyes Glow In The Dark?", "https://www.npr.org/2008/10/31/96414364/why-do-animals-eyes-glow-in-the-dark", "Texto completo",
       ["El tapetum lucidum es una superficie reflectante ubicada justo detrás de la retina", "Cuando la luz no toca un fotorreceptor, el tapetum la hace rebotar y le da una segunda oportunidad", "Los humanos no tienen esa capa"],
       ["c4", "c5", "c7"], HOY),
   src("csu-ojos", "Colorado State University", "Night vision specialists: cats, bats, and owls", "https://newsmediarelations.colostate.edu/inthenews/night-vision-specialists-cats-bats-and-owls/", "Texto completo",
       ["El tapetum lucidum actúa como un espejo que devuelve la luz no captada para una segunda oportunidad"],
       ["c5"], HOY)]))

# =================================================================== 25-12 vidrio-fabrica (química)
L = "vidrio-fabrica"; A = arrow_def(L)
def pile(x, y, w, h, cls):
    return shape(f"M{x - w / 2} {y} Q{x - w / 6} {y - h * 1.1} {x} {y - h} Q{x + w / 6} {y - h * 1.1} {x + w / 2} {y} Z", cls)
def bottle(x, y, cls="as-svg__cool"):
    return shape(f"M{x - 7} {y} L{x + 7} {y} L{x + 7} {y + 24} Q{x + 20} {y + 34} {x + 20} {y + 50} L{x + 20} {y + 96} L{x - 20} {y + 96} L{x - 20} {y + 50} Q{x - 20} {y + 34} {x - 7} {y + 24} Z", cls)
def flame(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">' + shape("M0 0 C-16 -6 -12 -22 -2 -34 C0 -24 14 -18 10 -6 Q7 0 0 0 Z", "as-svg__sun") + "</g>"
VIS[L] = {
 "c1": svg("Un montón de arena y una botella de vidrio",
   BG + A + pile(84, 150, 120, 70, "as-svg__warm") + "".join(dot(60 + i * 11, 138 - (i % 3) * 9, 2, "as-svg__label") for i in range(5)) +
   arrow(L, 154, 110, 200, 110, 3) + bottle(250, 54) + text(84, 176, "arena", 17) + text(250, 176, "vidrio", 17)),
 "c2": svg("Arena calentada hasta unos 1.700 grados se derrite",
   BG + box(90, 60, 140, 70, "as-svg__soft", 10) + shape("M96 90 Q130 82 160 90 T224 90 L224 124 L96 124 Z", "as-svg__warm") +
   flame(120, 172) + flame(160, 172) + flame(200, 172) + text(160, 40, "unos 1.700 °C", 18) + text(160, 114, "arena derretida", 16)),
 "c3": svg("Los tres ingredientes: arena, ceniza de soda y caliza",
   BG + pile(62, 120, 84, 54, "as-svg__warm") + pile(160, 120, 84, 54, "as-svg__soft") + pile(258, 120, 84, 54, "as-svg__fill") +
   text(62, 144, "arena", 16) + text(160, 144, "soda", 16) + text(258, 144, "caliza", 16) +
   text(160, 170, "se derrite con", 15) + text(160, 188, "menos calor", 15) + text(258, 170, "más", 15) + text(258, 188, "resistente", 15) + text(160, 40, "la mezcla", 17)),
 "c5": svg("El vidrio derretido flota sobre estaño derretido y se extiende en una lámina plana",
   BG + A + box(30, 110, 260, 50, "as-svg__cool", 4) + box(44, 96, 232, 14, "as-svg__sun", 3) +
   shape("M26 40 L70 40 L64 70 L60 94 L50 94 L46 70 Z", "as-svg__sun") + arrow(L, 190, 84, 266, 84, 2.5) +
   text(160, 64, "vidrio: lámina plana", 16) + text(160, 141, "estaño derretido", 16)),
 "c7": svg("Enfriado de golpe el vidrio se puede romper; enfriado lentamente queda entero",
   BG + box(34, 44, 100, 90, "as-svg__cool", 4) + '<path d="M84 44 L76 70 L92 84 L80 108 L88 134 M76 70 L44 84 M92 84 L130 70" class="as-svg__ink" stroke-width="2.5"/>' +
   box(186, 44, 100, 90, "as-svg__cool", 4) + check(236, 90, 18) + text(84, 160, "muy rápido", 16) + text(236, 160, "lento, con control", 16)),
 "c8": svg("Vidrio roto que vuelve al horno para hacer vidrio nuevo",
   BG + A + shape("M30 120 L50 84 L62 120 Z", "as-svg__cool") + shape("M58 124 L80 78 L96 124 Z", "as-svg__cool") + shape("M40 136 L72 128 L92 140 Z", "as-svg__cool") +
   arrow(L, 108, 106, 136, 106, 3) + box(146, 70, 62, 70, "as-svg__warm") + flame(177, 130, 1.1) + arrow(L, 216, 106, 240, 106, 3) + bottle(272, 48) +
   text(64, 166, "vidrio roto", 16) + text(177, 166, "horno", 16) + text(272, 166, "nuevo", 16)),
}
LOTE.append(lesson(L, "Química cotidiana", "quimica",
  "¿Cómo se fabrica el vidrio?", "Arena, mucho calor y un enfriamiento lento.",
  [card("c1", "portada", titulo="¿Cómo se fabrica el vidrio?", texto="Cuesta creerlo, pero la ventana de tu casa comenzó siendo arena. ¿Cómo se vuelve vidrio?", fuentes=["corning-vidrio", "ets-vidrio"]),
   card("c2", "idea", titulo="Arena derretida", texto="Los granos de arena están hechos de sílice. Para derretirlos hay que calentarlos a unos 1.700 °C. Al enfriarse, la sílice derretida se vuelve vidrio.", fuentes=["corning-vidrio", "pilk-vidrio"]),
   card("c3", "idea", titulo="Dos ayudantes", texto="A la arena se le agrega ceniza de soda, que permite derretirla con menos calor. Pero así el vidrio se disolvería en agua, y por eso se suma caliza, que lo hace resistente.", fuentes=["corning-vidrio", "ets-vidrio"]),
   card("c4", "pregunta", pregunta="Para hacer ventanas, el vidrio derretido debe quedar muy plano. ¿Sobre qué se vierte?", correctaId="a", opciones=[
     ("a", "Sobre un baño de estaño derretido", "¡Exacto! El vidrio flota sobre el metal líquido y forma una lámina."),
     ("b", "Sobre una mesa de madera", "No: está a unos 1.000 °C. Se vierte sobre un baño de estaño derretido."),
     ("c", "Sobre una piscina de agua fría", "No: se vierte sobre un baño de estaño derretido, donde flota y forma una lámina.")], fuentes=["pilk-vidrio", "ieee-vidrio"]),
   card("c5", "idea", titulo="Vidrio que flota", texto="El vidrio derretido flota sobre el estaño y avanza como una cinta plana. Según la velocidad con que se tira de ella, queda más gruesa o más delgada.", fuentes=["pilk-vidrio"]),
   card("c6", "pregunta", pregunta="Después de darle forma, ¿cómo conviene enfriar el vidrio para que no se quiebre?", correctaId="c", opciones=[
     ("a", "De golpe, con agua helada", "No: se enfría de a poco y con control, para que las tensiones no lo rompan."),
     ("b", "Da lo mismo cómo se enfríe", "No da lo mismo: si no se controla el enfriamiento, el vidrio se puede romper."),
     ("c", "De a poco y con control", "¡Correcto! Ese enfriamiento controlado se llama recocido.")], fuentes=["pilk-vidrio", "ieee-vidrio", "cmog-vidrio"]),
   card("c7", "revelar", titulo="La paciencia del vidrio", texto="¿Por qué hay que enfriarlo lentamente?",
        revelado="Porque al enfriarse se forman tensiones dentro del vidrio, que podrían romperlo. Por eso la lámina recorre un horno largo donde su temperatura baja de a poco.", fuentes=["pilk-vidrio", "ieee-vidrio"]),
   card("c8", "dato", texto="El vidrio roto también es un ingrediente: se vuelve a derretir junto con la arena. El vidrio se puede reciclar una y otra vez.", fuentes=["ets-vidrio", "pilk-vidrio"])],
  ("Cómo se hace el vidrio", ["El vidrio más común se hace derritiendo arena con ceniza de soda y caliza.",
                              "Las láminas para ventanas se forman haciendo flotar el vidrio sobre estaño derretido.",
                              "Se enfría de a poco para que las tensiones no lo rompan."]),
  [src("corning-vidrio", "Corning", "How Glass is Made", "https://www.corning.com/worldwide/en/innovation/materials-science/glass/how-glass-made.html", "Texto principal",
       ["La arena debe calentarse a unos 1.700 °C para derretirse; sus granos son de dióxido de silicio, o sílice", "La sílice derretida, al enfriarse, se vuelve un sólido amorfo", "La soda baja el punto de fusión, pero deja el vidrio propenso a disolverse en líquidos", "La caliza se agrega como estabilizador para corregirlo"],
       ["c1", "c2", "c3"], HOY),
   src("pilk-vidrio", "Pilkington", "How we make glass", "https://www.pilkington.com/en-gb/united-kingdom/knowledge-hub-selection/architectural-and-technical-glass-knowledge-hub/learn-about-glass-technology/chemistry-of-glass", "Secciones sobre materias primas y proceso de flotado",
       ["La sílice se funde en torno a los 1.700 °C", "Entre las materias primas hay vidrio roto (cullet)", "El vidrio derretido, a unos 1.000 °C, se vierte sobre un baño poco profundo de estaño derretido; el grosor depende de la velocidad con que se retira la cinta", "El recocido es un enfriamiento controlado: las tensiones del enfriamiento romperían el vidrio; la cinta pasa por un horno largo"],
       ["c2", "c4", "c5", "c6", "c7", "c8"], HOY),
   src("ieee-vidrio", "IEEE Spectrum (Vaclav Smil)", "How Plate Glass Is Made", "https://spectrum.ieee.org/float-glass/how-plate-glass-is-made", "Descripción del proceso",
       ["El vidrio derretido se vierte sobre estaño derretido", "Luego se enfría gradualmente en un largo contenedor, un recocido que evita que se agriete"],
       ["c4", "c6", "c7"], HOY),
   src("cmog-vidrio", "Corning Museum of Glass", "What is glass?", "https://libanswers.cmog.org/faq/143719", "Respuesta completa",
       ["El vidrio debe enfriarse a la velocidad adecuada para que no se quiebre"],
       ["c6"], HOY),
   src("ets-vidrio", "Explain that Stuff (Chris Woodford)", "What is glass? How is glass made?", "https://www.explainthatstuff.com/glass.html", "Secciones sobre fabricación y reciclaje",
       ["El vidrio se hace de arena; en la industria se mezcla con vidrio de desecho, ceniza de soda y caliza, y se calienta en un horno", "La soda baja el punto de fusión; sin caliza, el vidrio se disolvería en agua", "El vidrio se puede reciclar cualquier número de veces"],
       ["c1", "c3", "c8"], HOY)]))

# =================================================================== 26-12 expedicion-libertadora (historia)
L = "expedicion-libertadora"; A = arrow_def(L)
def ship(x, y, s=1.0, cls="as-svg__warm"):
    return (f'<g transform="translate({x},{y}) scale({s})">' + line(-18, 0, -18, -58) + line(16, 0, 16, -50) +
            shape("M-36 -52 Q-18 -44 0 -52 L0 -14 Q-18 -8 -36 -14 Z", "as-svg__soft") + shape("M4 -44 Q16 -38 30 -44 L30 -14 Q16 -8 4 -14 Z", "as-svg__soft") +
            shape("M-46 0 L46 0 L34 20 L-34 20 Z", cls) + "</g>")
coast = shape("M190 0 L320 0 L320 200 L250 200 L246 150 L236 110 L214 70 L196 36 Z", "as-svg__warm")
VIS[L] = {
 "c1": svg("Barcos que parten desde Valparaíso rumbo al Perú el 20 de agosto de 1820",
   BG + A + ship(80, 110, 0.9) + ship(190, 100, 0.65, "as-svg__fill") + sea(128, 6, 80) + arrow(L, 244, 90, 294, 90, 3) +
   text(160, 32, "20 de agosto de 1820", 17) + text(160, 174, "de Valparaíso al Perú", 17)),
 "c2": svg("Desde el Perú, el virrey enviaba refuerzos a Chile",
   BG + A + box(96, 26, 128, 46, "as-svg__soft") + text(160, 55, "virrey, Perú", 16) + arrow(L, 160, 78, 160, 124, 3) + text(216, 106, "refuerzos", 16) +
   box(96, 132, 128, 42, "as-svg__warm") + text(160, 159, "Chile", 17)),
 "c3": svg("Cochrane a cargo de la escuadra y San Martín a cargo del ejército, con más de 4.000 hombres",
   BG + line(160, 20, 160, 136) + ship(80, 92, 0.9) + sea(112, 4, 70, x0=10, x1=150, bottom=128) +
   "".join(line(190 + i * 24, 112, 190 + i * 24, 80, 'stroke-width="3"') + disc(190 + i * 24, 70, 8, "as-svg__soft") for i in range(5)) +
   text(80, 34, "Cochrane", 16) + text(240, 34, "San Martín", 16) + text(240, 130, "ejército", 16) + text(80, 148, "escuadra", 16) + text(160, 180, "más de 4.000 hombres", 17)),
 "c5": svg("Ruta por mar desde Valparaíso hasta la bahía de Paracas, donde el desembarco empezó el 8 de septiembre",
   BG + A + coast + disc(252, 176, 5, "as-svg__fill") + disc(214, 66, 5, "as-svg__fill") +
   '<path d="M240 174 C170 160 160 100 200 70" class="as-svg__ink as-svg__accent" stroke-width="3" stroke-dasharray="6 5" marker-end="url(#expedicion-libertadora-ah)"/>' +
   text(90, 60, "Paracas", 17) + text(90, 82, "8 de septiembre", 16) + text(90, 178, "Valparaíso", 17)),
 "c7": svg("De noche, en El Callao, Cochrane capturó la fragata Esmeralda",
   BG + ship(160, 112, 1.1, "as-svg__fill") + sea(136, 5, 80) + shape("M276 26 A20 20 0 1 0 292 58 A17 17 0 0 1 276 26 Z", "as-svg__sun") + star(40, 40, 7) + star(84, 28, 6) +
   text(160, 168, "fragata Esmeralda", 17) + text(160, 189, "El Callao", 16)),
 "c8": svg("La Escuadra Libertadora zarpó con bandera chilena",
   BG + line(90, 30, 90, 170, 'stroke-width="3"') + shape("M90 34 L230 34 L230 118 L90 118 Z", "as-svg__soft") + shape("M90 76 L230 76 L230 118 L90 118 Z", "as-svg__fill") +
   shape("M90 34 L136 34 L136 76 L90 76 Z", "as-svg__cool") + star(113, 56, 13, "as-svg__soft") + text(206, 160, "bandera chilena", 17)),
}
LOTE.append(lesson(L, "Historia", "historia",
  "¿Qué fue la Expedición Libertadora del Perú?", "Una escuadra y un ejército que zarparon desde Valparaíso.",
  [card("c1", "portada", titulo="¿Qué fue la Expedición Libertadora del Perú?", texto="El 20 de agosto de 1820, una escuadra con miles de hombres zarpó desde Valparaíso hacia el Perú. ¿A qué iba?", fuentes=["mc-escuadra"]),
   card("c2", "idea", titulo="El peligro venía del norte", texto="El Perú era el centro más importante de las fuerzas leales al rey de España. Desde allá, el virrey enviaba refuerzos a Chile.", fuentes=["mc-escuadra"]),
   card("c3", "idea", titulo="Barcos y soldados", texto="Bernardo O'Higgins y José de San Martín organizaron la escuadra y el ejército. Al mando de los barcos iba Lord Cochrane y, al mando del ejército, San Martín. Se embarcaron más de 4.000 hombres.", fuentes=["mc-escuadra", "mc-ejercito"]),
   card("c4", "pregunta", pregunta="¿Para qué se organizó la expedición?", correctaId="b", opciones=[
     ("a", "Para buscar oro en la selva", "No: se buscaba dominar el mar y derrotar a las fuerzas del rey en el Perú."),
     ("b", "Para dominar el mar y derrotar a las fuerzas del rey en el Perú", "¡Exacto! Así el virrey ya no podría enviar refuerzos a Chile."),
     ("c", "Para abrir una nueva ruta de comercio con Europa", "No: se buscaba dominar el mar y derrotar a las fuerzas del rey en el Perú.")], fuentes=["mc-escuadra"]),
   card("c5", "idea", titulo="El desembarco", texto="El 8 de septiembre de 1820 comenzó el desembarco en la bahía de Paracas. Después, las fuerzas libertadoras ocuparon Pisco y Chincha.", fuentes=["mc-escuadra"]),
   card("c6", "pregunta", pregunta="Tras entrar a Lima, San Martín reunió un cabildo. ¿Qué se proclamó allí?", correctaId="a", opciones=[
     ("a", "El Acta de la Independencia", "¡Así es! La firmaron hombres notables de la ciudad."),
     ("b", "La unión del Perú con Chile", "No: se proclamó el Acta de la Independencia."),
     ("c", "Un tratado de paz con el virrey", "No: se proclamó el Acta de la Independencia.")], fuentes=["mc-escuadra"]),
   card("c7", "revelar", titulo="Un golpe nocturno", texto="En noviembre de 1820, Cochrane dio un golpe decisivo en el puerto de El Callao. ¿Cuál fue?",
        revelado="En la noche del 5 al 6 de noviembre capturó la fragata española Esmeralda. Con eso quedó neutralizado el poder naval español.", fuentes=["mc-campana", "mc-cochrane"]),
   card("c8", "dato", texto="La Escuadra Libertadora zarpó hacia el Perú con bandera chilena. Tras la proclamación en Lima, San Martín recibió el título de Protector del Perú.", fuentes=["mc-ejercito", "mc-escuadra"])],
  ("La Expedición Libertadora", ["Zarpó de Valparaíso el 20 de agosto de 1820, con más de 4.000 hombres.",
                                 "San Martín mandaba el ejército y Lord Cochrane, la escuadra.",
                                 "Buscaba derrotar a las fuerzas del rey en el Perú; en Lima se proclamó el Acta de la Independencia."]),
  [src("mc-escuadra", "Memoria Chilena, Biblioteca Nacional de Chile", "Escuadra Libertadora", "https://www.memoriachilena.gob.cl/602/w3-article-93423.html", "Texto completo",
       ["El Perú era el centro más importante de la reacción realista", "O'Higgins y San Martín organizaron una escuadra capaz de alcanzar el predominio marítimo, evitando que el virrey del Perú siguiese enviando refuerzos a Chile, y un ejército capaz de derrotar a las fuerzas realistas en el Perú", "El 20 de agosto de 1820 se embarcaron en Valparaíso rumbo al Perú más de 4.000 hombres", "A cargo de la escuadra iba Lord Thomas Cochrane y, a cargo del ejército, José de San Martín", "El 8 de septiembre se inició el desembarco en la Bahía de Paracas; luego ocuparon Pisco y Chincha", "San Martín ingresó a Lima y reunió un cabildo donde se proclamó el Acta de la Independencia, suscrita por los hombres notables de la ciudad, y se lo erigió Protector Supremo del Perú"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c8"], HOY),
   src("mc-ejercito", "Memoria Chilena, Biblioteca Nacional de Chile", "El Ejército Libertador", "https://www.memoriachilena.gob.cl/602/w3-article-3383.html", "Presentación y cronología",
       ["El gobierno de O'Higgins junto a San Martín organizaron la Escuadra Libertadora, que zarpó hacia el Perú desde Valparaíso con bandera chilena", "1821: San Martín es nombrado protector del Perú"],
       ["c3", "c8"], HOY),
   src("mc-campana", "Memoria Chilena, Biblioteca Nacional de Chile", "Campaña contra las fuerzas españolas", "https://www.memoriachilena.gob.cl/602/w3-article-92887.html", "Texto completo",
       ["La noche del 5 al 6 de noviembre de 1820 Cochrane capturó la fragata Esmeralda, hecho que significó la neutralización del poder naval español"],
       ["c7"], HOY),
   src("mc-cochrane", "Memoria Chilena, Biblioteca Nacional de Chile", "Lord Thomas Alexander Cochrane (1775-1860)", "https://www.memoriachilena.gob.cl/602/w3-article-726.html", "Presentación y cronología",
       ["5 de noviembre de 1820: Cochrane captura la fragata Esmeralda anclada en El Callao"],
       ["c7"], HOY)]))

# =================================================================== 27-12 leche-rebalsa (cocina)
L = "leche-rebalsa"; A = arrow_def(L)
def pot(x, y, w, h, cls="as-svg__soft", level=0.35):
    return (shape(f"M{x} {y} L{x + w} {y} L{x + w} {y + h - 8} Q{x + w} {y + h} {x + w - 8} {y + h} L{x + 8} {y + h} Q{x} {y + h} {x} {y + h - 8} Z", "as-svg__soft") +
            shape(f"M{x} {y + h * level} L{x + w} {y + h * level} L{x + w} {y + h - 8} Q{x + w} {y + h} {x + w - 8} {y + h} L{x + 8} {y + h} Q{x} {y + h} {x} {y + h - 8} Z", cls) +
            line(x - 16, y + 14, x, y + 14, 'stroke-width="5"') + line(x + w, y + 14, x + w + 16, y + 14, 'stroke-width="5"'))
def bubs(pts, r=6, cls="as-svg__soft"):
    return "".join(disc(a, b, r, cls) for a, b in pts)
VIS[L] = {
 "c1": svg("Una olla de leche que se rebalsa y una olla de agua que hierve sin rebalsarse",
   BG + pot(36, 76, 92, 74, "as-svg__warm", 0.0) + bubs([(40, 72), (56, 64), (74, 60), (92, 62), (110, 66), (126, 74), (134, 90), (30, 90), (136, 108)], 10, "as-svg__warm") +
   pot(194, 76, 92, 74, "as-svg__cool") + bubs([(216, 130), (238, 118), (262, 132), (250, 138)], 5) + text(82, 178, "leche", 17) + text(240, 178, "agua", 17)),
 "c2": svg("La leche es más de 90 % agua; el resto son otras sustancias, como proteínas y grasa",
   BG + shape("M70 36 L150 36 L142 168 L78 168 Z", "as-svg__cool") + shape("M70 36 L150 36 L149 50 L71 50 Z", "as-svg__sun") +
   text(110, 108, "agua", 17) + text(236, 108, "más de 90 %", 17) + text(232, 40, "proteínas, grasa", 16) + text(232, 60, "y otras", 16) + dash(152, 43, 168, 43)),
 "c3": svg("Las proteínas rodean la burbuja de vapor y la mantienen estable",
   BG + A + disc(110, 100, 46, "as-svg__soft") + text(110, 106, "vapor", 17) +
   "".join(disc(110 + 54 * math.cos(i * math.pi / 6), 100 + 54 * math.sin(i * math.pi / 6), 7, "as-svg__fill") for i in range(12)) +
   text(244, 74, "proteínas", 17) + arrow(L, 206, 80, 176, 90, 2) + text(244, 130, "burbuja", 16) + text(244, 150, "que dura", 16)),
 "c5": svg("En la superficie de la leche se forma una nata que atrapa las burbujas debajo",
   BG + A + pot(50, 44, 150, 116, "as-svg__warm", 0.3) + box(50, 70, 150, 12, "as-svg__sun", 3) +
   bubs([(72, 94), (90, 92), (108, 95), (126, 92), (144, 95), (162, 92), (180, 94)], 7) + bubs([(96, 130), (130, 124), (160, 134)], 5) +
   arrow(L, 112, 150, 112, 112, 2) + text(266, 80, "nata", 17) + arrow(L, 244, 76, 208, 76, 2) + text(266, 124, "burbujas", 16) + text(266, 142, "atrapadas", 16)),
 "c7": svg("En una olla angosta las burbujas quedan apretadas; en una olla ancha tienen espacio",
   BG + pot(40, 50, 62, 94, "as-svg__warm", 0.3) + bubs([(48, 74), (62, 72), (76, 74), (92, 73), (54, 62), (70, 60), (86, 61)], 7) +
   pot(152, 76, 142, 68, "as-svg__warm", 0.4) + bubs([(172, 100), (204, 101), (238, 100), (272, 101)], 7) +
   text(71, 170, "angosta", 16) + text(223, 170, "ancha: hay espacio", 16)),
 "c8": svg("Los fideos sueltan almidón en el agua, que forma una capa, y entonces también se rebalsa",
   BG + pot(54, 70, 120, 84, "as-svg__cool", 0.0) + box(54, 64, 120, 10, "as-svg__sun", 3) + bubs([(60, 58), (80, 52), (102, 50), (124, 51), (146, 54), (168, 58)], 10) +
   "".join(f'<path d="M{70 + i * 24} 92 q10 12 0 24 t0 24" class="as-svg__warmline"/>' for i in range(4)) +
   text(250, 72, "capa de", 16) + text(250, 92, "almidón", 16) + text(114, 180, "fideos", 17)),
}
LOTE.append(lesson(L, "Ciencia de la cocina", "cocina",
  "¿Por qué la leche se rebalsa al hervir y el agua no?", "Burbujas que no se revientan a tiempo.",
  [card("c1", "portada", titulo="¿Por qué la leche se rebalsa al hervir y el agua no?", texto="Dejas la leche al fuego, te das vuelta un segundo y ya está en la cocina. Con el agua sola no suele pasar. ¿Qué tiene la leche?", fuentes=["uiuc-leche", "conv-leche"]),
   card("c2", "idea", titulo="Casi todo es agua", texto="Más del 90 % de la leche es agua. La diferencia está en lo demás: entre otras cosas, proteínas y grasa.", fuentes=["conv-leche", "uiuc-leche"]),
   card("c3", "idea", titulo="Burbujas con abrigo", texto="Al hervir se forman burbujas de vapor. En la leche, las proteínas las rodean y las vuelven estables. Muchas burbujas estables juntas forman espuma.", fuentes=["conv-leche", "atk-leche"]),
   card("c4", "pregunta", pregunta="El agua sola también hace burbujas al hervir. ¿Por qué no se llena de espuma?", correctaId="c", opciones=[
     ("a", "Porque sus burbujas son frías", "No: son burbujas de vapor. Lo que pasa es que no son estables y por eso no forman espuma."),
     ("b", "Porque el agua hierve sin hacer ruido", "No es el ruido: sus burbujas no son estables, así que no forman espuma."),
     ("c", "Porque sus burbujas no son estables", "¡Exacto! Para que haya espuma, las burbujas tienen que durar.")], fuentes=["conv-leche"]),
   card("c5", "idea", titulo="Una tapa pegajosa", texto="Con el calor, las proteínas también forman una nata en la superficie, que la grasa hace más gruesa. Esa nata impide que las burbujas revienten y suelten su vapor.", fuentes=["conv-leche", "uiuc-leche"]),
   card("c6", "pregunta", pregunta="Según pruebas de cocina, ¿qué es lo más seguro para que la leche no se rebalse?", correctaId="a", opciones=[
     ("a", "Usar una olla grande y ancha", "¡Así es! En esas pruebas fue la única solución segura."),
     ("b", "Untar el borde con mantequilla", "Eso solo retrasó el rebalse. Lo seguro fue usar una olla grande y ancha."),
     ("c", "Dejar una cuchara dentro de la olla", "Eso solo retrasó el rebalse. Lo seguro fue usar una olla grande y ancha.")], fuentes=["atk-leche"]),
   card("c7", "revelar", titulo="El secreto de la olla ancha", texto="¿Por qué ayuda que la olla sea ancha?",
        revelado="Porque en una olla angosta las burbujas quedan apretadas y casi no tienen espacio para expandirse. También ayuda calentar a fuego moderado.", fuentes=["atk-leche", "conv-leche"]),
   card("c8", "dato", texto="El agua de los fideos también se rebalsa. El culpable es el almidón que sueltan, que forma una capa delgada sobre el agua.", fuentes=["conv-leche"])],
  ("La leche que se rebalsa", ["En la leche, las proteínas hacen que las burbujas de vapor duren y formen espuma.",
                               "Además se forma una nata que no deja escapar el vapor, y la espuma sube.",
                               "Lo más seguro para evitarlo es usar una olla grande y ancha."]),
  [src("conv-leche", "The Conversation, en Techno-Science", "Why does milk always boil over but water never does?", "https://www.techno-science.net/en/news/why-does-milk-always-boil-over-but-water-never-does-N25631.html", "Texto completo",
       ["Más del 90 % de la leche es agua; el resto son diversas sustancias, algunas de las cuales le dan capacidad de formar espuma", "El agua sola también hace burbujas; para que haya espuma, las burbujas deben ser estables", "Las proteínas se reúnen alrededor de las burbujas de vapor", "También coagulan y forman una capa en la superficie, que los glóbulos de grasa engruesan; esa capa impide que las burbujas revienten y suelten su gas", "Un hervor moderado basta; conviene una olla con bastante espacio", "El agua de los fideos se rebalsa por el almidón, que forma una capa delgada en la superficie"],
       ["c1", "c2", "c3", "c4", "c5", "c7", "c8"], HOY),
   src("uiuc-leche", "University of Illinois, Physics Van", "Why cry Over Spilt Milk", "https://van.physics.illinois.edu/ask/listing/12799", "Respuesta",
       ["La leche tiene azúcar, proteína y a veces grasa", "Es mucho más probable que la leche se rebalse que el agua", "En su superficie se forma una especie de nata pegajosa"],
       ["c1", "c2", "c5"], HOY),
   src("atk-leche", "America's Test Kitchen", "Preventing Dairy from Boiling Over", "https://www.americastestkitchen.com/how_tos/5727-preventing-dairy-from-boiling-over", "Texto completo",
       ["Las proteínas de la leche estabilizan las burbujas y evitan que revienten", "La única solución segura fue usar una olla más grande; poner una cuchara o untar el borde con mantequilla solo retrasó el rebalse", "En una olla angosta las burbujas quedan apretadas, con poco espacio para expandirse"],
       ["c3", "c6", "c7"], HOY)]))

# =================================================================== 28-12 relampago-trueno (física)
L = "relampago-trueno"; A = arrow_def(L)
def cloud(x, y, s=1.0, cls="as-svg__cool"):
    return f'<g transform="translate({x},{y}) scale({s})">' + shape("M-44 14 Q-62 10 -54 -8 Q-48 -22 -32 -18 Q-24 -40 0 -36 Q22 -38 28 -20 Q50 -24 54 -4 Q58 14 40 14 Z", cls) + "</g>"
def bolt(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">' + shape("M4 0 L-16 40 L-2 40 L-12 78 L20 28 L6 28 L16 0 Z", "as-svg__sun") + "</g>"
def ear(x, y):
    return disc(x, y - 28, 12, "as-svg__soft") + shape(f"M{x - 16} {y + 14} Q{x - 16} {y - 12} {x} {y - 12} Q{x + 16} {y - 12} {x + 16} {y + 14} Z", "as-svg__fill")
def arcs(x, y, rs):
    return "".join(f'<path d="M{f(x + r * 0.8)} {f(y - r * 0.6)} A{r} {r} 0 0 1 {f(x + r * 0.8)} {f(y + r * 0.6)}" class="as-svg__ink" stroke-width="2.5"/>' for r in rs)
VIS[L] = {
 "c1": svg("Una tormenta: primero se ve el relámpago y después se oye el trueno",
   BG + cloud(90, 70, 1.1) + bolt(90, 84, 1.0) + text(232, 78, "1. relámpago", 17) + text(232, 112, "2. trueno", 17) + arcs(110, 130, (20, 34))),
 "c2": svg("El rayo calienta el aire, el aire se expande de golpe y nace el trueno",
   BG + A + bolt(158, 44, 1.3) + arrow(L, 132, 100, 84, 100, 3) + arrow(L, 190, 100, 238, 100, 3) + arrow(L, 136, 68, 100, 48, 3) + arrow(L, 188, 68, 222, 48, 3) +
   text(54, 130, "aire que", 16) + text(54, 150, "se expande", 16) + text(266, 130, "onda", 16) + text(266, 150, "de sonido", 16) + text(160, 28, "aire muy caliente", 16)),
 "c4": svg("Comparación: la luz va a unos 300.000 kilómetros por segundo; el sonido tarda unos 3 segundos en recorrer 1 kilómetro",
   BG + A + text(20, 44, "luz", 17, "start") + arrow(L, 24, 62, 294, 62, 5) + text(160, 88, "300.000 km en 1 segundo", 16) +
   text(20, 126, "sonido", 17, "start") + arrow(L, 24, 144, 64, 144, 5) + text(160, 172, "1 km en unos 3 segundos", 16)),
 "c5": svg("Se cuentan los segundos entre el relámpago y el trueno y se dividen por 3: 15 segundos son unos 5 kilómetros",
   BG + A + cloud(62, 54, 0.8) + bolt(62, 64, 0.8) + ear(268, 132) + dash(76, 146, 244, 146) + text(160, 136, "unos 5 km", 17) +
   text(196, 50, "15 segundos", 17) + text(196, 76, "15 : 3 = 5", 18) + text(160, 180, "cuenta y divide por 3", 16)),
 "c7": svg("De cerca el trueno suena como un estallido seco; de lejos, como un retumbo largo",
   BG + line(160, 24, 160, 176) + bolt(60, 36, 0.8) + ear(104, 96) + text(80, 136, "cerca", 17) + text(80, 160, "estallido seco", 16) +
   bolt(186, 40, 0.45) + wavy(204, 60, 262, 60, 4, 5) + ear(288, 96) + text(240, 136, "lejos", 17) + text(240, 160, "retumbo largo", 16)),
 "c8": svg("Bajo techo, hay que esperar 30 minutos después del último trueno",
   BG + cloud(66, 56, 0.9) + bolt(66, 66, 0.7) + shape("M120 92 L180 46 L240 92 L228 92 L228 156 L132 156 L132 92 Z", "as-svg__warm") + box(168, 116, 24, 40, "as-svg__soft", 2) +
   disc(274, 76, 24, "as-svg__sun") + shape("M274 52 A24 24 0 0 1 274 100 Z", "as-svg__fill") + text(274, 126, "30 min", 17) + text(160, 182, "desde el último trueno", 16)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Por qué vemos el relámpago antes de oír el trueno?", "Nacen juntos, pero viajan a velocidades muy distintas.",
  [card("c1", "portada", titulo="¿Por qué vemos el relámpago antes de oír el trueno?", texto="Primero el destello. Después, el estruendo. ¿Por qué no llegan al mismo tiempo?", fuentes=["nasa-rayo"]),
   card("c2", "idea", titulo="El trueno nace del rayo", texto="El rayo calienta muchísimo el aire a su paso. Ese aire se expande de golpe y produce una onda de sonido: el trueno.", fuentes=["nws-trueno", "nesdis-rayo"]),
   card("c3", "pregunta", pregunta="Entonces, ¿por qué el trueno nos llega después?", correctaId="b", opciones=[
     ("a", "Porque el trueno se produce varios minutos más tarde", "No: lo produce el propio rayo. Llega después porque el sonido es mucho más lento que la luz."),
     ("b", "Porque el sonido viaja mucho más lento que la luz", "¡Correcto! La luz nos llega casi al instante y el sonido se demora."),
     ("c", "Porque las nubes frenan la luz", "No: la luz llega casi al instante. Es el sonido el que se demora.")], fuentes=["nasa-rayo", "nesdis-rayo", "nws-trueno"]),
   card("c4", "idea", titulo="Una carrera muy dispareja", texto="La luz recorre unos 300.000 kilómetros en un segundo. El sonido, en cambio, tarda unos 3 segundos en avanzar un solo kilómetro por el aire.", fuentes=["nasa-rayo", "noaa-distancia"]),
   card("c5", "idea", titulo="Mide la distancia contando", texto="Cuenta los segundos entre el relámpago y el trueno, y divídelos por 3: el resultado son los kilómetros, aproximadamente. Si cuentas 15 segundos, el rayo cayó a unos 5 kilómetros.", fuentes=["noaa-seguridad", "noaa-distancia"]),
   card("c6", "pregunta", pregunta="Ves un relámpago y oyes el trueno 6 segundos después. ¿A qué distancia cayó el rayo?", correctaId="a", opciones=[
     ("a", "A unos 2 kilómetros", "¡Exacto! 6 dividido por 3 es 2."),
     ("b", "A unos 6 kilómetros", "Casi: falta dividir por 3. Son unos 2 kilómetros."),
     ("c", "A unos 18 kilómetros", "No: se divide por 3, no se multiplica. Son unos 2 kilómetros.")], fuentes=["noaa-seguridad", "noaa-distancia"]),
   card("c7", "revelar", titulo="¿Estallido o retumbo?", texto="A veces el trueno es un estallido seco y otras, un retumbo largo. ¿De qué depende?",
        revelado="Sobre todo de la distancia. Si el rayo cayó cerca, suena como un estallido seco; si cayó a varios kilómetros, como un retumbo.", fuentes=["nws-trueno", "noaa-distancia"]),
   card("c8", "dato", texto="Si oyes un trueno, hay rayos cerca: entra a un lugar seguro. La recomendación de NOAA es quedarse ahí hasta 30 minutos después del último trueno.", fuentes=["noaa-seguridad"])],
  ("El relámpago y el trueno", ["El rayo calienta el aire, que se expande de golpe y produce el trueno.",
                                "Vemos primero el relámpago porque la luz viaja muchísimo más rápido que el sonido.",
                                "Los segundos entre ambos, divididos por 3, dan la distancia aproximada en kilómetros."]),
  [src("nasa-rayo", "NASA, Glenn Research Center", "Lightning Strike", "https://www.grc.nasa.gov/www/k-12/airplane/sound2.html", "Texto completo",
       ["Como la velocidad del sonido es mucho menor que la de la luz, siempre vemos el destello antes de oír el trueno", "La luz viaja a 186.000 millas por segundo (conversión propia: 186.000 x 1,609 = 299.274 km, aproximado a 300.000 km)"],
       ["c1", "c3", "c4"], HOY),
   src("nws-trueno", "NOAA, National Weather Service", "Lightning Science: Thunder", "https://www.weather.gov/safety/lightning-science-thunder", "Texto completo",
       ["La descarga calienta el aire rápidamente y hace que se expanda; eso crea la onda de sonido que oímos como trueno", "El relámpago se ve de inmediato y el sonido demora", "Un estallido seco indica que el rayo pasó cerca; un retumbo, que estaba al menos a varias millas"],
       ["c2", "c3", "c7"], HOY),
   src("nesdis-rayo", "NOAA, NESDIS", "What Causes Lightning and Thunder?", "https://www.nesdis.noaa.gov/about/k-12-education/severe-weather/what-causes-lightning-and-thunder", "Texto completo",
       ["El aire calentado por el rayo se expande de forma explosiva y crea una onda de choque", "La luz viaja mucho más rápido que las ondas de sonido"],
       ["c2", "c3"], HOY),
   src("noaa-distancia", "NOAA, National Weather Service (JetStream)", "Determining distance to a Thunderstorm", "https://www.noaa.gov/jetstream/learning-lesson-determining-distance-to-thunderstorm", "Texto completo",
       ["El sonido recorre aproximadamente un kilómetro cada 3 segundos, y varía con la temperatura", "Un rayo cercano produce un estallido seco; uno lejano, un retumbo continuo"],
       ["c4", "c5", "c6", "c7"], HOY),
   src("noaa-seguridad", "NOAA, National Weather Service (JetStream)", "Lightning Safety", "https://www.noaa.gov/jetstream/lightning-safety", "Texto completo",
       ["Dividir los segundos por 3 da la distancia en kilómetros; si pasan 15 segundos, el rayo está a unos 5 km", "Si se oye un trueno, hay rayos cerca", "Quedarse en un lugar seguro hasta 30 minutos después del último trueno"],
       ["c5", "c6", "c8"], HOY)]))

# =================================================================== 29-12 abejas-hexagonos (biología)
L = "abejas-hexagonos"; A = arrow_def(L)
def hexa(cx, cy, r, cls="as-svg__warm"):
    return shape("M" + " L".join(f"{f(cx + r * math.sin(i * math.pi / 3))} {f(cy - r * math.cos(i * math.pi / 3))}" for i in range(6)) + " Z", cls)
def comb(x, y, r, rows, cols, fill=()):
    w = r * math.sqrt(3); out = ""
    for j in range(rows):
        for i in range(cols):
            out += hexa(x + i * w + (w / 2 if j % 2 else 0), y + j * r * 1.5, r, "as-svg__fill" if (j, i) in fill else "as-svg__sun")
    return out
def bee(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">' +
            '<ellipse cx="-6" cy="-17" rx="9" ry="14" class="as-svg__soft"/><ellipse cx="-6" cy="-17" rx="9" ry="14" class="as-svg__ink"/><ellipse cx="10" cy="-17" rx="9" ry="14" class="as-svg__soft"/><ellipse cx="10" cy="-17" rx="9" ry="14" class="as-svg__ink"/>' +
            '<ellipse cx="0" cy="0" rx="25" ry="14" class="as-svg__sun"/><ellipse cx="0" cy="0" rx="25" ry="14" class="as-svg__ink"/>' +
            line(-8, -13, -8, 13, 'stroke-width="4"') + line(4, -14, 4, 14, 'stroke-width="4"') + disc(27, -2, 8, "as-svg__warm") + line(31, -9, 38, -18) + "</g>")
def tri(x, y, s, up):
    h = s * 0.866
    return shape(f"M{f(x)} {f(y + h)} L{f(x + s / 2)} {f(y)} L{f(x + s)} {f(y + h)} Z" if up else f"M{f(x)} {f(y)} L{f(x + s)} {f(y)} L{f(x + s / 2)} {f(y + h)} Z", "as-svg__warm" if up else "as-svg__soft")
VIS[L] = {
 "c1": svg("Una abeja junto a un panal de celdas con seis lados",
   BG + comb(44, 50, 24, 4, 4) + bee(262, 80, 1.1) + text(262, 136, "celdas", 17) + text(262, 158, "de seis lados", 16)),
 "c2": svg("Triángulos, cuadrados y hexágonos: las tres figuras de lados iguales que cubren una superficie sin huecos",
   BG + "".join(tri(16 + i * 20, 62 + j * 34.6, 40, (i + j) % 2 == 0) for j in range(2) for i in range(3)) +
   "".join(box(122 + i * 37, 58 + j * 37, 37, 37, "as-svg__warm" if (i + j) % 2 else "as-svg__soft", 0) for j in range(2) for i in range(2)) +
   comb(238, 78, 20, 2, 2) + text(56, 162, "triángulos", 16) + text(159, 162, "cuadrados", 16) + text(264, 162, "hexágonos", 16) + text(160, 34, "sin huecos", 17)),
 "c3": svg("Los círculos dejan huecos entre ellos",
   BG + A + "".join(box(50 + i * 48, 36 + j * 48, 48, 48, "as-svg__fill", 0) for i in range(3) for j in range(2)) +
   "".join(disc(74 + i * 48, 60 + j * 48, 24, "as-svg__sun") for i in range(3) for j in range(2)) +
   line(230, 84, 146, 84, 'stroke-width="2.5"') + disc(146, 84, 4, "as-svg__soft") + text(264, 89, "huecos", 17) + text(160, 166, "los círculos no calzan", 17)),
 "c5": svg("Con la misma área, el hexágono tiene menos borde que el cuadrado y el triángulo",
   BG + shape("M20 118 L58 52.2 L96 118 Z", "as-svg__soft") + box(134, 64, 50, 50, "as-svg__warm", 0) + hexa(264, 88, 31, "as-svg__sun") +
   text(58, 146, "más borde", 16) + text(264, 146, "menos borde", 16) + text(160, 34, "misma área", 17) + text(160, 178, "menos borde, menos cera", 16)),
 "c7": svg("El matemático griego Pappus escribió sobre el tema hacia el año 300 y Thomas Hales lo demostró en 1999",
   BG + A + shape("M26 50 Q18 50 18 60 L18 122 L106 122 L106 60 Q106 50 98 50 Z", "as-svg__warm") + hexa(62, 88, 22, "as-svg__sun") +
   box(214, 50, 88, 72, "as-svg__soft", 4) + hexa(258, 86, 22, "as-svg__fill") + arrow(L, 118, 88, 202, 88, 3) +
   text(62, 148, "año 300", 17) + text(62, 170, "Pappus", 16) + text(258, 148, "1999", 17) + text(258, 170, "Hales", 16)),
 "c8": svg("Celdas redondas hechas por las abejas que se vuelven hexágonos al tensarse la cera tibia",
   BG + A + "".join(disc(44 + i * 34 + (17 if j % 2 else 0), 62 + j * 30, 17, "as-svg__sun") for j in range(3) for i in range(2)) +
   arrow(L, 132, 92, 184, 92, 3) + text(158, 78, "calor", 16) + comb(218, 58, 20, 3, 2) + text(70, 162, "redondas", 16) + text(240, 162, "hexágonos", 16) + text(160, 188, "una idea de científicos", 15)),
}
LOTE.append(lesson(L, "Biología", "biologia",
  "¿Por qué las abejas hacen panales hexagonales?", "La figura que ahorra más cera.",
  [card("c1", "portada", titulo="¿Por qué las abejas hacen panales hexagonales?", texto="Las celdas de un panal tienen seis lados y calzan perfecto unas con otras. ¿Qué ventaja tiene esa forma?", fuentes=["npr-abejas", "ebsco-abejas"]),
   card("c2", "idea", titulo="Solo tres figuras calzan", texto="Entre las figuras con todos sus lados y ángulos iguales, solo tres cubren una superficie sin dejar huecos: el triángulo, el cuadrado y el hexágono.", fuentes=["npr-abejas", "ebsco-abejas"]),
   card("c3", "idea", titulo="¿Y por qué no círculos?", texto="Los círculos no calzan bien entre sí: quedan huecos. Rellenarlos exigiría gastar más cera.", fuentes=["ebsco-abejas", "npr-abejas"]),
   card("c4", "pregunta", pregunta="Para guardar lo mismo, ¿qué figura necesita menos cera en sus paredes?", correctaId="c", opciones=[
     ("a", "El triángulo", "Al contrario: de las tres figuras que calzan, es la que más pared necesita. Gana el hexágono."),
     ("b", "El cuadrado", "Cerca, pero el hexágono necesita todavía menos pared."),
     ("c", "El hexágono", "¡Así es! Encierra el mismo espacio con menos pared, y por eso gasta menos cera.")], fuentes=["ebsco-abejas", "plus-abejas"]),
   card("c5", "idea", titulo="Menos borde, menos cera", texto="Si un triángulo, un cuadrado y un hexágono encierran la misma superficie, el hexágono es el que tiene menos borde. En un panal, ese borde es la pared de cera.", fuentes=["ebsco-abejas", "plus-abejas"]),
   card("c6", "pregunta", pregunta="¿Por qué importa tanto ahorrar cera?", correctaId="a", opciones=[
     ("a", "Porque hacerla les cuesta mucha miel", "¡Exacto! Se calcula que consumen entre 6 y 8 kilos de miel por cada kilo de cera."),
     ("b", "Porque la cera pesa más que la miel", "No es por el peso: producir cera les cuesta mucha miel, entre 6 y 8 kilos por cada kilo de cera."),
     ("c", "Porque la cera se acaba en invierno", "No: es porque producirla les cuesta mucha miel, entre 6 y 8 kilos por cada kilo de cera.")], fuentes=["npr-abejas", "plus-abejas"]),
   card("c7", "revelar", titulo="Un problema muy antiguo", texto="Hacia el año 300, el matemático griego Pappus ya escribía sobre esta ventaja del panal. ¿Cuándo se demostró del todo?",
        revelado="Recién en 1999. Ese año, el matemático Thomas Hales entregó una demostración general.", fuentes=["plus-abejas", "npr-abejas"]),
   card("c8", "dato", texto="Según un grupo de científicos, las abejas parten haciendo celdas redondas. El calor de sus cuerpos ablanda la cera, y la tensión la estira hasta formar hexágonos.", fuentes=["nova-abejas"])],
  ("Los hexágonos del panal", ["Solo el triángulo, el cuadrado y el hexágono de lados iguales calzan sin dejar huecos.",
                               "De los tres, el hexágono encierra el mismo espacio con menos pared, así que gasta menos cera.",
                               "Ahorrar cera importa, porque producirla les cuesta a las abejas mucha miel."]),
  [src("npr-abejas", "NPR (Krulwich Wonders)", "What Is It About Bees And Hexagons?", "https://www.npr.org/sections/krulwich/2013/05/13/183704091/what-is-it-about-bees-and-hexagons", "Texto completo",
       ["Las abejas siempre eligen hexágonos", "Solo tres figuras de lados iguales calzan sobre una superficie plana sin dejar huecos: triángulos equiláteros, cuadrados y hexágonos", "Las celdas redondas dejarían huecos que exigirían cera adicional", "Una abeja debe consumir unas ocho onzas de miel para producir una onza de cera", "En 1999, Hales presentó una demostración matemática"],
       ["c1", "c2", "c3", "c6", "c7"], HOY),
   src("ebsco-abejas", "EBSCO Research Starters (Matt Boelkins)", "Mathematical aspects of bees", "https://www.ebsco.com/research-starters/zoology/mathematical-aspects-bees", "Texto completo",
       ["Triángulos equiláteros, cuadrados y hexágonos regulares pueden cubrir el plano", "Las celdas circulares no calzan bien porque quedan espacios entre ellas", "Un hexágono regular de área uno usa menos perímetro (cera) que un cuadrado o un triángulo equilátero: algo más de 3,72 frente a 4 y cerca de 4,56"],
       ["c1", "c2", "c3", "c4", "c5"], HOY),
   src("plus-abejas", "Plus Maths, University of Cambridge", "The sagacity of bees", "https://plus.maths.org/content/plus-advent-calendar-door-24-sagacity-bees", "Texto completo",
       ["Las paredes entre celdas son de cera, que es costosa de producir: para una libra de cera deben consumir unas seis libras de miel", "El panal hexagonal tiene el menor perímetro entre las divisiones del plano en celdas de igual área", "Pappus de Alejandría escribió sobre ello hacia el año 300; Thomas Hales dio una demostración general en 1999"],
       ["c4", "c5", "c6", "c7"], HOY),
   src("nova-abejas", "PBS NOVA", "Honeycombs' Hexagons: A Product of Simple Physics", "https://www.pbs.org/wgbh/nova/article/honeycombs-hexagons-a-product-of-simple-physics", "Texto completo",
       ["Bhushan Karihaloo, de la Universidad de Cardiff, y sus colegas plantean que las abejas hacen celdas circulares", "La cera, ablandada por el calor de los cuerpos de las abejas, es estirada por la tensión superficial hasta formar celdas hexagonales"],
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
    for lid, rev, sha in write("lote11", LOTE):
        print(f"{lid} r{rev}  {sha[:12]}")
