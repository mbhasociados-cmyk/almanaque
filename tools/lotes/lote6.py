# Lote 6 (opción A, 11-11-2026): 7 lecciones nuevas en tarjetas (esquema 2.0), del 18-11 al 24-11-2026.
# Producidas por Claude bajo la delegación de Max del 20-10-2026. Fuentes abiertas y comprobadas el 11-11-2026.
# Cada ilustración muestra solo lo que dice el texto de su tarjeta.
# Salida: borradores/lote6/
import os, sys, math
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "visuales"))
from almanaque_lib import card, src, lesson, write, validate_visuals
from svgkit import svg, BG, arrow_def, arrow, text, waves, f

HOY = "2026-11-11"
LOTE = []
VIS = {}

def box(x, y, w, h, cls="as-svg__warm", rx=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="as-svg__ink"/>'

def shape(d, cls):
    return f'<path d="{d}" class="{cls}"/><path d="{d}" class="as-svg__ink"/>'

def dots(pts, r=3, cls="as-svg__fill"):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/>' for x, y in pts)

def disc(x, y, r, cls):
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/><circle cx="{x}" cy="{y}" r="{r}" class="as-svg__ink"/>'

def line(x1, y1, x2, y2, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="as-svg__ink" {extra}/>'

def page(x, y, w=90, h=120, cls="as-svg__warm"):
    return box(x, y, w, h, cls, 4)

def lines(x, y, w, n, gap=12, last=0.6):
    out = ""
    for i in range(n):
        ww = w * (last if i == n - 1 else 1)
        out += line(x, y + i * gap, x + ww, y + i * gap)
    return out

def mountain(x0, x1, top_x, top_y, base=200, cls="as-svg__warm"):
    return shape(f"M{x0} {base} L{top_x} {top_y} L{x1} {base} Z", cls)

def pot(x, y, w=60, h=40, cls="as-svg__cool"):
    """Olla con agua; (x, y) = esquina superior izquierda."""
    return (box(x, y, w, h, "as-svg__soft", 4) + f'<rect x="{x + 3}" y="{y + 10}" width="{w - 6}" height="{h - 13}" rx="3" class="{cls}"/>' +
            line(x - 8, y + 6, x, y + 6) + line(x + w, y + 6, x + w + 8, y + 6))

def bubbles(x, y):
    return "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" class="as-svg__ink"/>' for dx, dy, r in ((0, 0, 4), (12, -10, 3), (22, 2, 4), (34, -8, 3)))

# =================================================================== 18-11 documento-claro (literatura)
L = "documento-claro"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Dos documentos: uno se entiende a la primera y el otro no",
   BG + page(40, 30, 100, 124) + lines(52, 46, 76, 9, 11, 0.7) +
   page(180, 30, 100, 124, "as-svg__soft") + box(192, 42, 76, 16, "as-svg__fill", 3) + lines(192, 74, 70, 3, 12, 0.6) + lines(192, 118, 56, 2, 12, 0.5) +
   text(90, 176, "no se entiende", 15) + text(230, 176, "se entiende", 15) + text(160, 196, "¿qué los diferencia?", 15)),
 "c2": svg("Una frase larga se divide en tres frases cortas, cada una con una sola idea",
   BG + A + box(30, 30, 260, 26, "as-svg__warm", 4) + text(160, 49, "frase larga, llena de excepciones", 15) +
   arrow(L, 160, 62, 160, 92, 3) +
   box(24, 100, 82, 26, "as-svg__fill", 4) + box(119, 100, 82, 26, "as-svg__fill", 4) + box(214, 100, 82, 26, "as-svg__fill", 4) +
   text(65, 119, "1 idea", 15) + text(160, 119, "1 idea", 15) + text(255, 119, "1 idea", 15) +
   text(160, 170, "una idea en cada oración", 17)),
 "c4": svg("Un documento con el mensaje más importante destacado al comienzo",
   BG + A + page(110, 26, 110, 150, "as-svg__soft") + box(120, 38, 90, 22, "as-svg__fill", 3) + lines(122, 78, 84, 7, 12, 0.6) +
   arrow(L, 72, 50, 112, 50, 3) + text(60, 40, "lo más", 16) + text(60, 76, "importante", 16) +
   text(266, 98, "al", 16) + text(266, 118, "comienzo", 16) + text(160, 194, "mucha gente no lee hasta el final", 15)),
 "c5": svg("Un documento con título corto, una lista de puntos y una lista numerada de pasos",
   BG + page(90, 20, 140, 164, "as-svg__soft") + box(102, 32, 116, 18, "as-svg__fill", 3) +
   dots([(108, 70), (108, 86), (108, 102)], 3, "as-svg__label") + lines(118, 70, 90, 3, 16, 0.7) +
   text(110, 136, "1", 15) + text(110, 156, "2", 15) + text(110, 176, "3", 15) + lines(122, 131, 80, 3, 20, 0.8) +
   text(46, 46, "título", 16) + text(46, 90, "lista", 16) + text(274, 156, "pasos", 16) + text(274, 176, "en orden", 15)),
 "c7": svg("Un párrafo de tres a ocho oraciones y no más de 150 palabras; nunca más de 250",
   BG + box(40, 30, 150, 110, "as-svg__warm", 6) + lines(52, 50, 126, 7, 13, 0.5) +
   text(254, 56, "máximo", 16) + text(254, 78, "150 palabras", 16) + text(254, 112, "3 a 8", 16) + text(254, 132, "oraciones", 16) +
   text(160, 178, "nunca más de 250", 17)),
 "c8": svg("Una página llena de texto junto a otra con párrafos cortos y espacios en blanco",
   BG + page(40, 24, 100, 140) + lines(52, 40, 76, 10, 11.5, 1) +
   page(180, 24, 100, 140, "as-svg__soft") + lines(192, 40, 76, 3, 11, 0.6) + lines(192, 90, 76, 2, 11, 0.5) + lines(192, 130, 76, 2, 11, 0.7) +
   text(230, 82, "espacio", 15, muted=False) + text(90, 186, "todo junto", 15) + text(230, 186, "más amable", 15)),
}
LOTE.append(lesson(L, "Lenguaje y escritura", "literatura",
  "¿Qué hace que un documento sea fácil de leer?", "Frases cortas, lo importante primero y palabras de todos los días.",
  [card("c1", "portada", titulo="¿Qué hace que un documento sea fácil de leer?", texto="Un contrato, una carta del banco, un instructivo: algunos se entienden a la primera y otros no. ¿Qué los diferencia?", fuentes=["dg-lenguaje-claro"]),
   card("c2", "idea", titulo="Una idea por oración", texto="Las guías de lenguaje claro recomiendan expresar una sola idea en cada oración. Las frases largas, llenas de excepciones, hacen perder el punto principal.", fuentes=["dg-claro-corto"]),
   card("c3", "pregunta", pregunta="Según el manual de estilo del gobierno de Australia, ¿cuántas palabras debería tener una oración, en promedio?", correctaId="a", opciones=[
     ("a", "Unas 15", "¡Exacto! Y recomienda que ninguna pase de 25 palabras."),
     ("b", "Unas 40", "No: recomienda un promedio de 15 y un máximo de 25."),
     ("c", "No importa el largo", "Sí importa: recomienda un promedio de 15 palabras y un máximo de 25.")], fuentes=["au-estilo"]),
   card("c4", "idea", titulo="Lo importante, primero", texto="Mucha gente no lee hasta el final. Por eso conviene poner el mensaje más importante al comienzo.", fuentes=["au-estilo"]),
   card("c5", "idea", titulo="Títulos y listas", texto="Los títulos cortos y claros y las listas ayudan a recorrer el texto con la vista. Las listas numeradas sirven para mostrar pasos en orden.", fuentes=["au-estilo"]),
   card("c6", "pregunta", pregunta="¿Qué tipo de palabras recomiendan las guías de lenguaje claro?", correctaId="b", opciones=[
     ("a", "Palabras técnicas, para sonar más serio", "No: recomiendan evitar la jerga y elegir alternativas más simples."),
     ("b", "Palabras cotidianas, que la mayoría entiende", "¡Así es! Y evitar la jerga cuando hay una palabra más simple."),
     ("c", "Muchas siglas, para ahorrar espacio", "No: lo que buscan es que la mayoría entienda a la primera.")], fuentes=["au-estilo"]),
   card("c7", "revelar", titulo="¿Cuánto debe medir un párrafo?", texto="Un párrafo muy largo cansa antes de empezar. ¿Qué largo recomiendan los expertos?",
        revelado="Según la guía de lenguaje claro del gobierno de Estados Unidos, no más de 150 palabras, en tres a ocho oraciones, y nunca más de 250.", fuentes=["dg-claro-corto"]),
   card("c8", "dato", texto="Los párrafos cortos dejan espacio en blanco en la página, y eso hace que el texto se vea más amable para leer.", fuentes=["dg-claro-corto"])],
  ("Un documento claro", ["Una idea por oración: en promedio, unas 15 palabras.",
                          "Lo más importante va al comienzo, con títulos cortos y listas.",
                          "Palabras cotidianas y párrafos cortos hacen el texto más fácil de leer."]),
  [src("dg-lenguaje-claro", "Digital.gov (gobierno de Estados Unidos)", "Plain language guide series", "https://digital.gov/guides/plain-language", "Presentación de la guía",
       ["El lenguaje claro es contenido claro y fácil de entender", "La Ley de Escritura Clara de 2010 pide escribir para el público específico"],
       ["c1"], HOY),
   src("dg-claro-corto", "Digital.gov (gobierno de Estados Unidos)", "Plain language guide series: Write clear and short", "https://digital.gov/guides/plain-language/writing/clear-short", "Secciones sobre oraciones y párrafos cortos",
       ["Expresar una sola idea en cada oración", "Las oraciones con muchas cláusulas y excepciones confunden y hacen perder el punto principal", "Los expertos recomiendan párrafos de no más de 150 palabras en tres a ocho oraciones; nunca más de 250", "Los párrafos cortos crean espacio en blanco y hacen la escritura más atractiva"],
       ["c2", "c7", "c8"], HOY),
   src("au-estilo", "Gobierno de Australia, Style Manual", "Quick guide: plain language", "https://www.stylemanual.gov.au/style-manual-resources/quick-guides/quick-guide-plain-language", "Guía rápida completa",
       ["Apuntar a un promedio de 15 palabras por oración; no más de 25", "Los usuarios pueden no leer hasta el final: poner el mensaje más importante al comienzo", "Títulos claros y cortos; listas con viñetas para recorrer el contenido; listas numeradas para pasos en orden", "Usar palabras cotidianas que la mayoría entiende y evitar la jerga"],
       ["c3", "c4", "c5", "c6"], HOY)]))

# =================================================================== 19-11 proporciones-perfectas (matemática)
L = "proporciones-perfectas"; A = arrow_def(L)
PHI = (1 + 5 ** 0.5) / 2
def spiral(cx, cy, a=2.2, b=0.22, turns=3.2):
    pts = []
    for i in range(0, int(turns * 60) + 1):
        t = i / 60 * 2 * math.pi
        r = a * math.exp(b * t)
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    return '<path d="M' + " L".join(f(x) + " " + f(y) for x, y in pts) + '" class="as-svg__ink" stroke-width="3"/>'
VIS[L] = {
 "c1": svg("Un rectángulo con un signo de pregunta, rodeado de las palabras templos, pinturas y cuerpo humano",
   BG + box(110, 60, 100, 62, "as-svg__fill", 2) + text(160, 100, "?", 18) +
   text(60, 40, "templos", 16) + text(260, 40, "pinturas", 16) + text(160, 152, "cuerpo humano", 16) +
   text(160, 186, "¿está en todas partes?", 16)),
 "c2": svg("Una línea dividida en una parte mayor y una menor: el todo es a la mayor como la mayor es a la menor, cerca de 1,618",
   BG + line(30, 92, 290, 92, 'stroke-width="4"') + line(30, 80, 30, 104) + line(191, 80, 191, 104) + line(290, 80, 290, 104) +
   '<rect x="30" y="86" width="161" height="12" class="as-svg__fill"/><rect x="191" y="86" width="99" height="12" class="as-svg__warm"/>' +
   text(110, 72, "parte mayor", 16) + text(240, 72, "menor", 16) + text(160, 126, "todo", 16) +
   line(30, 112, 120, 112) + line(200, 112, 290, 112) +
   text(160, 176, "aproximadamente 1,618", 17)),
 "c4": svg("Una recta numérica con 1,5 para la pantalla 3:2, la razón áurea en 1,618 y 1,78 para la pantalla 16:9: cerca, pero distintas",
   BG + line(20, 110, 300, 110, 'stroke-width="2"') +
   "".join(line(x, 102, x, 118) for x in (40, 280)) + text(40, 138, "1,4", 15, muted=True) + text(280, 138, "1,9", 15, muted=True) +
   disc(112, 110, 7, "as-svg__warm") + disc(170.8, 110, 8, "as-svg__fill") + disc(246.7, 110, 7, "as-svg__warm") +
   text(112, 88, "3:2", 16) + text(112, 138, "1,5", 15) + text(171, 70, "razón áurea", 15) + text(171, 88, "1,618", 15) +
   text(247, 88, "16:9", 16) + text(247, 138, "1,78", 15) + text(160, 182, "cerca no es igual", 17)),
 "c5": svg("Tres afirmaciones, Partenón, Mona Lisa y cuerpo humano, revisadas con una lupa: no resistieron la revisión",
   BG + "".join(box(24, 26 + i * 42, 150, 32, "as-svg__warm", 6) + text(99, 48 + i * 42, s, 16) for i, s in enumerate(("Partenón", "Mona Lisa", "cuerpo humano"))) +
   disc(234, 80, 34, "as-svg__soft") + line(258, 104, 290, 136, 'stroke-width="6"') + text(234, 89, "?", 18) +
   text(160, 182, "no resistieron una revisión escéptica", 15)),
 "c7": svg("Una espiral que mantiene su forma al crecer; en general su proporción no es la razón áurea",
   BG + spiral(110, 96) + text(232, 70, "mantiene su forma", 15) + text(232, 90, "al crecer", 15) +
   text(232, 130, "en general, no es", 15) + text(232, 150, "la razón áurea", 15)),
 "c8": svg("La serie 1, 1, 2, 3, 5, 8, 13: 8 dividido por 5 da 1,6 y 13 dividido por 8 da 1,625, cada vez más cerca de la razón áurea",
   BG + "".join(box(18 + i * 41, 28, 36, 32, "as-svg__warm" if i < 5 else "as-svg__fill", 6) + text(36 + i * 41, 50, s, 16) for i, s in enumerate(("1", "1", "2", "3", "5", "8", "13"))) +
   text(160, 100, "8 ÷ 5 = 1,6", 17) + text(160, 126, "13 ÷ 8 = 1,625", 17) +
   text(160, 168, "cada vez más cerca de la", 15) + text(160, 188, "razón áurea, sin llegar a ella", 15)),
}
LOTE.append(lesson(L, "Matemática", "matematica",
  "¿Por qué desconfiar de las \"proporciones perfectas\" en todas partes?", "La razón áurea es un número fascinante, pero no está en todas partes.",
  [card("c1", "portada", titulo="¿Por qué desconfiar de las \"proporciones perfectas\" en todas partes?", texto="Se dice que una proporción especial, la razón áurea, está en templos, pinturas y hasta en el cuerpo humano. ¿Es tan así?", fuentes=["nautilus-mito", "stanford-devlin"]),
   card("c2", "idea", titulo="Un número especial", texto="La razón áurea aparece al dividir una línea de modo que el todo es a la parte mayor como la mayor es a la menor. Vale aproximadamente 1,618.", fuentes=["brit-aurea"]),
   card("c3", "pregunta", pregunta="Los decimales de la razón áurea nunca terminan. ¿Puede un objeto real medir exactamente eso?", correctaId="b", opciones=[
     ("a", "Sí, si está muy bien hecho", "No: como sus decimales nunca terminan, ningún objeto real puede calzar exacto."),
     ("b", "No, solo puede acercarse", "¡Exacto! Igual que con el número pi, solo se puede aproximar."),
     ("c", "Solo si es un objeto de la naturaleza", "No: ningún objeto real, natural o hecho por personas, calza exacto.")], fuentes=["stanford-devlin"]),
   card("c4", "idea", titulo="Cerca no es igual", texto="Una pantalla 3:2 es 1,5 veces más ancha que alta, y una 16:9, cerca de 1,78 veces. Ambas andan cerca de la razón áurea, pero no lo son.", fuentes=["stanford-devlin"]),
   card("c5", "idea", titulo="Afirmaciones que no resistieron", texto="Se ha dicho que la razón áurea está en el Partenón, la Mona Lisa y el cuerpo humano. Según el divulgador Samuel Arbesman, esas afirmaciones no han resistido una revisión escéptica.", fuentes=["nautilus-mito", "stanford-devlin"]),
   card("c6", "pregunta", pregunta="En el siglo XIX, Gustav Fechner intentó mostrar que la gente prefiere los rectángulos áureos. ¿Qué pasó después?", correctaId="c", opciones=[
     ("a", "Se confirmó que todos los preferimos", "No: las investigaciones posteriores no lo confirmaron."),
     ("b", "Se confirmó solo para las pinturas", "No: las investigaciones posteriores no lo confirmaron."),
     ("c", "Las investigaciones posteriores no lo confirmaron", "¡Así es! Esa preferencia no se ha sostenido.")], fuentes=["nautilus-mito"]),
   card("c7", "revelar", titulo="La concha del nautilo", texto="La concha del nautilo crece en espiral y mantiene su forma. ¿Sigue la razón áurea?",
        revelado="En general, no. Es una espiral que conserva sus proporciones al crecer, pero esa proporción, por lo general, no es la razón áurea.", fuentes=["nautilus-mito"]),
   card("c8", "dato", texto="En la serie 1, 1, 2, 3, 5, 8, 13…, cada número es la suma de los dos anteriores. Al dividir uno por el anterior (8 ÷ 5 = 1,6; 13 ÷ 8 = 1,625) se llega cada vez más cerca de la razón áurea, pero nunca exacto.", fuentes=["brit-aurea", "stanford-devlin"])],
  ("Proporciones perfectas", ["La razón áurea vale cerca de 1,618 y sus decimales no terminan: un objeto real solo puede acercarse.",
                              "Muchas afirmaciones sobre templos, pinturas y el cuerpo humano no han resistido una revisión cuidadosa.",
                              "Ni la preferencia por el rectángulo áureo ni la concha del nautilo la confirman."]),
  [src("brit-aurea", "Encyclopaedia Britannica", "Golden ratio", "https://www.britannica.com/topic/golden-ratio", "Definición",
       ["La razón áurea divide una línea de modo que la razón entre el todo y la parte mayor es igual a la razón entre la parte mayor y la menor", "Es aproximadamente 1,618", "Es el límite de los cocientes entre términos consecutivos de la sucesión de Fibonacci", "Cálculos propios: en la sucesión 1, 1, 2, 3, 5, 8, 13 cada término es la suma de los dos anteriores; 8 ÷ 5 = 1,6; 13 ÷ 8 = 1,625"],
       ["c2", "c8"], HOY),
   src("stanford-devlin", "Stanford Graduate School of Education", "Keith Devlin sobre el mito de la razón áurea", "https://ed.stanford.edu/node/4929", "Texto principal",
       ["La razón áurea es un número irracional (1,6180339887…): ningún objeto real puede calzar exacto, solo aproximarse, como ocurre con pi", "Las pantallas 3:2 y 16:9 rondan la razón áurea", "Del Partenón y la Mona Lisa se dice que la incorporan", "Cálculos propios: 3 ÷ 2 = 1,5; 16 ÷ 9 = 1,777…, cerca de 1,78"],
       ["c1", "c3", "c4", "c5", "c8"], HOY),
   src("nautilus-mito", "Nautilus (revista de ciencia), Samuel Arbesman", "Math as Myth", "https://nautil.us/math-as-myth-234301", "Texto principal",
       ["Se afirma que la razón áurea aparece en el cuerpo humano, el Partenón y la Mona Lisa; ninguna de esas afirmaciones ha resistido un examen escéptico", "La concha del nautilo es una espiral logarítmica que mantiene sus proporciones al crecer, pero esa proporción en general no es la razón áurea", "El intento de Gustav Fechner, en el siglo XIX, de mostrar que se prefieren los rectángulos áureos no ha sido confirmado por investigaciones posteriores"],
       ["c1", "c5", "c6", "c7"], HOY)]))

# =================================================================== 20-11 ceramica-diaguita (historia)
L = "ceramica-diaguita"; A = arrow_def(L)
def bowl(x, y, w=150, h=70, cls="as-svg__warm"):
    """Escudilla vista de lado; (x, y) = centro del borde."""
    return shape(f"M{x - w / 2} {y} L{x + w / 2} {y} C{x + w / 2} {y + h * 0.8} {x + w * 0.25} {y + h} {x} {y + h} C{x - w * 0.25} {y + h} {x - w / 2} {y + h * 0.8} {x - w / 2} {y} Z", cls)
def zigzag(x0, x1, y, h=10, step=16, cls="as-svg__ink"):
    d = f"M{x0} {y}"; x = x0; up = True
    while x + step / 2 <= x1:
        x += step / 2; d += f" L{x} {y - h if up else y}"; up = not up
    return f'<path d="{d}" class="{cls}" stroke-width="2.5"/>'
def band(x, y, w):
    tri = "".join(f'<path d="M{x - w / 2 + i * 20} {y + 18} L{x - w / 2 + i * 20 + 10} {y + 4} L{x - w / 2 + i * 20 + 20} {y + 18} Z" class="as-svg__fill"/>' for i in range(int(w / 20)))
    return tri + line(x - w / 2 + 4, y + 2, x + w / 2 - 4, y + 2) + line(x - w / 2 + 8, y + 20, x + w / 2 - 8, y + 20)
VIS[L] = {
 "c1": svg("Una escudilla pintada con figuras geométricas, de la zona entre los ríos Elqui y Choapa",
   BG + bowl(160, 62) + band(160, 70, 120) + zigzag(110, 210, 108) +
   text(160, 40, "¿qué nos cuenta?", 17) + text(160, 172, "entre los ríos Elqui y Choapa", 16)),
 "c2": svg("Una vasija decorada con figuras geométricas simétricas pintadas en negro, rojo y blanco",
   BG + bowl(160, 40, 170, 80) + band(160, 48, 140) + zigzag(100, 220, 92) + line(160, 40, 160, 120, 'stroke-dasharray="4 4"') +
   text(160, 150, "negro, rojo y blanco", 17) + text(160, 174, "figuras geométricas simétricas", 15)),
 "c4": svg("Una línea de tiempo desde el año 900 hasta 1536, dividida en tres fases: I, II y III",
   BG + line(30, 100, 290, 100, 'stroke-width="3"') +
   box(30, 80, 86, 40, "as-svg__soft", 4) + box(116, 80, 98, 40, "as-svg__warm", 4) + box(214, 80, 76, 40, "as-svg__fill", 4) +
   text(73, 106, "I", 18) + text(165, 106, "II", 18) + text(252, 106, "III", 18) +
   text(30, 146, "900", 16) + text(290, 146, "1536", 16) + text(160, 46, "tres fases", 17) +
   text(160, 182, "la fase I, por sus vasijas", 15)),
 "c5": svg("Desde 1470, la cerámica diaguita incorporó formas y dibujos de la cerámica inca",
   BG + A + box(22, 66, 86, 46, "as-svg__fill", 8) + text(65, 95, "Inca", 17) + arrow(L, 116, 89, 160, 89, 3) +
   bowl(236, 70, 120, 60) + band(236, 78, 100) +
   text(160, 36, "desde 1470", 17) + text(160, 168, "formas y dibujos incas", 16) + text(160, 188, "en las vasijas diaguitas", 15)),
 "c7": svg("Tres rostros simples, de ave, de felino y de reptil, como los que aparecen en la cerámica diaguita",
   BG + disc(64, 86, 30, "as-svg__warm") + '<path d="M90 86 L112 92 L90 98 Z" class="as-svg__fill"/>' + dots([(64, 78)], 4, "as-svg__label") +
   shape("M134 104 L134 64 L148 76 L172 76 L186 64 L186 104 C186 124 134 124 134 104 Z", "as-svg__warm") + dots([(150, 92), (170, 92)], 4, "as-svg__label") +
   line(124, 104, 146, 102) + line(174, 102, 196, 104) +
   shape("M216 98 C216 74 290 74 302 92 C290 108 216 116 216 98 Z", "as-svg__warm") + dots([(240, 88)], 4, "as-svg__label") +
   text(64, 150, "ave", 16) + text(160, 150, "felino", 16) + text(258, 150, "reptil", 16) + text(160, 184, "rostros en la greda", 16)),
 "c8": svg("Una vasija con un rostro pintado: los diaguitas se representaron a sí mismos en su cerámica",
   BG + bowl(160, 44, 150, 90) + disc(136, 76, 6, "as-svg__fill") + disc(184, 76, 6, "as-svg__fill") +
   '<path d="M160 82 L160 102" class="as-svg__ink" stroke-width="2.5"/><path d="M144 114 L176 114" class="as-svg__ink" stroke-width="2.5"/>' +
   text(160, 168, "representarse", 17) + text(160, 188, "a sí mismos", 17)),
}
LOTE.append(lesson(L, "Historia", "historia",
  "¿Qué nos puede contar una pieza de cerámica diaguita?", "Colores, formas y rostros que hablan de un pueblo del Norte Chico.",
  [card("c1", "portada", titulo="¿Qué nos puede contar una pieza de cerámica diaguita?", texto="Hace siglos, entre los ríos Elqui y Choapa, los diaguitas hicieron y pintaron vasijas. ¿Qué nos dicen hoy?", fuentes=["mc-diaguita"]),
   card("c2", "idea", titulo="Tres colores", texto="La cerámica diaguita se decoraba con pintura negra, roja y blanca, con figuras geométricas. Seguía patrones de simetría muy elaborados.", fuentes=["mc-diaguita"]),
   card("c3", "pregunta", pregunta="Los diaguitas introdujeron una forma nueva, el jarro pato. ¿Qué tiene de especial?", correctaId="a", opciones=[
     ("a", "Es asimétrico", "¡Exacto! Memoria Chilena lo menciona entre las formas nuevas y asimétricas."),
     ("b", "Es de metal", "No: es una pieza de cerámica."),
     ("c", "No lleva decoración", "No: lo que lo distingue es su forma asimétrica.")], fuentes=["mc-diaguita"]),
   card("c4", "idea", titulo="Una historia en fases", texto="Los arqueólogos dividen la cultura diaguita en tres fases, entre el año 900 y 1536. La primera se reconoce, entre otras cosas, por vasijas parecidas a las de la cultura Las Ánimas.", fuentes=["mc-diaguita"]),
   card("c5", "idea", titulo="La huella del Inca", texto="En la última fase, desde 1470, los diaguitas incorporaron formas y dibujos de la cerámica inca. Sus vasijas muestran ese contacto.", fuentes=["mc-diaguita"]),
   card("c6", "pregunta", pregunta="Una vasija diaguita tiene formas y dibujos incas. ¿Qué nos indica?", correctaId="b", opciones=[
     ("a", "Que es anterior al año 900", "No: la influencia inca corresponde a la última fase, desde 1470."),
     ("b", "Que es de la época de contacto con el Imperio Inca", "¡Así es! Esa influencia marca la última fase, desde 1470."),
     ("c", "Que los diaguitas no pintaban sus vasijas", "No: la cerámica diaguita se pintaba en negro, rojo y blanco.")], fuentes=["mc-diaguita"]),
   card("c7", "revelar", titulo="Rostros en la greda", texto="Además de figuras geométricas, en la cerámica diaguita aparecen rostros. ¿De qué?",
        revelado="De aves, felinos y reptiles, según el Museo Chileno de Arte Precolombino.", fuentes=["precolombino"]),
   card("c8", "dato", texto="Para el Museo Chileno de Arte Precolombino, los diaguitas sintieron la necesidad de representarse a sí mismos en su cerámica.", fuentes=["precolombino"])],
  ("La cerámica diaguita", ["Se pintaba en negro, rojo y blanco, con figuras geométricas y simetrías elaboradas.",
                            "Sus formas y dibujos ayudan a reconocer fases, desde el año 900 hasta 1536.",
                            "Desde 1470 muestra la influencia inca, y en ella aparecen rostros de aves, felinos y reptiles."]),
  [src("mc-diaguita", "Memoria Chilena, Biblioteca Nacional de Chile", "Cultura Diaguita", "https://www.memoriachilena.gob.cl/602/w3-article-93148.html", "Texto principal",
       ["Entre los ríos Elqui y Choapa, el complejo Las Ánimas derivó en la cultura Diaguita", "Diaguita I (900 a 1200 d.C.), relacionada con vasijas cerámicas e inhumaciones similares a las de Las Ánimas; Diaguita II (1200 a 1470); Diaguita III (1470 a 1536), con aculturación al Imperio Inca", "La cerámica fue decorada con pintura negra, roja y blanca y diseños geométricos, con patrones de simetría más complejos que los de Las Ánimas", "Introdujeron formas nuevas, asimétricas, como el jarro pato", "En la fase III incorporaron formas e iconografía cerámica inca"],
       ["c1", "c2", "c3", "c4", "c5", "c6"], HOY),
   src("precolombino", "Museo Chileno de Arte Precolombino", "El arte de ser Diaguita", "https://precolombino.cl/wp/?p=39200", "Títulos de las secciones de la exposición",
       ["Los diaguitas sintieron la necesidad de representarse a sí mismos en la cerámica", "La cerámica diaguita exhibe rostros de aves, felinos y reptiles"],
       ["c7", "c8"], HOY)]))

# =================================================================== 21-11 cinturon-seguridad (física)
L = "cinturon-seguridad"; A = arrow_def(L)
def car(x, y, cls="as-svg__warm"):
    """Auto de perfil; (x, y) = esquina inferior izquierda de la carrocería."""
    return (shape(f"M{x} {y} L{x} {y - 30} L{x + 30} {y - 34} L{x + 50} {y - 76} L{x + 120} {y - 76} L{x + 140} {y - 34} L{x + 170} {y - 26} L{x + 170} {y} Z", cls) +
            disc(x + 34, y, 13, "as-svg__soft") + disc(x + 136, y, 13, "as-svg__soft"))
def seated(x, y, cls="as-svg__soft"):
    """Persona sentada de perfil mirando a la derecha; (x, y) = cadera."""
    return (disc(x + 6, y - 58, 12, cls) + shape(f"M{x - 8} {y} L{x - 4} {y - 42} L{x + 16} {y - 42} L{x + 16} {y} Z", cls) +
            shape(f"M{x + 16} {y - 12} L{x + 50} {y - 12} L{x + 50} {y} L{x + 16} {y} Z", cls))
VIS[L] = {
 "c1": svg("Un auto que se detiene de golpe mientras el cuerpo del pasajero sigue avanzando",
   BG + A + car(40, 150) + seated(110, 146) + arrow(L, 150, 100, 222, 100, 3) + line(250, 60, 250, 170, 'stroke-width="6"') +
   text(160, 34, "el cuerpo sigue avanzando", 16) + text(160, 190, "el auto se detiene de golpe", 15)),
 "c2": svg("Un auto choca con un poste y se detiene; el pasajero sigue avanzando a la misma velocidad",
   BG + A + car(30, 140) + line(212, 50, 212, 160, 'stroke-width="8"') + seated(98, 138) +
   arrow(L, 136, 90, 196, 90, 3) + text(110, 30, "el pasajero sigue", 16) + text(266, 100, "poste", 16) +
   text(120, 186, "el auto se detiene", 16)),
 "c4": svg("El cinturón apoya la fuerza que detiene el cuerpo en las costillas y la pelvis, más resistentes que la cabeza",
   BG + disc(160, 40, 20, "as-svg__soft") + shape("M124 64 L196 64 L204 150 L116 150 Z", "as-svg__soft") +
   shape("M190 62 L202 70 L128 144 L116 136 Z", "as-svg__fill") + box(112, 130, 96, 12, "as-svg__fill", 2) +
   text(260, 96, "costillas", 16) + line(224, 92, 178, 92) + text(260, 140, "pelvis", 16) + line(232, 136, 210, 136) +
   text(84, 46, "cabeza", 16) + line(114, 41, 138, 41) + text(160, 186, "la fuerza va a las partes fuertes", 15)),
 "c5": svg("El cinturón se estira un poco y el cuerpo avanza solo un poco: la detención es menos brusca",
   BG + A + seated(80, 140) +
   '<path d="M110 92 q10 -10 20 0 t20 0 t20 0 t20 0" class="as-svg__ink" stroke-width="4"/>' + arrow(L, 96, 56, 136, 56, 3) +
   text(240, 70, "se estira", 16) + text(240, 90, "un poco", 16) + text(160, 182, "detención menos brusca", 17) + text(150, 36, "avanza solo un poco", 15)),
 "c7": svg("El carrete del cinturón se traba ante una desaceleración brusca o un tirón del cinturón",
   BG + A + disc(110, 92, 40, "as-svg__warm") + disc(110, 92, 12, "as-svg__soft") + shape("M146 84 L230 46 L236 58 L150 98 Z", "as-svg__fill") +
   "".join(line(110 + 40 * math.cos(a), 92 + 40 * math.sin(a), 110 + 50 * math.cos(a), 92 + 50 * math.sin(a), 'stroke-width="3"') for a in [i * math.pi / 4 for i in range(8)]) +
   box(70, 150, 80, 26, "as-svg__fill", 4) + text(110, 168, "se traba", 15) +
   text(250, 110, "frenazo", 16) + text(250, 140, "o tirón", 16) + text(110, 30, "carrete", 16)),
 "c8": svg("Diez figuras, la mitad destacadas: cerca de la mitad de los ocupantes que murieron en choques en 2022 en Estados Unidos no usaba cinturón",
   BG +
   "".join(disc(40 + (i % 5) * 60, 52 + (i // 5) * 58, 11, "as-svg__fill" if i % 5 < 2 or (i == 2) else "as-svg__soft") +
           shape(f"M{40 + (i % 5) * 60 - 14} {52 + (i // 5) * 58 + 40} C{40 + (i % 5) * 60 - 14} {52 + (i // 5) * 58 + 14} {40 + (i % 5) * 60 + 14} {52 + (i // 5) * 58 + 14} {40 + (i % 5) * 60 + 14} {52 + (i // 5) * 58 + 40} Z",
                 "as-svg__fill" if i % 5 < 2 or (i == 2) else "as-svg__soft") for i in (0, 1, 2, 3, 4, 5, 6, 8, 9, 7)) +
   text(160, 182, "cerca de la mitad, sin cinturón (2022)", 15)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Por qué un cinturón de seguridad nos protege al frenar?", "Cuando el auto se detiene, el cuerpo quiere seguir.",
  [card("c1", "portada", titulo="¿Por qué un cinturón de seguridad nos protege al frenar?", texto="Si el auto se detiene de golpe, tu cuerpo sigue avanzando. ¿Qué hace el cinturón para frenarlo?", fuentes=["mt-cinturon"]),
   card("c2", "idea", titulo="El cuerpo quiere seguir", texto="Un cuerpo en movimiento tiende a seguir moviéndose hasta que algo lo frena: es la inercia. Si el auto choca con un poste y se detiene, los pasajeros siguen avanzando a la misma velocidad.", fuentes=["mt-cinturon"]),
   card("c3", "pregunta", pregunta="Un auto frena de golpe. ¿Qué pasa con un pasajero sin cinturón?", correctaId="b", opciones=[
     ("a", "Se detiene junto con el auto", "No: su velocidad no depende de la del auto; sigue avanzando."),
     ("b", "Sigue avanzando hasta que algo lo frena", "¡Exacto! Es la inercia: sigue en movimiento hasta que algo lo detiene."),
     ("c", "Se va hacia atrás", "No: sigue avanzando hacia adelante, en la dirección en que iba.")], fuentes=["mt-cinturon"]),
   card("c4", "idea", titulo="La fuerza en las partes fuertes", texto="Bien puesto, el cinturón lleva la mayor parte de la fuerza que te detiene a las costillas y la pelvis. Son partes más resistentes que la cabeza.", fuentes=["mt-cinturon"]),
   card("c5", "idea", titulo="Un frenado menos brusco", texto="El cinturón se estira un poco, así la detención no es tan brusca. Aun así, un buen cinturón solo te deja avanzar un poco.", fuentes=["mt-cinturon"]),
   card("c6", "pregunta", pregunta="¿Para qué sirve que el cinturón se estire un poco en un choque?", correctaId="b", opciones=[
     ("a", "Para que sea más cómodo al manejar", "No: en un choque, estirarse un poco hace que la detención sea menos brusca."),
     ("b", "Para que la detención sea menos brusca", "¡Así es! La fuerza que te frena actúa durante más tiempo."),
     ("c", "Para que puedas soltarte más rápido", "No: solo te deja avanzar un poco, y la detención es menos brusca.")], fuentes=["mt-cinturon"]),
   card("c7", "revelar", titulo="¿Cómo sabe cuándo trabarse?", texto="Normalmente puedes estirar el cinturón con calma. ¿Por qué se traba en un frenazo?",
        revelado="El carrete tiene un mecanismo que lo traba cuando el auto desacelera de golpe o cuando el cinturón recibe un tirón brusco.", fuentes=["mt-cinturon"]),
   card("c8", "dato", texto="En Estados Unidos, cerca de la mitad de los ocupantes de autos que murieron en choques en 2022 no usaba cinturón, según la NHTSA, la agencia de seguridad vial de ese país.", fuentes=["nhtsa-2022"])],
  ("El cinturón de seguridad", ["Por inercia, si el auto se detiene de golpe, el cuerpo sigue avanzando.",
                                "El cinturón lleva la fuerza a las costillas y la pelvis, y se estira un poco para frenar menos brusco.",
                                "Su carrete se traba ante un frenazo o un tirón brusco."]),
  [src("mt-cinturon", "Montana Office of Public Instruction (gobierno del estado de Montana, EE. UU.)", "2.1 How Seat Belts Work (currículo de educación vial)", "https://opifiles.mt.gov/portals/182/Page%20Files/Driver%20Education/Curriculum/Module%202%20all%20files/2.1-How-Seat-Belts-Work.pdf", "Documento completo",
       ["La inercia es la tendencia de un objeto a seguir moviéndose hasta que algo actúa contra ese movimiento", "Si el auto choca con un poste y se detiene, la velocidad del pasajero sigue igual", "El cinturón aplica la fuerza de detención a partes más resistentes del cuerpo durante más tiempo; bien puesto, la lleva sobre todo a la caja torácica y la pelvis", "Se estira un poco, así la detención no es tan brusca; un cinturón seguro solo deja avanzar un poco", "El retractor tiene un mecanismo que traba el carrete cuando el auto desacelera rápido o cuando el cinturón recibe un tirón"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c7"], HOY),
   src("nhtsa-2022", "NHTSA, Administración Nacional de Seguridad del Tráfico en las Carreteras (EE. UU.)", "NHTSA finaliza reglamento de recordatorio del cinturón de seguridad", "https://www.nhtsa.gov/es/comunicados-prensa/nhtsa-finaliza-reglamento-de-recordatorio-del-cinturon-de-seguridad-para", "Comunicado de prensa",
       ["Aproximadamente la mitad de todos los ocupantes de vehículos de pasajeros que murieron en choques en 2022 no llevaban puesto el cinturón"],
       ["c8"], HOY)]))

# =================================================================== 22-11 codigo-qr (tecnología)
L = "codigo-qr"; A = arrow_def(L)
def finder(x, y, s=21, cls="as-svg__fill"):
    u = s / 7
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(s)}" height="{f(s)}" class="{cls}"/>' +
            f'<rect x="{f(x + u)}" y="{f(y + u)}" width="{f(5 * u)}" height="{f(5 * u)}" class="as-svg__soft"/>' +
            f'<rect x="{f(x + 2 * u)}" y="{f(y + 2 * u)}" width="{f(3 * u)}" height="{f(3 * u)}" class="{cls}"/>')
def qr(x, y, s=84, cls="as-svg__fill"):
    u = s / 21
    cells = [(3, 9), (5, 11), (9, 3), (10, 9), (12, 12), (9, 15), (14, 10), (16, 14), (11, 18), (17, 17), (15, 19), (8, 8), (12, 5), (19, 12), (10, 13), (6, 9), (12, 16), (18, 9)]
    body = "".join(f'<rect x="{f(x + c * u)}" y="{f(y + r * u)}" width="{f(u * 1.6)}" height="{f(u * 1.6)}" class="as-svg__label"/>' for c, r in cells)
    return (f'<rect x="{f(x - 4)}" y="{f(y - 4)}" width="{f(s + 8)}" height="{f(s + 8)}" class="as-svg__soft"/>' + body +
            finder(x, y, 7 * u, cls) + finder(x + 14 * u, y, 7 * u, cls) + finder(x, y + 14 * u, 7 * u, cls))
def phone(x, y):
    return box(x - 26, y - 46, 52, 92, "as-svg__warm", 9) + box(x - 19, y - 36, 38, 66, "as-svg__soft", 3)
VIS[L] = {
 "c1": svg("Un celular apunta su cámara a un código QR",
   BG + A + qr(40, 54, 84) + phone(244, 96) + arrow(L, 214, 96, 140, 96, 3) +
   text(160, 34, "¿dónde mirar?", 17) + text(160, 186, "apuntas la cámara", 16)),
 "c2": svg("Un código de barras guarda datos solo a lo ancho; un código QR los guarda a lo ancho y a lo alto",
   BG + A + "".join(f'<rect x="{30 + i * 6}" y="56" width="{2 + (i * 7) % 4}" height="60" class="as-svg__label"/>' for i in range(16)) +
   arrow(L, 30, 130, 126, 130, 3) + text(78, 158, "solo a lo ancho", 15) + text(78, 40, "unos 20 caracteres", 15) +
   qr(196, 46, 70) + arrow(L, 196, 130, 268, 130, 3) + arrow(L, 284, 46, 284, 118, 3) +
   text(232, 158, "a lo ancho", 15) + text(232, 178, "y a lo alto", 15)),
 "c4": svg("Un código QR con tres cuadrados destacados en tres esquinas, que sirven para ubicarlo y saber cómo está girado",
   BG + A + qr(118, 44, 105) + arrow(L, 70, 42, 112, 52, 3) + arrow(L, 274, 42, 232, 52, 3) + arrow(L, 70, 166, 112, 140, 3) +
   text(56, 30, "esquina", 15) + text(268, 30, "esquina", 15) + text(48, 186, "esquina", 15) +
   text(270, 186, "ubica y orienta", 15)),
 "c5": svg("Una línea cruza un cuadrado de esquina y marca franjas en proporción 1, 1, 3, 1, 1; el mismo patrón se ve de lado o inclinado",
   BG + finder(30, 34, 84) + line(20, 76, 126, 76, 'stroke-dasharray="5 4"') +
   text(36, 146, "1", 15) + text(48, 146, "1", 15) + text(66, 146, "3", 15) + text(84, 146, "1", 15) + text(96, 146, "1", 15) +
   f'<g transform="rotate(-25 240 100)">{finder(200, 60, 80)}</g>' +
   text(240, 172, "de lado o inclinado", 15) + text(70, 180, "proporción fija", 15)),
 "c7": svg("Un documento abierto con la especificación del código y la patente disponible para todos",
   BG + box(60, 30, 110, 140, "as-svg__warm", 6) + qr(84, 46, 60) + lines(76, 132, 78, 3, 12, 0.6) +
   text(236, 70, "especificación", 15) + text(236, 90, "pública", 15) + text(236, 128, "patente", 15) + text(236, 148, "para todos", 15)),
 "c8": svg("Una lupa revisa una hoja con letras y dibujos impresos",
   BG + box(40, 26, 150, 150, "as-svg__warm", 6) +
   text(70, 64, "A", 18) + text(110, 64, "b", 18) + text(150, 64, "k", 18) + text(78, 114, "R", 18) + disc(130, 106, 12, "as-svg__soft") +
   '<path d="M56 150 L84 132 L106 150 Z" class="as-svg__fill"/>' + box(126, 136, 30, 20, "as-svg__soft", 2) +
   disc(212, 92, 36, "as-svg__soft") + line(238, 118, 278, 158, 'stroke-width="7"') +
   text(250, 30, "letras y", 15) + text(250, 50, "dibujos", 15) + text(160, 194, "revisados uno a uno", 15)),
}
LOTE.append(lesson(L, "Tecnología", "tecnologia",
  "¿Cómo reconoce un código QR el celular?", "Tres cuadrados en las esquinas hacen casi todo el trabajo.",
  [card("c1", "portada", titulo="¿Cómo reconoce un código QR el celular?", texto="Apuntas la cámara a un cuadrado lleno de puntos y aparece un enlace. ¿Cómo sabe el teléfono dónde mirar?", fuentes=["jpo-qr"]),
   card("c2", "idea", titulo="Más que un código de barras", texto="Un código de barras guarda datos solo a lo ancho: unos 20 caracteres. El QR los guarda a lo ancho y a lo alto, por eso le cabe mucha más información.", fuentes=["jpo-qr"]),
   card("c3", "pregunta", pregunta="¿Por qué un código QR guarda más información que un código de barras?", correctaId="b", opciones=[
     ("a", "Porque usa colores", "No: la diferencia está en que guarda datos en dos direcciones."),
     ("b", "Porque guarda datos a lo ancho y a lo alto", "¡Exacto! Es un código de dos dimensiones."),
     ("c", "Porque siempre es más grande", "No: lo que cambia es que guarda datos en dos direcciones.")], fuentes=["jpo-qr"]),
   card("c4", "idea", titulo="Tres cuadrados en las esquinas", texto="La clave está en tres cuadrados, en tres esquinas del código. Le permiten a la máquina ubicarlo y saber cómo está girado, muy rápido.", fuentes=["jpo-qr"]),
   card("c5", "idea", titulo="Desde cualquier ángulo", texto="Cada cuadrado tiene franjas negras y blancas en una proporción fija: 1, 1, 3, 1, 1. Como esa proporción no cambia, el código se lee de lado o inclinado.", fuentes=["jpo-qr"]),
   card("c6", "pregunta", pregunta="¿Para qué sirven los tres cuadrados de las esquinas?", correctaId="c", opciones=[
     ("a", "Son solo decoración", "No: son la pieza clave para encontrar el código."),
     ("b", "Guardan la dirección web", "No: los datos están en el resto del código; los cuadrados sirven para ubicarlo."),
     ("c", "Para ubicar el código y saber cómo está girado", "¡Así es! Por eso se puede leer rápido y desde distintos ángulos.")], fuentes=["jpo-qr"]),
   card("c7", "revelar", titulo="¿Cobraron por usarlo?", texto="El código QR se inventó en Japón en 1994, en la empresa DENSO, que tenía la patente. ¿Cobró por usarlo?",
        revelado="No. DENSO hizo pública la especificación y dejó la patente disponible para todos.", fuentes=["jpo-qr"]),
   card("c8", "dato", texto="Los cuadrados de las esquinas no salieron de una inspiración repentina: su creador, Masahiro Hara, encontró ese patrón revisando letras y dibujos impresos.", fuentes=["jpo-qr"])],
  ("El código QR", ["Guarda datos a lo ancho y a lo alto, por eso le cabe más que a un código de barras.",
                    "Tres cuadrados en las esquinas permiten ubicarlo y saber cómo está girado.",
                    "Su proporción fija de franjas permite leerlo de lado o inclinado."]),
  [src("jpo-qr", "Oficina Japonesa de Patentes (JPO)", "QR Code: inventing a code that is now used all over the world", "https://www.jpo.go.jp/e/news/koho/innovation/01_qrcode_e.html", "Artículo completo",
       ["Los códigos QR se inventaron en Japón en 1994, en una división de DENSO CORPORATION", "Cada código de barras solo registra unos 20 caracteres alfanuméricos; los códigos bidimensionales guardan información también a lo alto", "La innovación clave fue ubicar un patrón característico en tres esquinas, que permite ubicar el código y su orientación con rapidez", "La proporción blanco y negro 1:1:3:1:1 se mantiene en la dirección de lectura, por lo que el código se lee de lado o en ángulo", "DENSO hizo pública la especificación y dejó la patente disponible para todos", "Hara encontró el patrón examinando caracteres y patrones impresos, no por una inspiración repentina"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8"], HOY)]))

# =================================================================== 23-11 hervir-altura (física)
L = "hervir-altura"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Una olla a nivel del mar hierve a 100 grados; otra en la montaña hierve a menos temperatura",
   BG + mountain(150, 320, 250, 54, 200) + pot(30, 120) + bubbles(42, 114) + pot(222, 60, 56, 34) + bubbles(232, 54) +
   '<line x1="0" y1="168" x2="150" y2="168" class="as-svg__coolline"/>' +
   text(60, 190, "100 °C", 17) + text(250, 118, "menos", 16) + text(60, 40, "nivel del mar", 15)),
 "c2": svg("Al nivel del mar el aire presiona más; en altura, la presión del aire es menor",
   BG + A + mountain(150, 320, 240, 70, 200) +
   "".join(arrow(L, x, 40, x, 128, 2) for x in (30, 60, 90, 120)) + "".join(arrow(L, x, 30, x, 64, 2) for x in (220, 260)) +
   '<line x1="0" y1="150" x2="150" y2="150" class="as-svg__coolline"/>' +
   text(75, 176, "más presión", 16) + text(240, 186, "menos presión", 16)),
 "c4": svg("El vapor del agua empuja hacia arriba y el aire empuja hacia abajo; hierve cuando empujan con igual fuerza",
   BG + A + pot(110, 110, 100, 56) + bubbles(130, 104) +
   arrow(L, 140, 96, 140, 40, 4) + arrow(L, 180, 20, 180, 92, 4) +
   text(90, 60, "vapor", 16) + text(240, 50, "aire", 16) + text(160, 192, "hierve cuando empujan igual", 16)),
 "c5": svg("En una montaña, a unos 2.300 metros, el agua hierve a unos 92 grados en vez de 100",
   BG + mountain(60, 300, 180, 50, 200) + pot(152, 66, 56, 30) + bubbles(162, 60) +
   text(66, 46, "unos 2.300 m", 16) + text(180, 130, "unos 92 °C", 17) + text(180, 160, "en vez de 100 °C", 15)),
 "c7": svg("En altura la cocción en agua toma más tiempo: a unos 1.500 metros, la carne puede tardar hasta un cuarto más",
   BG + A + disc(90, 92, 46, "as-svg__soft") + '<path d="M90 92 L90 46 A46 46 0 0 1 136 92 Z" class="as-svg__fill"/>' + disc(90, 92, 46, "as-svg__surface") +
   line(90, 92, 90, 58, 'stroke-width="3"') + line(90, 92, 116, 92, 'stroke-width="3"') +
   text(220, 56, "más tiempo", 17) + text(220, 96, "hasta un", 16) + text(220, 116, "cuarto más", 16) + text(160, 178, "a unos 1.500 m", 16)),
 "c8": svg("Un libro de cocina y una montaña marcada desde unos 900 metros como gran altura",
   BG + box(30, 50, 80, 104, "as-svg__warm", 4) + line(40, 50, 40, 154) + text(76, 100, "recetas", 15) +
   mountain(140, 310, 225, 36, 190) + '<line x1="160" y1="128" x2="292" y2="128" class="as-svg__ink" stroke-dasharray="6 5"/>' +
   text(225, 152, "unos 900 m", 15) + text(225, 116, "gran altura", 16)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Por qué el agua hierve a distinta temperatura en la montaña?", "Menos aire encima, menos temperatura para hervir.",
  [card("c1", "portada", titulo="¿Por qué el agua hierve a distinta temperatura en la montaña?", texto="A nivel del mar, el agua hierve a 100 °C. En la montaña hierve a menos temperatura. ¿Por qué?", fuentes=["brit-hervir"]),
   card("c2", "idea", titulo="El aire presiona", texto="El aire presiona sobre todo lo que toca. A nivel del mar esa presión es mayor, y a medida que se sube, disminuye.", fuentes=["usda-altura", "brit-hervir"]),
   card("c3", "pregunta", pregunta="Si subes a un lugar alto, ¿qué pasa con la temperatura a la que hierve el agua?", correctaId="b", opciones=[
     ("a", "Sube", "No: con menos presión del aire, el agua hierve a menos temperatura."),
     ("b", "Baja", "¡Exacto! En altura hay menos presión y el agua hierve antes."),
     ("c", "No cambia", "Sí cambia: depende de la presión del aire, que en altura es menor.")], fuentes=["brit-hervir"]),
   card("c4", "idea", titulo="Hervir es empujar al aire", texto="El agua hierve cuando su vapor empuja con la misma fuerza que el aire que tiene encima. Con menos aire empujando, lo logra a menor temperatura.", fuentes=["brit-hervir"]),
   card("c5", "idea", titulo="Un ejemplo", texto="A unos 2.300 metros de altura, el agua hierve a unos 92 °C, en vez de 100 °C.", fuentes=["usda-altura"]),
   card("c6", "pregunta", pregunta="Estás en la montaña y el agua ya hierve. ¿Sirve subir el fuego para cocinar más rápido?", correctaId="a", opciones=[
     ("a", "No, no ayuda a cocinar más rápido", "¡Así es! Según el Departamento de Agricultura de EE. UU., subir el fuego no acelera la cocción."),
     ("b", "Sí, el agua se calienta mucho más", "No: subir el fuego no ayuda a cocinar más rápido."),
     ("c", "Sí, pero solo con la olla tapada", "No: según el Departamento de Agricultura de EE. UU., subir el fuego no acelera la cocción.")], fuentes=["usda-altura"]),
   card("c7", "revelar", titulo="Cocinar en altura", texto="Si el agua hierve a menos temperatura, ¿qué pasa con la cocción?",
        revelado="Hay que cocinar por más tiempo. A unos 1.500 metros, las carnes cocidas en agua pueden tardar hasta un cuarto más.", fuentes=["usda-altura"]),
   card("c8", "dato", texto="La mayoría de los libros de cocina de Estados Unidos considera \"gran altura\" desde unos 900 metros (3.000 pies).", fuentes=["usda-altura"])],
  ("Hervir en la montaña", ["En altura el aire presiona menos.",
                            "El agua hierve cuando su vapor empuja tanto como el aire: con menos presión, hierve a menos temperatura.",
                            "Por eso en altura hay que cocinar más tiempo, y subir el fuego no lo acelera."]),
  [src("brit-hervir", "Encyclopaedia Britannica", "When does water boil?", "https://www.britannica.com/question/When-does-water-boil", "Respuesta a la pregunta",
       ["A nivel del mar la presión atmosférica es alta y el agua hierve a 100 °C", "El punto de ebullición es la temperatura a la que la presión de vapor del líquido iguala la presión atmosférica", "En altura la presión es menor, así que el agua hierve a menor temperatura"],
       ["c1", "c2", "c3", "c4"], HOY),
   src("usda-altura", "Departamento de Agricultura de EE. UU. (USDA), Servicio de Inocuidad e Inspección de los Alimentos", "High Altitude Cooking and Food Safety", "https://www.fsis.usda.gov/es/node/3340", "Texto principal",
       ["La presión del aire es de 14,7 libras por pulgada cuadrada a nivel del mar, 12,3 a 5.000 pies y 10,2 a 10.000 pies", "A 7.500 pies el agua hierve a unos 198 °F", "Al ser más bajo el punto de ebullición, hay que aumentar el tiempo de cocción; carnes cocidas con calor húmedo pueden tardar hasta un cuarto más a 5.000 pies", "Subir el fuego no ayuda a cocinar más rápido", "La mayoría de los libros de cocina considera gran altura desde 3.000 pies", "Cálculos propios: 7.500 pies × 0,3048 = 2.286 m (unos 2.300 m); (198 − 32) × 5 ÷ 9 = 92,2 °C (unos 92 °C); 5.000 pies = 1.524 m (unos 1.500 m); 3.000 pies = 914 m (unos 900 m)"],
       ["c2", "c5", "c6", "c7", "c8"], HOY)]))

# =================================================================== 24-11 hierro-oxido (química)
L = "hierro-oxido"; A = arrow_def(L)
def nail(x, y, l=150, cls="as-svg__soft"):
    return shape(f"M{x} {y - 6} L{x + l} {y - 4} L{x + l + 16} {y} L{x + l} {y + 4} L{x} {y + 6} Z", cls) + box(x - 8, y - 16, 10, 32, cls, 2)
def rust_spots(pts):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.7}" class="as-svg__fill"/>' for x, y, r in pts)
VIS[L] = {
 "c1": svg("Una reja y un clavo con manchas de óxido rojizo",
   BG + "".join(box(40 + i * 34, 30, 10, 110, "as-svg__soft", 2) for i in range(5)) + line(30, 50, 200, 50, 'stroke-width="3"') + line(30, 120, 200, 120, 'stroke-width="3"') +
   rust_spots([(45, 70, 6), (113, 96, 7), (147, 60, 5), (180, 128, 6)]) +
   nail(214, 150, 70) + rust_spots([(240, 150, 6), (262, 150, 4)]) +
   text(160, 186, "¿qué pasó?", 17)),
 "c2": svg("Hierro, agua y oxígeno juntos forman óxido",
   BG + A + box(16, 66, 76, 40, "as-svg__soft", 8) + text(54, 91, "hierro", 16) + text(104, 92, "+", 18) +
   box(116, 66, 70, 40, "as-svg__cool", 8) + text(151, 91, "agua", 16) + text(198, 92, "+", 18) +
   box(210, 66, 94, 40, "as-svg__soft", 8) + text(257, 91, "oxígeno", 16) +
   arrow(L, 160, 116, 160, 142, 3) + box(110, 148, 100, 36, "as-svg__fill", 8) + text(160, 172, "óxido", 17) +
   text(160, 40, "sin humedad, mucho más lento", 15)),
 "c4": svg("Un clavo cubierto por una capa café rojiza de óxido de hierro",
   BG + nail(50, 100, 190, "as-svg__soft") +
   '<path d="M52 92 L240 94 L256 100 L240 106 L52 108" class="as-svg__fill" stroke-width="0"/>' + nail(50, 100, 190, "as-svg__surface") +
   rust_spots([(80, 100, 8), (130, 98, 9), (180, 102, 8), (224, 100, 7)]) +
   text(160, 50, "óxido de hierro", 17) + text(160, 150, "capa café rojiza", 16) + line(150, 58, 132, 88)),
 "c5": svg("Granos de sal junto a una flecha de rapidez: la sal y los ácidos aceleran la oxidación",
   BG + A + nail(30, 110, 110) + rust_spots([(60, 110, 8), (96, 110, 9), (124, 110, 7)]) +
   "".join(f'<rect x="{x}" y="{y}" width="7" height="7" class="as-svg__label" transform="rotate(20 {x} {y})"/>' for x, y in ((50, 80), (80, 70), (112, 84), (140, 76))) +
   arrow(L, 196, 100, 290, 100, 4) + arrow(L, 196, 120, 270, 120, 4) +
   text(90, 50, "sal", 17) + text(242, 76, "más rápido", 16) + text(160, 176, "la sal y los ácidos lo aceleran", 15)),
 "c7": svg("Una barra de reja cubierta de pintura: el agua y el oxígeno no llegan al metal",
   BG + A + box(120, 30, 60, 150, "as-svg__fill", 6) + box(130, 30, 40, 150, "as-svg__soft", 3) +
   arrow(L, 40, 70, 112, 70, 3) + arrow(L, 40, 130, 112, 130, 3) +
   text(56, 56, "agua", 16) + text(60, 154, "oxígeno", 16) + text(244, 90, "pintura", 16) + line(206, 90, 176, 90) +
   text(244, 130, "no llegan", 16) + text(244, 150, "al metal", 16)),
 "c8": svg("Una pieza de acero inoxidable con una película de óxido de cromo invisible; si se raya, el cromo reacciona con el oxígeno del aire",
   BG + A + '<ellipse cx="96" cy="88" rx="34" ry="46" class="as-svg__soft"/><ellipse cx="96" cy="88" rx="38" ry="50" class="as-svg__ink" stroke-dasharray="3 4"/>' +
   '<ellipse cx="96" cy="88" rx="34" ry="46" class="as-svg__ink"/>' + box(91, 134, 10, 56, "as-svg__soft", 4) +
   line(84, 70, 108, 96, 'stroke-width="3"') +
   text(232, 50, "película de cromo", 15) + text(232, 70, "invisible", 15) + arrow(L, 166, 130, 116, 88, 3) +
   text(240, 116, "si se raya, el cromo", 15) + text(240, 136, "reacciona con", 15) + text(240, 156, "el oxígeno del aire", 15) + text(240, 190, "acero inoxidable", 16)),
}
LOTE.append(lesson(L, "Química cotidiana", "quimica",
  "¿Por qué se oxida el hierro?", "Hierro, agua y oxígeno: la receta del óxido.",
  [card("c1", "portada", titulo="¿Por qué se oxida el hierro?", texto="Una reja, un clavo, una herramienta olvidada en el patio: con el tiempo se cubren de una capa rojiza. ¿Qué pasó?", fuentes=["brit-oxido"]),
   card("c2", "idea", titulo="Hierro, agua y oxígeno", texto="El óxido se forma cuando el hierro está en contacto con agua y oxígeno. Sin humedad, se oxida mucho más lento, o incluso no se oxida.", fuentes=["brit-oxido"]),
   card("c3", "pregunta", pregunta="¿Dónde se oxidaría más lento un clavo de hierro?", correctaId="a", opciones=[
     ("a", "En un lugar muy seco", "¡Exacto! Sin humedad, la oxidación es mucho más lenta."),
     ("b", "A la intemperie, con lluvia", "No: el agua y el oxígeno juntos favorecen el óxido."),
     ("c", "En agua con sal", "No: la sal acelera la oxidación.")], fuentes=["brit-oxido"]),
   card("c4", "idea", titulo="¿Qué es el óxido?", texto="El óxido es óxido de hierro: una capa café rojiza que se forma cuando el hierro reacciona con el aire y la humedad.", fuentes=["brit-oxido"]),
   card("c5", "idea", titulo="La sal lo acelera", texto="Las sales y los ácidos aceleran la oxidación y dejan al metal más expuesto.", fuentes=["brit-oxido"]),
   card("c6", "pregunta", pregunta="Si se raspa o se daña la capa de óxido, ¿qué pasa con el hierro de abajo?", correctaId="b", opciones=[
     ("a", "Queda protegido para siempre", "No: sin esa capa, el metal queda expuesto otra vez."),
     ("b", "Queda expuesto y la oxidación continúa", "¡Así es! El metal de abajo vuelve a estar en contacto con agua y oxígeno."),
     ("c", "Vuelve a ser hierro brillante para siempre", "No: el metal expuesto vuelve a oxidarse.")], fuentes=["brit-oxido"]),
   card("c7", "revelar", titulo="¿Cómo se protege?", texto="¿Cómo se evita que una reja de hierro se oxide?",
        revelado="Cubriéndola: con pintura, con otros recubrimientos o galvanizándola. Así el agua y el oxígeno no llegan al metal.", fuentes=["brit-oxido"]),
   card("c8", "dato", texto="El acero inoxidable se protege solo: en su superficie se forma una película de óxido rica en cromo, tan delgada que no se ve. Si se raya, el cromo reacciona de inmediato con el oxígeno del aire.", fuentes=["cam-inox"])],
  ("El hierro oxidado", ["El óxido se forma cuando el hierro está en contacto con agua y oxígeno.",
                         "Las sales y los ácidos aceleran la oxidación; sin humedad es mucho más lenta.",
                         "La pintura y otros recubrimientos protegen el metal porque impiden que lleguen el agua y el oxígeno."]),
  [src("brit-oxido", "Encyclopaedia Britannica", "How Does Metal Rust?", "https://www.britannica.com/science/How-Does-Metal-Rust", "Texto principal",
       ["La presencia de agua y oxígeno es crucial para que se forme óxido; sin humedad, la oxidación es mucho más lenta o puede no ocurrir", "El óxido es óxido de hierro, de color café rojizo", "El proceso se acelera con sales y ácidos, que vuelven al metal más vulnerable", "Si la capa de óxido se retira o se daña, el metal de abajo queda expuesto otra vez y la corrosión continúa", "Recubrimientos, pintura o galvanizado protegen los metales porque bloquean la humedad y el oxígeno"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c7"], HOY),
   src("cam-inox", "University of Cambridge, Phase Transformations and Complex Properties Research Group", "Stainless steel (2025)", "https://www.phase-trans.msm.cam.ac.uk/2025/stainless.html", "Texto principal",
       ["El acero inoxidable tiene en la superficie una película pasiva de óxido rica en cromo, demasiado delgada para verse", "La película mide de 1 a 5 nanómetros", "Si se raya, el cromo del acero reacciona de inmediato con el oxígeno del aire"],
       ["c8"], HOY)]))

# Agrega las ilustraciones a la portada y a las tarjetas idea, revelar y dato.
for L_ in LOTE:
    for c in L_["tarjetas"]:
        if c["tipo"] in ("portada", "idea", "revelar", "dato"):
            c["visual"] = VIS[L_["id"]][c["id"]]

if __name__ == "__main__":
    for L_ in LOTE:
        validate_visuals(L_)
    for lid, rev, sha in write("lote6", LOTE):
        print(f"{lid} r{rev}  {sha[:12]}")
