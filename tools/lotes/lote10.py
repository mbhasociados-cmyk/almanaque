# Lote 10 (opción A, 09-12-2026): 7 lecciones nuevas en tarjetas (esquema 2.0), del 16-12 al 22-12-2026.
# Producidas por Claude bajo la delegación de Max del 20-10-2026. Fuentes abiertas y comprobadas el 09-12-2026.
# Cada ilustración muestra solo lo que dice el texto de su tarjeta.
# Salida: borradores/lote10/
import os, sys, math, re
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "visuales"))
from almanaque_lib import card, src, lesson, write, validate_visuals
from svgkit import svg, BG, arrow_def, arrow, text, f

HOY = "2026-12-09"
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

# =================================================================== 16-12 audifonos-ruido (tecnología)
L = "audifonos-ruido"; A = arrow_def(L)
def headset(cx, cy, s=1.0):
    r = 44 * s
    band = f'<path d="M{f(cx - r)} {f(cy)} A{f(r)} {f(r)} 0 0 1 {f(cx + r)} {f(cy)}" class="as-svg__ink" stroke-width="6"/>'
    return band + box(cx - r - 12 * s, cy - 8 * s, 24 * s, 46 * s, "as-svg__fill", 8) + box(cx + r - 12 * s, cy - 8 * s, 24 * s, 46 * s, "as-svg__fill", 8)
VIS[L] = {
 "c1": svg("Unos audífonos que apagan buena parte del ruido de afuera usando más sonido",
   BG + A + headset(84, 92, 1.1) + wavy(300, 72, 160, 72, 5, 6) + cross(150, 72, 7) +
   text(236, 46, "ruido de afuera", 16) + text(236, 126, "se apaga", 16) + text(236, 146, "con más sonido", 16)),
 "c2": svg("La forma del audífono y una espuma que absorbe el sonido impiden físicamente que las ondas lleguen al oído",
   BG + A + shape("M150 30 L190 30 Q210 30 210 50 L210 150 Q210 170 190 170 L150 170 Z", "as-svg__fill") +
   box(126, 34, 24, 132, "as-svg__soft", 6) + "".join(dot(132 + (i % 2) * 12, 46 + i * 10, 2.2, "as-svg__label") for i in range(12)) +
   wavy(20, 70, 112, 70, 4, 6) + wavy(20, 130, 112, 130, 4, 6) +
   text(60, 100, "ruido", 16) + text(266, 80, "espuma", 16) + text(266, 100, "que absorbe", 16) + text(266, 140, "tapa el oído", 16) +
   arrow(L, 230, 80, 156, 80, 2)),
 "c3": svg("Un micrófono puesto lo más cerca posible de donde el sonido entra al oído capta el ruido que llega",
   BG + A + shape("M120 40 L170 40 Q190 40 190 60 L190 140 Q190 160 170 160 L120 160 Z", "as-svg__fill") +
   disc(112, 100, 9, "as-svg__sun") + line(112, 109, 112, 122, 'stroke-width="2"') +
   wavy(20, 100, 96, 100, 4, 6) + text(56, 80, "ruido", 16) +
   arrow(L, 112, 150, 112, 116, 2) + text(112, 180, "micrófono", 16) +
   text(256, 90, "capta el ruido", 16) + text(256, 110, "que llega", 16)),
 "c5": svg("La onda de ruido y la onda de antirruido, del mismo tamaño pero invertida, se suman y se anulan",
   BG + A + text(46, 46, "ruido", 15) + sine(90, 300, 40, 14, 3) +
   text(46, 96, "antirruido", 15) + sine(90, 300, 90, 14, 3, inv=True) +
   line(190, 116, 190, 132, 'stroke-width="2"') + line(182, 124, 198, 124, 'stroke-width="2"') +
   text(46, 160, "juntas", 15) + line(90, 154, 300, 154, 'stroke-width="2.5"') + text(196, 184, "se anulan", 16)),
 "c7": svg("Un avión con motores muy ruidosos en un vuelo transatlántico inspiró la idea",
   BG + A + shape("M40 110 L200 104 Q226 104 236 112 Q226 120 200 120 L40 116 Z", "as-svg__warm") +
   shape("M120 108 L156 60 L170 60 L150 108 Z", "as-svg__warm") + shape("M120 118 L156 158 L170 158 L150 118 Z", "as-svg__warm") +
   shape("M44 110 L32 86 L44 86 L62 110 Z", "as-svg__warm") +
   wavy(232, 70, 300, 50, 3, 5) + wavy(240, 112, 306, 112, 3, 5) + wavy(232, 150, 300, 172, 3, 5) +
   text(160, 34, "motores muy ruidosos", 16) + text(110, 186, "vuelo transatlántico", 16)),
 "c8": svg("La cancelación funciona en un punto; en otros lugares las ondas forman zonas donde el ruido baja y otras donde se duplica",
   BG + "".join(f'<circle cx="80" cy="100" r="{r}" class="as-svg__ink" stroke-dasharray="4 4"/>' for r in (24, 48, 72)) +
   disc(80, 100, 8, "as-svg__fill") + text(80, 186, "funciona en un punto", 15) +
   box(190, 40, 110, 40, "as-svg__soft", 6) + text(245, 66, "ruido baja", 16) +
   box(190, 100, 110, 40, "as-svg__warm", 6) + text(245, 126, "ruido x2", 16) + text(245, 170, "en otros lugares", 15)),
}
LOTE.append(lesson(L, "Tecnología", "tecnologia",
  "¿Cómo funcionan los audífonos con cancelación de ruido?", "Apagan el ruido con un sonido opuesto: el antirruido.",
  [card("c1", "portada", titulo="¿Cómo funcionan los audífonos con cancelación de ruido?", texto="Algunos audífonos apagan buena parte del ruido de afuera. Lo curioso es que lo hacen con más sonido. ¿Cómo?", fuentes=["mf-anc", "hsw-anc"]),
   card("c2", "idea", titulo="Primero, tapar", texto="Algunos audífonos tienen una forma que impide que las ondas de sonido lleguen al oído. Además usan materiales que absorben el sonido, como espuma de alta densidad.", fuentes=["mf-anc"]),
   card("c3", "idea", titulo="Un micrófono escucha", texto="Los audífonos con cancelación activa llevan un micrófono lo más cerca posible de donde el sonido entra al oído. Ese micrófono capta el ruido que viene llegando.", fuentes=["mf-anc"]),
   card("c4", "pregunta", pregunta="Con lo que capta el micrófono, ¿qué sonido producen los audífonos?", correctaId="b", opciones=[
     ("a", "Una copia igual del ruido, para que se escuche parejo", "No: una copia igual no lo apagaría. Producen una onda exactamente opuesta: el antirruido."),
     ("b", "Una onda exactamente opuesta al ruido: el antirruido", "¡Exacto! Esa onda opuesta se junta con el ruido y lo cancela."),
     ("c", "Un pitido fuerte que tapa el ruido", "No: producen una onda exactamente opuesta al ruido, llamada antirruido.")], fuentes=["mf-anc", "hsw-anc"]),
   card("c5", "idea", titulo="Ondas que se anulan", texto="El antirruido tiene el mismo tamaño que la onda del ruido, pero invertida. Al juntarse, las dos ondas se cancelan: es la interferencia destructiva.", fuentes=["sciam-anc", "hsw-anc"]),
   card("c6", "pregunta", pregunta="¿Con qué sonidos es más eficaz la cancelación activa?", correctaId="a", opciones=[
     ("a", "Con los sonidos graves", "¡Así es! La cancelación activa es más eficaz con los sonidos graves."),
     ("b", "Con los sonidos agudos", "No: es más eficaz con los sonidos graves."),
     ("c", "Funciona igual con todos los sonidos", "No: es más eficaz con los sonidos graves.")], fuentes=["mf-anc"]),
   card("c7", "revelar", titulo="¿De dónde salió la idea?", texto="¿Qué inspiró estos audífonos?",
        revelado="Los impulsó Amar Bose, ingeniero formado en el MIT, inspirado por el ruido insoportable de los motores de un avión en un vuelo transatlántico.", fuentes=["mf-anc"]),
   card("c8", "dato", texto="El antirruido cancela el ruido en un punto. En otros lugares, las mismas ondas pueden formar zonas donde el ruido baja y otras donde se duplica.", fuentes=["sciam-anc"])],
  ("Audífonos con cancelación de ruido", ["Un micrófono capta el ruido que viene llegando al oído.",
                                          "Los audífonos producen una onda opuesta, el antirruido, que lo cancela.",
                                          "La cancelación activa es más eficaz con los sonidos graves."]),
  [src("mf-anc", "Mental Floss", "How Do Noise-Canceling Headphones Work?", "https://www.mentalfloss.com/article/49988/how-do-noise-canceling-headphones-work", "Texto completo",
       ["Algunos audífonos tienen una forma pensada para impedir físicamente que las ondas de sonido lleguen al oído, con materiales que absorben el sonido como espuma de alta densidad", "Se coloca un micrófono lo más cerca posible de donde el sonido entra al oído, que capta las frecuencias del ruido que llega", "Los audífonos generan una frecuencia exactamente 180 grados fuera de fase con el ruido: un 'antirruido' que lo cancela", "La cancelación activa usa 'interferencia destructiva' y es más eficaz en las frecuencias bajas", "Fue impulsada por Amar Bose, graduado del MIT, inspirado por el ruido intolerable de los motores a reacción en un vuelo transatlántico"],
       ["c1", "c2", "c3", "c4", "c6", "c7"], HOY),
   src("hsw-anc", "HowStuffWorks", "How Does Noise Cancelling Work", "https://electronics.howstuffworks.com/gadgets/audio-music/noise-canceling-headset.htm", "Texto principal",
       ["Los audífonos con cancelación activa generan ondas de sonido precisamente opuestas ('antirruido') al ruido de fondo no deseado", "Las ondas se cancelan entre sí por un proceso llamado interferencia destructiva"],
       ["c1", "c4", "c5"], HOY),
   src("sciam-anc", "Scientific American (blog)", "How do Active Noise Canceling Headphones Work?", "https://www.scientificamerican.com/blog/psi-vid/how-do-active-noise-canceling-headphones-work/", "Texto completo",
       ["Un parlante de cancelación emite una onda de sonido con la misma amplitud pero con fase invertida respecto del sonido original", "Las ondas se combinan, en un proceso llamado interferencia, y se cancelan entre sí", "Un sistema de cancelación funciona en un punto; en otros lugares las ondas forman zonas alternadas de interferencia, que reducen el ruido en algunos puntos y lo duplican en otros"],
       ["c5", "c8"], HOY)]))

# =================================================================== 17-12 neruda-poesia (literatura)
L = "neruda-poesia"; A = arrow_def(L)
def bk(x, y, w, h, cls, title_lines, size=15):
    out = box(x, y, w, h, cls, 4) + line(x + 8, y, x + 8, y + h)
    for i, t in enumerate(title_lines):
        out += text(x + w / 2 + 4, y + 28 + i * 18, t, size)
    return out
def medal(x, y, cls="as-svg__sun"):
    return shape(f"M{x - 10} {y - 40} L{x - 4} {y - 14} L{x + 4} {y - 14} L{x + 10} {y - 40} Z", "as-svg__warm") + disc(x, y, 18, cls)
VIS[L] = {
 "c1": svg("Pablo Neruda nació en Parral en 1904 y recibió el Premio Nobel de Literatura en 1971",
   BG + bk(30, 60, 70, 100, "as-svg__warm", []) + bk(60, 44, 70, 100, "as-svg__soft", []) + bk(90, 30, 70, 100, "as-svg__fill", []) +
   text(240, 70, "Parral, 1904", 17) + text(240, 118, "Premio Nobel", 17) + text(240, 140, "de Literatura, 1971", 16)),
 "c2": svg("El nombre Ricardo Eliecer Neftalí Reyes Basoalto cambia en 1920 al seudónimo Pablo Neruda",
   BG + A + box(16, 30, 288, 56, "as-svg__soft", 6) + text(160, 54, "Ricardo Eliecer Neftalí", 16) + text(160, 74, "Reyes Basoalto", 16) +
   arrow(L, 160, 92, 160, 116, 2) + text(214, 110, "1920", 16) +
   box(70, 124, 180, 44, "as-svg__fill", 6) + text(160, 152, "Pablo Neruda", 18)),
 "c3": svg("En 1924, a los 19 años, publicó Veinte poemas de amor y una canción desesperada",
   BG + bk(30, 30, 120, 140, "as-svg__warm", ["Veinte", "poemas", "de amor"]) +
   shape("M94 132 C80 118 76 108 86 102 C92 98 94 104 94 106 C94 104 96 98 102 102 C112 108 108 118 94 132 Z", "as-svg__fill") +
   text(236, 80, "1924", 18) + text(236, 120, "a los 19 años", 16)),
 "c5": svg("Canto general apareció en México en 1950; trata la historia y la identidad latinoamericana y lo escribió oculto en Chile",
   BG + bk(24, 30, 110, 140, "as-svg__fill", ["Canto", "general"]) +
   text(226, 50, "México, 1950", 17) + text(226, 92, "historia e identidad", 15) + text(226, 110, "latinoamericana", 15) +
   text(226, 152, "escrito oculto", 15) + text(226, 170, "en Chile", 15)),
 "c7": svg("Dos premios: el Premio Nacional de Literatura en 1945 y el Premio Nobel de Literatura en 1971",
   BG + medal(90, 100) + text(90, 106, "1945", 15) + text(90, 146, "Premio", 16) + text(90, 166, "Nacional", 16) +
   medal(230, 100, "as-svg__fill") + text(230, 106, "1971", 15) + text(230, 146, "Premio", 16) + text(230, 166, "Nobel", 16)),
 "c8": svg("Residencia en la tierra, escrito en sus viajes por Oriente y Europa, es para la crítica una de sus obras cumbre",
   BG + bk(24, 30, 110, 140, "as-svg__soft", ["Residencia", "en la", "tierra"]) +
   text(228, 60, "escrito en viajes", 16) + text(228, 80, "por Oriente y Europa", 15) +
   shape("M228 112 L236 130 L256 132 L240 144 L246 164 L228 152 L210 164 L216 144 L200 132 L220 130 Z", "as-svg__sun") +
   text(228, 188, "una obra cumbre", 15)),
}
LOTE.append(lesson(L, "Literatura", "literatura",
  "¿Qué distingue la poesía de Pablo Neruda?", "Del amor a la historia de América y a las cosas de todos los días.",
  [card("c1", "portada", titulo="¿Qué distingue la poesía de Pablo Neruda?", texto="Pablo Neruda nació en Parral en 1904 y recibió el Premio Nobel de Literatura en 1971. ¿Sobre qué escribió?", fuentes=["bcn-neruda"]),
   card("c2", "idea", titulo="Un nombre nuevo", texto="Se llamaba Ricardo Eliecer Neftalí Reyes Basoalto. En 1920 adoptó el seudónimo Pablo Neruda, para evitar preocupaciones familiares: a su padre no le agradaba la poesía.", fuentes=["bcn-neruda", "mc-neruda"]),
   card("c3", "idea", titulo="Amor a los 19 años", texto="En 1924, a los 19 años, publicó Veinte poemas de amor y una canción desesperada, un libro lleno de erotismo y romanticismo. Lo hizo conocido como uno de los escritores más prodigiosos del país.", fuentes=["mc-neruda", "bcn-neruda"]),
   card("c4", "pregunta", pregunta="¿Qué libro de Neruda es una creación poética sobre la historia y la identidad de América Latina?", correctaId="a", opciones=[
     ("a", "Canto general", "¡Exacto! Canto general recorre la historia y la identidad latinoamericana."),
     ("b", "Veinte poemas de amor y una canción desesperada", "No: ese libro trata del amor. El de la historia latinoamericana es Canto general."),
     ("c", "Odas elementales", "No: las odas tratan de cosas cotidianas. El de la historia latinoamericana es Canto general.")], fuentes=["mc-neruda"]),
   card("c5", "idea", titulo="Un libro escrito a escondidas", texto="Canto general apareció en México en 1950. Neruda lo escribió mientras permanecía oculto en Chile.", fuentes=["mc-neruda", "uch-neruda"]),
   card("c6", "pregunta", pregunta="En Odas elementales, publicadas en 1954, ¿qué convierte Neruda en poesía?", correctaId="b", opciones=[
     ("a", "Solo grandes batallas", "No: en las odas, Neruda poetiza el mundo cotidiano."),
     ("b", "Objetos y elementos de todos los días", "¡Así es! En las odas, las cosas cotidianas adquieren estatus poético."),
     ("c", "Únicamente paisajes de otros países", "No: en las odas, Neruda poetiza el mundo cotidiano.")], fuentes=["mc-neruda"]),
   card("c7", "revelar", titulo="Sus grandes premios", texto="¿Qué premios recibió Neruda?",
        revelado="En 1945, el Premio Nacional de Literatura. En 1971, el Premio Nobel de Literatura: fue el sexto escritor de habla hispana y el tercer latinoamericano en recibirlo.", fuentes=["mc-neruda", "uch-neruda"]),
   card("c8", "dato", texto="Residencia en la tierra, escrito en sus viajes por Oriente y Europa, se convirtió a ojos de la crítica en una de sus obras cumbre.", fuentes=["mc-neruda"])],
  ("La poesía de Neruda", ["Con Veinte poemas de amor, publicado en 1924, se hizo conocido muy joven.",
                           "Canto general (1950) es una creación poética sobre la historia y la identidad latinoamericana.",
                           "En Odas elementales convirtió en poesía las cosas de todos los días."]),
  [src("mc-neruda", "Memoria Chilena, Biblioteca Nacional de Chile", "Pablo Neruda (1904-1973)", "https://www.memoriachilena.gob.cl/602/w3-article-3638.html", "Presentación del minisitio",
       ["Adoptó el seudónimo con el fin de evitar las preocupaciones familiares; la poesía no fue del agrado de su padre", "En 1924 la Editorial Nascimento publicó Veinte poemas de amor y una canción desesperada, texto fundamental plagado de erotismo y romanticismo, que lo catapultó como uno de los escritores más prodigiosos del ámbito nacional", "Residencia en la tierra, libro escrito en sus viajes por oriente y Europa, se convertirá a ojos de la crítica en una de sus obras cumbres", "En 1950 aparece en México su Canto General, una creación poética y literaria de la historia e identidad latinoamericana", "En 1954 publica Las uvas y el viento y Odas elementales, que buscan poetizar el mundo cotidiano: objetos y elementos cotidianos adquieren estatus poético", "En 1945 fue galardonado con el Premio Nacional de Literatura", "En 1971 recibió el Premio Nobel de Literatura, siendo el sexto escritor de habla hispana y el tercer latinoamericano"],
       ["c2", "c3", "c4", "c5", "c6", "c7", "c8"], HOY),
   src("bcn-neruda", "Biblioteca del Congreso Nacional de Chile", "Reseña biográfica parlamentaria: Pablo Neruda", "https://www.bcn.cl/historiapolitica/resenas_parlamentarias/wiki/Pablo_Neruda", "Ficha y biografía",
       ["Nombre: Ricardo Eliecer Neftalí Reyes Basoalto; nació el 12 de julio de 1904 en Parral", "Octubre de 1920: adoptó el seudónimo de Pablo Neruda", "Veinte poemas de amor fue editado en junio de 1924", "21 de octubre de 1971: obtuvo el Premio Nobel de Literatura", "Cálculo propio: entre el 12 de julio de 1904 y junio de 1924 hay 19 años cumplidos"],
       ["c1", "c2", "c3"], HOY),
   src("uch-neruda", "Universidad de Chile", "Pablo Neruda — Premio Nacional de Literatura 1945", "https://uchile.cl/presentacion/historia/grandes-figuras/premios-nacionales/literatura/pablo-neruda", "Texto biográfico",
       ["Premio Nacional de Literatura 1945", "Desde esa fecha permaneció oculto en Chile, escribiendo el Canto General", "En 1950 apareció en México Canto General", "En octubre de 1971 recibió el Premio Nobel de Literatura"],
       ["c5", "c7"], HOY)]))

# =================================================================== 18-12 copos-nieve (física)
L = "copos-nieve"; A = arrow_def(L)
def flake(cx, cy, r, branches=2, rot=0.0, w=2.5):
    out = ""
    for i in range(6):
        a = rot + i * math.pi / 3
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        out += line(cx, cy, ex, ey, f'stroke-width="{w}"')
        for k in range(1, branches + 1):
            t = k / (branches + 1) + 0.1
            bx, by = cx + r * t * math.cos(a), cy + r * t * math.sin(a)
            bl = r * 0.3 * (1 - t * 0.5)
            for sgn in (-1, 1):
                b = a + sgn * math.pi / 4
                out += line(bx, by, bx + bl * math.cos(b), by + bl * math.sin(b), f'stroke-width="{w * 0.8}"')
    return out
def hexa(cx, cy, r, cls="as-svg__soft", rot=0.0):
    pts = [(cx + r * math.cos(rot + i * math.pi / 3), cy + r * math.sin(rot + i * math.pi / 3)) for i in range(6)]
    p = " ".join(f"{f(x)},{f(y)}" for x, y in pts)
    return f'<polygon points="{p}" class="{cls}"/><polygon points="{p}" class="as-svg__ink"/>', pts
def cloud(x, y, s=1.0):
    d = (f"M{f(x - 50 * s)} {f(y + 14 * s)} Q{f(x - 62 * s)} {f(y - 8 * s)} {f(x - 34 * s)} {f(y - 10 * s)} Q{f(x - 26 * s)} {f(y - 34 * s)} {f(x)} {f(y - 26 * s)} "
         f"Q{f(x + 24 * s)} {f(y - 40 * s)} {f(x + 38 * s)} {f(y - 12 * s)} Q{f(x + 62 * s)} {f(y - 8 * s)} {f(x + 50 * s)} {f(y + 14 * s)} Z")
    return shape(d, "as-svg__soft")
VIS[L] = {
 "c1": svg("Un copo de nieve con seis puntas",
   BG + '<circle cx="100" cy="100" r="74" class="as-svg__cool"/>' + flake(100, 100, 66, 2, -math.pi / 2) +
   text(240, 90, "6 lados", 18) + text(240, 116, "o puntas", 17) + text(240, 150, "¿por qué seis?", 16)),
 "c2": svg("En una nube, una gotita de agua muy fría se congela y forma un cristal de hielo; a veces alrededor de una partícula de polvo o de polen",
   BG + A + cloud(100, 70, 1.2) + disc(72, 64, 9, "as-svg__cool") + text(60, 116, "gotita fría", 15) +
   dot(124, 64, 4, "as-svg__label") + text(156, 116, "polvo o polen", 15) +
   arrow(L, 186, 60, 226, 60, 2) + hexa(264, 60, 26, "as-svg__cool")[0] + text(264, 112, "cristal de hielo", 15) +
   text(160, 168, "se congela en el cielo", 16)),
 "c3": svg("Las moléculas de agua del hielo se unen formando un hexágono, por eso el cristal tiene seis caras",
   BG + hexa(100, 100, 56, "as-svg__soft")[0] + "".join(disc(x, y, 9, "as-svg__fill") for x, y in hexa(100, 100, 56)[1]) +
   text(236, 76, "moléculas", 16) + text(236, 96, "de agua", 16) + text(236, 136, "se unen en", 16) + text(236, 156, "un hexágono", 16)),
 "c5": svg("Mientras cae, el vapor de agua se pega al cristal y le crecen ramas",
   BG + A + hexa(100, 100, 20, "as-svg__cool")[0] + flake(100, 100, 64, 1, 0, 2) +
   "".join(dot(100 + 80 * math.cos(a), 100 + 80 * math.sin(a), 3, "as-svg__label") for a in (0.5, 1.5, 2.6, 3.7, 4.8, 5.8)) +
   arrow(L, 196, 40, 196, 160, 2) + text(214, 100, "cae", 16, "start") +
   text(262, 60, "vapor de", 15) + text(262, 78, "agua", 15) + text(262, 140, "crecen", 15) + text(262, 158, "ramas", 15)),
 "c7": svg("Dos copos distintos: el más mínimo cambio del ambiente cambia su forma",
   BG + flake(76, 90, 52, 2, -math.pi / 2) + flake(244, 90, 52, 1, -math.pi / 2, 3.5) +
   line(150, 82, 170, 82, 'stroke-width="3"') + line(150, 98, 170, 98, 'stroke-width="3"') + line(154, 110, 166, 70, 'stroke-width="3"') +
   text(160, 176, "cada uno es distinto", 16)),
 "c8": svg("Los copos con forma de arbolito, las dendritas, se forman entre 20 y 25 grados bajo cero con mucha humedad",
   BG + flake(84, 100, 70, 3, -math.pi / 2, 2) +
   text(230, 56, "dendrita", 17) + text(230, 100, "−20 a −25 °C", 17) + text(230, 140, "mucha humedad", 16)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Por qué los copos de nieve tienen seis puntas?", "Las moléculas del hielo se unen en forma de hexágono.",
  [card("c1", "portada", titulo="¿Por qué los copos de nieve tienen seis puntas?", texto="Todos los copos de nieve tienen seis lados o puntas. ¿Por qué justo seis?", fuentes=["met-copo"]),
   card("c2", "idea", titulo="Nace en una nube", texto="Un copo empieza como una gotita de agua muy fría que se congela en el cielo y forma un cristal de hielo. A veces se forma alrededor de una partícula de polvo o de polen.", fuentes=["met-copo"]),
   card("c3", "idea", titulo="Moléculas en hexágono", texto="En el hielo, las moléculas de agua se unen entre sí formando una estructura de seis lados: un hexágono. Por eso cada cara del cristal también tiene seis lados.", fuentes=["met-copo", "noaa-copo"]),
   card("c4", "pregunta", pregunta="¿Por qué un copo de nieve tiene seis puntas?", correctaId="b", opciones=[
     ("a", "Porque el viento lo corta en seis partes", "No: viene de cómo se unen las moléculas de agua en el hielo, en forma de hexágono."),
     ("b", "Porque las moléculas del hielo se unen en forma de hexágono", "¡Exacto! La forma de seis lados del hielo se repite en todo el copo."),
     ("c", "Es pura casualidad", "No: todos los copos tienen seis lados o puntas, por cómo se unen las moléculas del hielo.")], fuentes=["met-copo"]),
   card("c5", "idea", titulo="Le crecen brazos", texto="Mientras el cristal cae, el vapor de agua del aire se deposita sobre él. Como el vapor se pega a lo primero que toca, al cristal le crecen ramas.", fuentes=["met-copo", "noaa-copo"]),
   card("c6", "pregunta", pregunta="¿Qué cambia la forma que toma un copo?", correctaId="a", opciones=[
     ("a", "La temperatura y la cantidad de agua en el aire", "¡Así es! Cambios casi imperceptibles en ambas cambian cómo se pegan las moléculas."),
     ("b", "El color de la nube", "No: lo que cambia su forma es la temperatura y la cantidad de agua en el aire."),
     ("c", "La hora del día", "No: lo que cambia su forma es la temperatura y la cantidad de agua en el aire.")], fuentes=["noaa-copo"]),
   card("c7", "revelar", titulo="¿Hay dos copos iguales?", texto="¿Existen dos copos de nieve idénticos?",
        revelado="Como regla general, no: el más mínimo cambio en el ambiente donde se formó cada copo cambia su forma.", fuentes=["met-copo", "noaa-copo"]),
   card("c8", "dato", texto="Los copos con forma de arbolito se llaman dendritas. Se forman con temperaturas muy bajas, de −20 a −25 °C, cuando el aire tiene mucha humedad.", fuentes=["met-copo"])],
  ("El copo de nieve", ["Nace cuando una gotita de agua muy fría se congela en una nube.",
                        "Las moléculas del hielo se unen en forma de hexágono: por eso tiene seis puntas.",
                        "La temperatura y la humedad del aire cambian la forma de cada copo."]),
  [src("met-copo", "Met Office (servicio meteorológico del Reino Unido)", "How do snowflakes form?", "https://www.metoffice.gov.uk/learning/snow/snowflake", "Texto completo",
       ["Un copo de nieve comienza como una gotita de agua sobreenfriada que se congela en el cielo y crea un cristal de hielo; en nubes más cálidas pueden formarse alrededor de un núcleo como una partícula de polvo o de polen", "Todos los copos tienen seis lados o puntas por la forma en que se forman", "Las moléculas de los cristales de hielo se unen entre sí en una estructura hexagonal", "Al caer, las moléculas de agua del aire se depositan sobre el cristal de hielo", "Que todos los copos son únicos es, como regla general, completamente cierto, por el más mínimo cambio en el ambiente donde se formó", "Las dendritas (nombre que significa 'parecido a un árbol') se forman a temperaturas muy bajas, de −20 a −25 °C, cuando la atmósfera tiene abundante humedad"],
       ["c1", "c2", "c3", "c4", "c5", "c7", "c8"], HOY),
   src("noaa-copo", "NOAA NESDIS (con NASA Space Place)", "How Do Snowflakes Form?", "https://www.nesdis.noaa.gov/about/k-12-education/ice-snow/how-do-snowflakes-form", "Texto completo",
       ["La estructura cristalina del hielo congelado es de seis lados; por eso cada faceta helada también tiene seis lados", "Se forman ramas porque el vapor de agua se condensa en lo primero que toca", "Cambios casi imperceptibles en la temperatura y en la cantidad de agua del aire cambian cómo actúan y se condensan las moléculas", "Por eso nunca se encontrarán dos copos realmente idénticos"],
       ["c3", "c5", "c6", "c7"], HOY)]))

# =================================================================== 19-12 sal-hielo (química)
L = "sal-hielo"; A = arrow_def(L)
def grains(x0, y0, n, dx=14, dy=0):
    return "".join(f'<rect x="{f(x0 + i * dx)}" y="{f(y0 + (i % 2) * 4 + i * dy)}" width="6" height="6" class="as-svg__sun"/><rect x="{f(x0 + i * dx)}" y="{f(y0 + (i % 2) * 4 + i * dy)}" width="6" height="6" class="as-svg__ink"/>' for i in range(n))
def thermo(x, y0, y1, level, label):
    return (box(x - 8, y0, 16, y1 - y0, "as-svg__soft", 8) + f'<rect x="{x - 4}" y="{level}" width="8" height="{y1 - level}" class="as-svg__fill"/>' +
            disc(x, y1 + 6, 11, "as-svg__fill") + text(x, y1 + 36, label, 15))
VIS[L] = {
 "c1": svg("Un camino con hielo al que se le echa sal",
   BG + A + '<rect x="0" y="120" width="320" height="80" class="as-svg__warm"/>' + line(0, 120, 320, 120, 'stroke-width="2"') +
   box(30, 104, 260, 16, "as-svg__cool", 4) + text(76, 160, "hielo", 16) +
   grains(150, 70, 8, 16) + arrow(L, 200, 40, 200, 64, 2) + text(120, 50, "sal", 17) + text(250, 170, "¿por qué?", 16)),
 "c2": svg("A 0 grados, sobre el hielo hay una capa delgada de agua: el agua derrite algo de hielo y el hielo congela algo de agua",
   BG + A + box(16, 100, 124, 70, "as-svg__cool", 4) + text(78, 142, "hielo", 17) +
   box(16, 76, 124, 24, "as-svg__soft", 4) + text(78, 94, "capa de agua", 15) +
   arrow(L, 154, 124, 154, 84, 2) + text(164, 110, "agua derrite hielo", 15, "start") +
   arrow(L, 154, 40, 154, 80, 2) + text(164, 58, "hielo congela agua", 15, "start") + text(60, 46, "a 0 °C", 18)),
 "c3": svg("La sal disuelta separa las moléculas de agua y les cuesta unirse en la estructura rígida del hielo",
   BG + "".join(disc(40 + (i % 6) * 40, 60 + (i // 6) * 40, 8, "as-svg__cool") for i in range(18)) +
   "".join(f'<rect x="{56 + (i % 5) * 40}" y="{76 + (i // 5) * 40}" width="9" height="9" class="as-svg__sun"/><rect x="{56 + (i % 5) * 40}" y="{76 + (i // 5) * 40}" width="9" height="9" class="as-svg__ink"/>' for i in range(10)) +
   text(70, 30, "agua", 16) + text(230, 30, "sal", 16) + text(160, 190, "les cuesta unirse en hielo", 15)),
 "c5": svg("Sin sal el agua se congela a 0 grados; según cuánta sal tenga, recién a 4 grados bajo cero",
   BG + line(40, 60, 290, 60, 'stroke-dasharray="4 4"') + text(28, 64, "0 °C", 15, "end") +
   thermo(110, 30, 140, 60, "sin sal") + thermo(220, 30, 140, 96, "con sal") +
   text(270, 100, "−4 °C", 16, "start") + line(232, 96, 264, 96, 'stroke-width="2"') + text(200, 26, "más sal, más baja", 15)),
 "c7": svg("La sal común es cloruro de sodio; el cloruro de calcio y el de magnesio se separan en tres iones y bajan aún más el punto de congelación",
   BG + box(14, 40, 90, 70, "as-svg__soft", 6) + text(59, 68, "cloruro", 15) + text(59, 86, "de sodio", 15) + text(59, 134, "sal común", 15) +
   box(115, 40, 90, 70, "as-svg__warm", 6) + text(160, 68, "cloruro", 15) + text(160, 86, "de calcio", 15) +
   box(216, 40, 90, 70, "as-svg__warm", 6) + text(261, 68, "cloruro de", 15) + text(261, 86, "magnesio", 15) +
   "".join(disc(160 + d, 132, 6, "as-svg__fill") + disc(261 + d, 132, 6, "as-svg__fill") for d in (-18, 0, 18)) +
   text(210, 170, "3 iones: bajan más", 15)),
 "c8": svg("El azúcar y el alcohol también bajan el punto de congelación del agua",
   BG + box(40, 70, 50, 50, "as-svg__soft", 4) + text(65, 146, "azúcar", 16) +
   shape("M150 50 L170 50 L170 70 Q184 78 184 96 L184 130 L136 130 L136 96 Q136 78 150 70 Z", "as-svg__cool") + text(160, 152, "alcohol", 16) +
   text(250, 80, "también bajan", 16) + text(250, 100, "el punto de", 16) + text(250, 120, "congelación", 16)),
}
LOTE.append(lesson(L, "Química cotidiana", "quimica",
  "¿Por qué la sal derrite el hielo de los caminos?", "La sal hace que al agua le cueste más congelarse.",
  [card("c1", "portada", titulo="¿Por qué la sal derrite el hielo de los caminos?", texto="En los caminos con hielo se suele echar sal. ¿Por qué ayuda a que haya menos hielo?", fuentes=["brit-sal", "pbs-sal"]),
   card("c2", "idea", titulo="A 0 °C, un tira y afloja", texto="El agua se congela a 0 °C. A esa temperatura, sobre el hielo hay una capa delgada de agua: el agua derrite algo de hielo y, a la vez, el hielo congela algo de agua.", fuentes=["brit-sal"]),
   card("c3", "idea", titulo="La sal estorba", texto="La sal disuelta hace más difícil que las moléculas de agua se unan en la estructura rígida del hielo. Así, el punto de congelación del agua baja.", fuentes=["brit-sal", "pbs-sal"]),
   card("c4", "pregunta", pregunta="Con sal, a 0 °C, el hielo ya no congela la capa de agua. ¿Qué pasa entonces?", correctaId="a", opciones=[
     ("a", "El agua sigue derritiendo hielo, y queda menos hielo", "¡Exacto! El agua aún puede derretir el hielo, pero el hielo ya no congela el agua."),
     ("b", "Se forma todavía más hielo", "No: con sal el hielo ya no congela el agua, pero el agua sigue derritiendo el hielo. Queda menos hielo."),
     ("c", "No pasa nada distinto", "No: el agua sigue derritiendo hielo y el hielo ya no congela el agua. Queda menos hielo.")], fuentes=["brit-sal"]),
   card("c5", "idea", titulo="Más sal, más baja", texto="Mientras más sal se disuelve en el agua, más baja su punto de congelación. Según cuánta sal tenga, el agua puede congelarse recién a −4 °C.", fuentes=["pbs-sal", "fsu-sal"]),
   card("c6", "pregunta", pregunta="¿Existe un límite para el agua con sal común?", correctaId="b", opciones=[
     ("a", "No: se mantiene líquida a cualquier temperatura", "No: hay un límite. La temperatura más baja para el agua con sal común en estado líquido es −21,1 °C."),
     ("b", "Sí: bajo −21,1 °C ya no puede seguir líquida", "¡Así es! Esa es la temperatura más baja posible para el agua con sal común en estado líquido."),
     ("c", "Sí: solo funciona sobre 0 °C", "No: funciona bajo 0 °C. El límite para el agua con sal común en estado líquido es −21,1 °C.")], fuentes=["fsu-sal"]),
   card("c7", "revelar", titulo="¿Solo sirve la sal común?", texto="¿Hay otras sales que funcionen?",
        revelado="Sí. La sal común es cloruro de sodio. El cloruro de calcio y el de magnesio se separan en tres partículas (iones) al disolverse y bajan aún más el punto de congelación.", fuentes=["brit-sal", "pbs-sal"]),
   card("c8", "dato", texto="No solo la sal: el azúcar y el alcohol disueltos en agua también bajan su punto de congelación.", fuentes=["fsu-sal"])],
  ("La sal y el hielo", ["A 0 °C, el hielo y el agua se derriten y se congelan a la vez.",
                         "La sal hace más difícil que el agua forme hielo: baja su punto de congelación.",
                         "Mientras más sal, más baja ese punto, pero con sal común hay un límite: −21,1 °C."]),
  [src("brit-sal", "Encyclopaedia Britannica", "Why Does Salt Melt Ice?", "https://www.britannica.com/story/why-does-salt-melt-ice", "Texto completo",
       ["32 °F (0 °C) es el punto de congelación del agua", "Sobre el hielo hay una capa delgada de agua que constantemente derrite algo del hielo, mientras el hielo de abajo congela algo del agua", "La sal baja el punto de congelación del agua: el hielo ya no puede congelar esa capa de agua a 32 °F, pero el agua aún puede derretir el hielo", "La sal hace más difícil que las moléculas de agua se unan en su estructura rígida", "La sal de mesa es cloruro de sodio; el cloruro de calcio es más eficaz porque puede separarse en tres iones"],
       ["c1", "c2", "c3", "c4", "c7"], HOY),
   src("pbs-sal", "PBS NewsHour", "How Does Salt Battle Road Ice?", "https://www.pbs.org/newshour/science/why-does-salt-melt-road-ice", "Texto completo (18-01-2011)",
       ["Al agregar sal, el punto de congelación baja", "Mientras más sal se disuelve en el agua, más baja el punto de congelación; el agua puede congelarse a −4 °C, según cuánta sal tenga disuelta", "Se usa comúnmente el cloruro de sodio; el cloruro de magnesio y el de calcio se separan en tres iones y bajan aún más el punto de congelación"],
       ["c1", "c3", "c5", "c7"], HOY),
   src("fsu-sal", "Frostburg State University (Fred Senese, General Chemistry Online)", "Why does salt melt ice?", "https://antoine.frostburg.edu/chem/senese/101/solutions/faq/why-salt-melts-ice.shtml", "Texto completo",
       ["Mientras mayor es la concentración de sal, mayor es el descenso del punto de congelación", "La temperatura más baja posible para una solución líquida de sal es −21,1 °C", "El azúcar, el alcohol u otras sales también bajan el punto de congelación"],
       ["c5", "c6", "c8"], HOY)]))

# =================================================================== 20-12 refrigerador (tecnología)
L = "refrigerador"; A = arrow_def(L)
def fridge(x, y, w=90, h=150):
    return box(x, y, w, h, "as-svg__soft", 8) + line(x, y + h * 0.36, x + w, y + h * 0.36) + line(x + w - 14, y + 14, x + w - 14, y + 36, 'stroke-width="3"') + line(x + w - 14, y + h * 0.36 + 14, x + w - 14, y + h * 0.36 + 44, 'stroke-width="3"')
def coil(x0, y0, w, n, h=10):
    d = f"M{x0} {y0}" + "".join(f" L{f(x0 + w * (i + 0.5) / n)} {f(y0 + (h if i % 2 == 0 else -h))}" for i in range(n)) + f" L{x0 + w} {y0}"
    return f'<path d="{d}" class="as-svg__ink" stroke-width="2.5"/>'
VIS[L] = {
 "c1": svg("El refrigerador saca el calor de adentro y lo empuja hacia la cocina",
   BG + A + fridge(40, 26) + text(85, 120, "adentro", 15) +
   shape("M140 92 L220 92 L220 80 L248 100 L220 120 L220 108 L140 108 Z", "as-svg__fill") +
   text(190, 66, "calor", 17) + text(270, 150, "cocina", 17) + text(200, 180, "no fabrica frío", 15)),
 "c2": svg("Un líquido que se evapora toma calor de lo que lo rodea y lo enfría",
   BG + A + '<ellipse cx="160" cy="150" rx="80" ry="16" class="as-svg__cool"/><ellipse cx="160" cy="150" rx="80" ry="16" class="as-svg__ink"/>' +
   wavy(130, 130, 130, 70, 3, 5) + wavy(160, 130, 160, 60, 3, 5) + wavy(190, 130, 190, 70, 3, 5) +
   arrow(L, 40, 110, 96, 140, 2) + arrow(L, 280, 110, 224, 140, 2) + text(48, 92, "calor", 16) + text(272, 92, "calor", 16) +
   text(160, 40, "se evapora", 17) + text(160, 190, "y enfría lo que lo rodea", 15)),
 "c3": svg("Adentro, en el evaporador, el refrigerante muy frío se evapora y roba calor al aire y a los alimentos",
   BG + A + box(20, 24, 170, 152, "as-svg__soft", 8) + coil(36, 74, 138, 8) + text(105, 50, "evaporador", 15) +
   box(42, 124, 40, 36, "as-svg__warm", 4) + box(98, 130, 48, 30, "as-svg__warm", 4) +
   arrow(L, 62, 120, 62, 90, 2) + arrow(L, 122, 126, 122, 90, 2) +
   text(254, 60, "refrigerante", 15) + text(254, 78, "se evapora", 15) + text(254, 130, "roba calor a", 15) + text(254, 148, "los alimentos", 15)),
 "c5": svg("En el condensador, afuera del compartimiento, el calor sale a la cocina y el refrigerante vuelve a ser líquido",
   BG + A + fridge(20, 26) + box(130, 40, 70, 120, "as-svg__warm", 6) + coil(140, 60, 50, 6, 8) + coil(140, 100, 50, 6, 8) + coil(140, 140, 50, 6, 8) +
   text(165, 186, "condensador", 15) + arrow(L, 208, 66, 250, 66, 2) + text(270, 96, "calor", 16) + text(270, 114, "a la cocina", 15) +
   text(270, 150, "gas →", 15) + text(270, 168, "líquido", 15)),
 "c7": svg("El calor que se siente cerca del refrigerador es el calor sacado de los alimentos más la energía del compresor",
   BG + fridge(30, 26) + wavy(140, 150, 140, 40, 3, 5) + wavy(162, 150, 162, 50, 3, 5) +
   box(190, 40, 116, 48, "as-svg__warm", 6) + text(248, 60, "calor de los", 15) + text(248, 78, "alimentos", 15) +
   text(248, 112, "+", 18) + box(190, 124, 116, 48, "as-svg__fill", 6) + text(248, 144, "energía del", 15) + text(248, 162, "compresor", 15)),
 "c8": svg("Hasta comienzos del siglo veinte, el hielo almacenado era la principal forma de refrigerar; griegos y romanos usaban hielo traído de las montañas",
   BG + A + shape("M20 150 L80 60 L110 100 L130 76 L190 150 Z", "as-svg__soft") + shape("M68 78 L80 60 L92 78 Z", "as-svg__cool") +
   arrow(L, 170, 120, 222, 120, 2) + box(232, 96, 56, 48, "as-svg__cool", 4) + text(260, 170, "hielo", 16) +
   text(104, 178, "montañas", 15) + text(214, 44, "griegos y romanos", 15) + text(214, 70, "hasta inicios del s. XX", 15)),
}
LOTE.append(lesson(L, "Tecnología", "tecnologia",
  "¿Cómo funciona un refrigerador?", "No fabrica frío: saca el calor de adentro y lo lleva afuera.",
  [card("c1", "portada", titulo="¿Cómo funciona un refrigerador?", texto="Un refrigerador no fabrica frío. Lo que hace es sacar el calor de adentro y empujarlo hacia la cocina. ¿Cómo?", fuentes=["psu-refri"]),
   card("c2", "idea", titulo="Evaporarse enfría", texto="Cuando un líquido se evapora rápido, toma energía de lo que lo rodea, y eso lo enfría.", fuentes=["brit-refri", "psu-refri"]),
   card("c3", "idea", titulo="Adentro: el evaporador", texto="Por unos tubos dentro del refrigerador, el evaporador, pasa un líquido muy frío: el refrigerante. Ahí se evapora y le roba calor al aire y a los alimentos.", fuentes=["psu-refri"]),
   card("c4", "pregunta", pregunta="Después, el refrigerante en forma de gas llega al compresor. ¿Qué hace el compresor?", correctaId="a", opciones=[
     ("a", "Lo aprieta y sube mucho su presión y su temperatura", "¡Exacto! Así el gas queda más caliente que la cocina."),
     ("b", "Lo convierte en hielo", "No: el compresor aprieta el gas y sube mucho su presión y su temperatura."),
     ("c", "Lo enfría", "Al revés: el compresor aprieta el gas y lo calienta.")], fuentes=["psu-refri"]),
   card("c5", "idea", titulo="Afuera: el condensador", texto="El gas caliente pasa por otros tubos, fuera del compartimiento. El calor sale hacia la cocina y el refrigerante vuelve a ser líquido, listo para repetir el ciclo.", fuentes=["psu-refri"]),
   card("c6", "pregunta", pregunta="El líquido pasa por un tubo angosto y llega a una zona de baja presión. ¿Qué le pasa?", correctaId="b", opciones=[
     ("a", "Se calienta", "No: al expandirse de golpe, su temperatura baja."),
     ("b", "Se expande de golpe y su temperatura baja", "¡Así es! Así vuelve frío al evaporador y el ciclo sigue."),
     ("c", "Se convierte en sólido", "No: al expandirse de golpe, su temperatura baja y vuelve al evaporador.")], fuentes=["psu-refri", "brit-refri"]),
   card("c7", "revelar", titulo="Calor cerca del refrigerador", texto="¿De dónde viene el calor que a veces se siente cerca del refrigerador?",
        revelado="Es el calor que se sacó de tus alimentos, más la energía que usa el compresor.", fuentes=["psu-refri"]),
   card("c8", "dato", texto="Hasta comienzos del siglo XX, el hielo almacenado era la principal forma de refrigerar. Los griegos y los romanos enfriaban su comida con hielo traído de las montañas.", fuentes=["brit-refri"])],
  ("El refrigerador", ["No fabrica frío: saca el calor de adentro y lo lleva a la cocina.",
                       "Adentro, el refrigerante se evapora y le roba calor a los alimentos.",
                       "El compresor lo calienta y, afuera, el refrigerante suelta ese calor y vuelve a ser líquido."]),
  [src("psu-refri", "Penn State University (curso EGEE 102)", "6.4 Refrigerators", "https://courses.ems.psu.edu/egee102/node/2402", "Texto y transcripción de la animación",
       ["Su trabajo es extraer energía térmica del interior frío y empujarla hacia la cocina, más cálida: mueve el calor de adentro hacia afuera", "La evaporación requiere energía; el refrigerante roba esa energía como calor del aire y de los alimentos dentro del refrigerador", "El refrigerante frío y de baja presión fluye por los tubos del evaporador y se evapora (pasa de líquido a gas)", "El compresor aprieta el gas refrigerante, aumentando mucho su presión y su temperatura", "El calor sale de los tubos hacia la habitación y el refrigerante se condensa de nuevo en líquido, listo para repetir el ciclo", "El líquido refrigerante a alta presión pasa por un tubo angosto (capilar) y se expande de golpe en una zona de baja presión; cuando un fluido se expande rápido, su temperatura baja", "El calor que a veces se siente cerca del refrigerador es el calor sacado de los alimentos más la energía usada por el compresor"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c7"], HOY),
   src("brit-refri", "Encyclopaedia Britannica", "Refrigeration", "https://www.britannica.com/technology/refrigeration", "Introducción e historia",
       ["Si un líquido se vaporiza rápidamente, se expande con rapidez; gran parte de esa energía se toma del entorno inmediato del vapor, que por lo tanto se enfría", "El vapor enfriado pasa por una válvula de expansión a una zona de presión mucho menor", "El hielo almacenado fue el principal medio de refrigeración hasta comienzos del siglo XX", "Pueblos antiguos, entre ellos griegos y romanos, enfriaban su comida con hielo transportado desde las montañas"],
       ["c2", "c6", "c8"], HOY)]))

# =================================================================== 21-12 eclipse-sol (astronomía)
L = "eclipse-sol"; A = arrow_def(L)
def sun(x, y, r, rays=True):
    out = ""
    if rays:
        out += "".join(line(x + (r + 6) * math.cos(i * math.pi / 6), y + (r + 6) * math.sin(i * math.pi / 6), x + (r + 16) * math.cos(i * math.pi / 6), y + (r + 16) * math.sin(i * math.pi / 6), 'stroke-width="2"') for i in range(12))
    return out + disc(x, y, r, "as-svg__sun")
def moon_d(x, y, r):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" class="as-svg__label"/>'
VIS[L] = {
 "c1": svg("En pleno día, la Luna pasa por delante del Sol y lo tapa",
   BG + sun(110, 96, 56) + moon_d(134, 90, 52) + text(250, 80, "en pleno día", 16) + text(250, 120, "la Luna", 16) + text(250, 140, "tapa el Sol", 16)),
 "c2": svg("La Luna pasa entre el Sol y la Tierra, tapa la luz del Sol y proyecta su sombra sobre la Tierra",
   BG + sun(44, 100, 30, False) + text(44, 160, "Sol", 16) +
   f'<polygon points="168,92 168,108 262,101 262,99" class="as-svg__label"/>' + disc(168, 100, 9, "as-svg__soft") + text(168, 136, "Luna", 16) +
   disc(272, 100, 28, "as-svg__cool") + text(272, 160, "Tierra", 16) + dash(80, 100, 156, 100, 1.5) + text(220, 60, "sombra", 16) +
   line(220, 66, 220, 94)),
 "c3": svg("Tres tipos de eclipse de Sol: total, cuando la Luna lo cubre entero; anular, cuando queda un anillo; parcial, cuando tapa solo una parte",
   BG + disc(60, 80, 30, "as-svg__sun") + moon_d(60, 80, 31) + text(60, 140, "total", 16) +
   disc(160, 80, 30, "as-svg__sun") + moon_d(160, 80, 24) + text(160, 140, "anular", 16) +
   disc(260, 80, 30, "as-svg__sun") + moon_d(278, 70, 30) + text(260, 140, "parcial", 16) +
   text(160, 180, "anillo: Luna más lejos", 15)),
 "c5": svg("El Sol es unas 400 veces más grande que la Luna, pero también está unas 400 veces más lejos",
   BG + A + '<path d="M320 0 A120 120 0 0 0 320 200" class="as-svg__sun"/><path d="M320 0 A120 120 0 0 0 320 200" class="as-svg__ink"/>' +
   disc(40, 100, 8, "as-svg__soft") + text(40, 132, "Luna", 15) + dash(52, 100, 190, 100, 1.5) +
   text(270, 104, "Sol", 17) + text(118, 60, "400 veces", 16) + text(118, 78, "más grande", 15) +
   text(118, 148, "y 400 veces", 16) + text(118, 166, "más lejos", 15)),
 "c7": svg("Nunca mirar el Sol directamente; usar lentes para eclipses, que no son lentes de sol comunes",
   BG + sun(56, 70, 24) + shape("M120 70 Q150 44 180 70 Q150 96 120 70 Z", "as-svg__soft") + disc(150, 70, 9, "as-svg__label") + cross(150, 70, 30) +
   text(150, 130, "nunca directo", 16) +
   box(214, 56, 36, 24, "as-svg__label", 6) + box(260, 56, 36, 24, "as-svg__label", 6) + line(250, 66, 260, 66, 'stroke-width="2"') +
   text(255, 116, "lentes para", 15) + text(255, 134, "eclipses", 15) + text(160, 180, "no sirven los lentes de sol", 15)),
 "c8": svg("En un eclipse total el cielo se oscurece como al amanecer o al anochecer y se ve la corona, la atmósfera exterior del Sol",
   BG + "".join(f'<line x1="{f(100 + 40 * math.cos(i * math.pi / 8))}" y1="{f(100 + 40 * math.sin(i * math.pi / 8))}" x2="{f(100 + (60 + (i % 2) * 14) * math.cos(i * math.pi / 8))}" y2="{f(100 + (60 + (i % 2) * 14) * math.sin(i * math.pi / 8))}" class="as-svg__warmline"/>' for i in range(16)) +
   moon_d(100, 100, 40) + text(244, 60, "corona", 17) + line(206, 64, 168, 80) +
   text(244, 120, "cielo oscuro", 16) + text(244, 140, "como al amanecer", 15) + text(244, 158, "o al anochecer", 15)),
}
LOTE.append(lesson(L, "Astronomía", "astronomia",
  "¿Qué es un eclipse de Sol?", "La Luna se cruza entre el Sol y la Tierra y tapa su luz.",
  [card("c1", "portada", titulo="¿Qué es un eclipse de Sol?", texto="A veces, en pleno día, la Luna pasa por delante del Sol y lo tapa. ¿Qué está pasando?", fuentes=["nasa-tipos"]),
   card("c2", "idea", titulo="La Luna se cruza", texto="Un eclipse de Sol ocurre cuando la Luna pasa entre el Sol y la Tierra. Tapa la luz del Sol, del todo o en parte, y proyecta su sombra sobre la Tierra.", fuentes=["nasa-tipos", "nasa-geo"]),
   card("c3", "idea", titulo="Total, anular o parcial", texto="En un eclipse total, la Luna cubre el Sol entero. En uno anular, la Luna está más lejos y queda un anillo de Sol. En uno parcial, tapa solo una parte.", fuentes=["nasa-tipos", "nasa-faq"]),
   card("c4", "pregunta", pregunta="La Luna da una vuelta a la Tierra cada mes. ¿Por qué no hay un eclipse de Sol cada mes?", correctaId="a", opciones=[
     ("a", "Porque la órbita de la Luna está inclinada, unos cinco grados", "¡Exacto! Por esa inclinación, casi siempre su sombra no cae sobre la Tierra."),
     ("b", "Porque la Luna se apaga algunos meses", "No: la Luna no tiene luz propia. Es porque su órbita está inclinada unos cinco grados."),
     ("c", "Porque el Sol se esconde", "No: es porque la órbita de la Luna está inclinada unos cinco grados.")], fuentes=["nasa-geo"]),
   card("c5", "idea", titulo="Una gran coincidencia", texto="El Sol es unas 400 veces más grande que la Luna, pero también está unas 400 veces más lejos. Por eso la Luna puede tapar el Sol completo.", fuentes=["nasa-geo"]),
   card("c6", "pregunta", pregunta="¿Cuánto dura la fase total de un eclipse de Sol?", correctaId="b", opciones=[
     ("a", "Varias horas", "No: es mucho más breve, de 10 segundos a unos 7,5 minutos."),
     ("b", "De 10 segundos a unos 7,5 minutos", "¡Así es! Es un momento muy breve."),
     ("c", "Un día entero", "No: dura de 10 segundos a unos 7,5 minutos.")], fuentes=["nasa-faq"]),
   card("c7", "revelar", titulo="¿Se puede mirar?", texto="¿Cómo se mira un eclipse de Sol?",
        revelado="Nunca mires el Sol directamente: puede dañar tus ojos para siempre. Se usan lentes para eclipses, que no son lentes de sol comunes. Solo en los breves momentos en que la Luna tapa el Sol entero se pueden quitar.", fuentes=["nasa-que", "nasa-tipos"]),
   card("c8", "dato", texto="Durante un eclipse total, el cielo se oscurece como al amanecer o al anochecer, y se ve la corona: la atmósfera exterior del Sol.", fuentes=["nasa-tipos"])],
  ("El eclipse de Sol", ["Ocurre cuando la Luna pasa entre el Sol y la Tierra y tapa su luz.",
                         "Puede ser total, anular o parcial; la fase total dura pocos minutos.",
                         "Nunca hay que mirar el Sol directamente: se usan lentes para eclipses."]),
  [src("nasa-tipos", "NASA Science", "Types of Solar Eclipses", "https://science.nasa.gov/eclipses/types/", "Texto completo",
       ["Un eclipse solar ocurre cuando la Luna pasa entre el Sol y la Tierra, proyectando una sombra sobre la Tierra que bloquea total o parcialmente la luz del Sol en algunas zonas", "Total: la Luna bloquea completamente la cara del Sol; el cielo se oscurece como al amanecer o al anochecer y se puede ver la corona, la atmósfera exterior del Sol", "Anular: la Luna está en su punto más lejano de la Tierra o cerca de él", "Parcial: el Sol, la Luna y la Tierra no están perfectamente alineados", "Se deben usar lentes para eclipses, que no son lo mismo que lentes de sol comunes; solo durante el breve momento en que la Luna bloquea completamente el Sol se pueden quitar"],
       ["c1", "c2", "c3", "c7", "c8"], HOY),
   src("nasa-faq", "NASA Science", "Eclipse FAQ", "https://science.nasa.gov/eclipses/faq", "Preguntas frecuentes",
       ["Un eclipse anular ocurre cuando la Luna bloquea todo el Sol excepto un pequeño anillo alrededor del borde", "Cuando la Luna bloquea solo parte del Sol, se llama eclipse parcial", "Los eclipses solares totales duran entre 10 segundos y unos 7,5 minutos"],
       ["c3", "c6"], HOY),
   src("nasa-geo", "NASA Science", "Eclipse Geometry", "https://science.nasa.gov/eclipses/geometry", "Texto completo",
       ["Un eclipse solar ocurre cuando la Luna pasa entre el Sol y la Tierra, bloqueando al menos parte del Sol y proyectando una sombra sobre la Tierra", "La órbita de la Luna alrededor de la Tierra está inclinada unos cinco grados, lo que cambia dónde cae su sombra", "Aunque el Sol es unas 400 veces más grande que la Luna, también está unas 400 veces más lejos"],
       ["c2", "c4", "c5"], HOY),
   src("nasa-que", "NASA", "What Is an Eclipse?", "https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-an-eclipse/", "Sección sobre eclipses de Sol",
       ["Nunca mires directamente el Sol: hacerlo puede dañar tus ojos de forma permanente"],
       ["c7"], HOY)]))

# =================================================================== 22-12 seguro-funciona (economía)
L = "seguro-funciona"; A = arrow_def(L)
def coins(x, y, n=3):
    return "".join(f'<ellipse cx="{x}" cy="{y - i * 8}" rx="18" ry="6" class="as-svg__sun"/><ellipse cx="{x}" cy="{y - i * 8}" rx="18" ry="6" class="as-svg__ink"/>' for i in range(n))
def building(x, y, w=80, h=90):
    return shape(f"M{x - 6} {y} L{x + w / 2} {y - 26} L{x + w + 6} {y} Z", "as-svg__fill") + box(x, y, w, h, "as-svg__warm", 2) + "".join(line(x + 14 + i * 26, y + 12, x + 14 + i * 26, y + h - 8, 'stroke-width="3"') for i in range(3))
VIS[L] = {
 "c1": svg("Si ocurre un siniestro cubierto por la póliza, la compañía paga una indemnización",
   BG + A + doc(30, 40, 80, 110) + text(70, 172, "póliza", 15) +
   arrow(L, 124, 96, 186, 96, 2) + text(155, 80, "siniestro", 15) + text(155, 120, "cubierto", 15) +
   coins(244, 120, 4) + text(250, 160, "indemnización", 15)),
 "c2": svg("La póliza es el contrato del seguro, con los derechos y obligaciones de cada parte",
   BG + doc(110, 20, 100, 160, "as-svg__soft", 0) + text(160, 50, "póliza", 17) + line(160, 64, 160, 168) +
   text(135, 84, "dere-", 15) + text(135, 102, "chos", 15) + text(185, 84, "obliga-", 15) + text(185, 102, "ciones", 15) +
   text(56, 100, "contrato", 16) + text(264, 100, "cada parte", 16)),
 "c3": svg("El asegurado paga la prima a la compañía en la forma y plazo convenidos",
   BG + A + disc(60, 70, 20, "as-svg__soft") + shape("M30 150 Q30 100 60 100 Q90 100 90 150 Z", "as-svg__soft") + text(60, 176, "asegurado", 15) +
   coins(150, 104, 3) + arrow(L, 112, 90, 188, 90, 2) + text(150, 60, "prima", 17) +
   building(220, 80) + text(260, 192, "compañía", 15) + text(150, 140, "en plazo", 15)),
 "c5": svg("Con un deducible de 5 UF y daños por 60 UF, el asegurado paga 5 UF y la compañía paga los 55 UF que exceden",
   BG + text(160, 40, "daños: 60 UF", 17) + box(20, 60, 36, 50, "as-svg__fill", 4) + box(56, 60, 244, 50, "as-svg__warm", 4) +
   text(38, 132, "5 UF", 15) + text(38, 150, "deducible", 15) + text(178, 92, "55 UF", 17) +
   text(178, 150, "la compañía paga", 15) + text(178, 168, "lo que excede", 15)),
 "c7": svg("Al contratar hay que declarar sinceramente los riesgos; no cumplir puede significar el rechazo del pago o el término del contrato",
   BG + doc(40, 30, 90, 130) + check(85, 140, 12) + text(85, 186, "declarar", 15) +
   text(236, 70, "con sinceridad", 16) + text(236, 120, "si no: rechazo", 15) + text(236, 138, "del pago o término", 15) + text(236, 156, "del contrato", 15)),
 "c8": svg("La CMF puede actuar como árbitro en reclamos de hasta 120 UF, o 500 UF en seguros obligatorios",
   BG + line(110, 40, 110, 150, 'stroke-width="3"') + line(50, 60, 170, 60, 'stroke-width="3"') +
   f'<path d="M30 100 L50 60 L70 100 Z" class="as-svg__ink"/><path d="M150 100 L170 60 L190 100 Z" class="as-svg__ink"/>' +
   '<path d="M28 100 Q50 116 72 100 Z" class="as-svg__fill"/><path d="M148 100 Q170 116 192 100 Z" class="as-svg__fill"/>' +
   box(80, 150, 60, 14, "as-svg__warm", 3) + text(110, 30, "árbitro: CMF", 16) +
   text(256, 90, "hasta 120 UF", 16) + text(256, 130, "500 UF en", 15) + text(256, 148, "obligatorios", 15)),
}
LOTE.append(lesson(L, "Economía cotidiana", "economia",
  "¿Cómo funciona un seguro?", "Pagas una prima y, si ocurre algo cubierto, la compañía te indemniza.",
  [card("c1", "portada", titulo="¿Cómo funciona un seguro?", texto="Si ocurre un siniestro cubierto por la póliza, la compañía de seguros paga una indemnización. ¿Qué significan esas palabras?", fuentes=["cmf-deberes"]),
   card("c2", "idea", titulo="La póliza", texto="La póliza es el contrato del seguro. Contiene los derechos y las obligaciones de cada una de las partes.", fuentes=["cmf-poliza"]),
   card("c3", "idea", titulo="La prima", texto="La prima es lo que el asegurado paga a la compañía, en la forma y plazo convenidos. Si no la paga, la aseguradora puede quedar liberada de indemnizar.", fuentes=["cmf-deberes"]),
   card("c4", "pregunta", pregunta="Si ocurre un siniestro, ¿qué debe hacer el asegurado?", correctaId="a", opciones=[
     ("a", "Denunciarlo a la aseguradora, dentro del plazo de la póliza", "¡Exacto! Debe informar el siniestro, sus causas y consecuencias, en el plazo previsto."),
     ("b", "Esperar a que la compañía se entere sola", "No: el asegurado debe denunciar el siniestro a la aseguradora, en el plazo de la póliza."),
     ("c", "Nada: la indemnización llega sola", "No: debe denunciar el siniestro a la aseguradora, en el plazo de la póliza.")], fuentes=["cmf-deberes"]),
   card("c5", "idea", titulo="El deducible", texto="El deducible es una cantidad o porcentaje fijado en la póliza que corre siempre por cuenta del asegurado. La compañía indemniza solo lo que exceda ese monto.", fuentes=["cmf-deducible"]),
   card("c6", "pregunta", pregunta="Un seguro de auto tiene un deducible de 5 UF. La reparación cuesta 60 UF. ¿Cuánto paga la compañía?", correctaId="c", opciones=[
     ("a", "60 UF", "No: los primeros 5 UF son el deducible y los paga el asegurado. La compañía paga 55 UF."),
     ("b", "5 UF", "No: 5 UF es el deducible, que paga el asegurado. La compañía paga el resto: 55 UF."),
     ("c", "55 UF", "¡Así es! La compañía solo indemniza la parte que excede el deducible: 60 − 5 = 55 UF.")], fuentes=["cmf-vehiculo"]),
   card("c7", "revelar", titulo="Decir la verdad", texto="¿Importa lo que se declara al contratar un seguro?",
        revelado="Sí. Hay que declarar sinceramente los riesgos que se quieren asegurar. No cumplir los deberes del asegurado podría significar el rechazo del pago o el término anticipado del contrato.", fuentes=["cmf-deberes"]),
   card("c8", "dato", texto="Ante un reclamo con una aseguradora, la CMF puede actuar como árbitro si el monto no supera 120 UF, o 500 UF en los seguros obligatorios.", fuentes=["cmf-deberes"])],
  ("El seguro", ["La póliza es el contrato: ahí están los derechos y obligaciones de cada parte.",
                 "El asegurado paga la prima; si ocurre un siniestro cubierto, recibe una indemnización.",
                 "El deducible siempre lo paga el asegurado: la compañía cubre lo que lo excede."]),
  [src("cmf-poliza", "Comisión para el Mercado Financiero (CMF Educa)", "Partes de una póliza de seguro", "https://www.cmfchile.cl/educa/600/w3-article-1100.html", "Texto completo",
       ["La póliza es el contrato del seguro, que contiene los derechos y obligaciones de cada una de las partes"],
       ["c2"], HOY),
   src("cmf-deberes", "Comisión para el Mercado Financiero (CMF Educa)", "Deberes y derechos de los asegurados", "https://www.cmfchile.cl/educa/621/w3-article-1099.html", "Derechos y deberes del asegurado",
       ["Derecho al pago de la indemnización en caso de ocurrir un siniestro que se encuentre cubierto por la póliza", "Deber de pagar la prima del seguro en la forma y plazo convenido con la compañía; su incumplimiento puede liberar a la aseguradora de su obligación de indemnizar el siniestro", "Deber de informar o declarar sinceramente los riesgos que desea asegurar", "Deber de informar o denunciar el siniestro, indicando sus causas y consecuencias, en la aseguradora y en el plazo previsto en la póliza", "El incumplimiento podría significar el rechazo del pago de la indemnización o el término anticipado del contrato de seguro", "La CMF puede actuar como árbitro cuando el monto reclamado no sea superior a 120 UF, o 500 UF para los seguros obligatorios"],
       ["c1", "c3", "c4", "c7", "c8"], HOY),
   src("cmf-deducible", "Comisión para el Mercado Financiero (CMF Educa)", "¿Qué es el deducible en una póliza?", "https://www.cmfchile.cl/educa/621/w3-article-953.html", "Respuesta",
       ["El deducible es una cantidad o porcentaje establecido en la póliza que corre siempre por cuenta del asegurado; el asegurador indemniza solo la cifra o porcentaje que exceda ese monto"],
       ["c5"], HOY),
   src("cmf-vehiculo", "Comisión para el Mercado Financiero (CMF Educa)", "¿En qué consiste el deducible, en el seguro de vehículos motorizados?", "https://www.cmfchile.cl/educa/621/w3-article-78822.html", "Respuesta",
       ["Si la póliza contempla un deducible de 5 UF, la compañía solo indemniza la parte de los daños que excede esa cifra; si la reparación asciende a 60 UF, la compañía paga 55 UF"],
       ["c6"], HOY)]))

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
    for lid, rev, sha in write("lote10", LOTE):
        print(f"{lid} r{rev}  {sha[:12]}")
