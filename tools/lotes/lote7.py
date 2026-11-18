# Lote 7 (opción A, 18-11-2026): 7 lecciones nuevas en tarjetas (esquema 2.0), del 25-11 al 01-12-2026.
# Producidas por Claude bajo la delegación de Max del 20-10-2026. Fuentes abiertas y comprobadas el 18-11-2026.
# Cada ilustración muestra solo lo que dice el texto de su tarjeta.
# Salida: borradores/lote7/
import os, sys, math
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "visuales"))
from almanaque_lib import card, src, lesson, write, validate_visuals
from svgkit import svg, BG, arrow_def, arrow, text, waves, f

HOY = "2026-11-18"
LOTE = []
VIS = {}

def box(x, y, w, h, cls="as-svg__warm", rx=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="as-svg__ink"/>'

def shape(d, cls):
    return f'<path d="{d}" class="{cls}"/><path d="{d}" class="as-svg__ink"/>'

def disc(x, y, r, cls):
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/><circle cx="{x}" cy="{y}" r="{r}" class="as-svg__ink"/>'

def line(x1, y1, x2, y2, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="as-svg__ink" {extra}/>'

def bar(x, y, w=110, h=30, left="N", right="S"):
    """Imán de barra: mitad izquierda con el acento, mitad derecha amarilla."""
    return (f'<rect x="{x}" y="{y}" width="{w / 2}" height="{h}" class="as-svg__fill"/><rect x="{x + w / 2}" y="{y}" width="{w / 2}" height="{h}" class="as-svg__warm"/>' +
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" class="as-svg__ink"/>' + line(x + w / 2, y, x + w / 2, y + h) +
            text(x + w / 4, y + h / 2 + 6, left, 17) + text(x + 3 * w / 4, y + h / 2 + 6, right, 17))

def leaf(cx, cy, s=1.0, cls="as-svg__fill", rot=0):
    d = f"M0 {-40 * s} C{30 * s} {-25 * s} {30 * s} {20 * s} 0 {40 * s} C{-30 * s} {20 * s} {-30 * s} {-25 * s} 0 {-40 * s} Z"
    return (f'<g transform="translate({cx},{cy}) rotate({rot})">' + shape(d, cls) + line(0, -36 * s, 0, 52 * s) + '</g>')

def sun(x, y, r=16):
    rays = "".join(line(x + (r + 4) * math.cos(a), y + (r + 4) * math.sin(a), x + (r + 11) * math.cos(a), y + (r + 11) * math.sin(a))
                   for a in [i * math.pi / 4 for i in range(8)])
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="as-svg__sun"/><circle cx="{x}" cy="{y}" r="{r}" class="as-svg__ink"/>' + rays

def drop(x, y, s=1.0, cls="as-svg__cool"):
    d = f"M{x} {y - 22 * s} C{x + 4 * s} {y - 10 * s} {x + 16 * s} {y} {x + 16 * s} {y + 10 * s} A{16 * s} {16 * s} 0 0 1 {x - 16 * s} {y + 10 * s} C{x - 16 * s} {y} {x - 4 * s} {y - 10 * s} {x} {y - 22 * s} Z"
    return shape(d, cls)

def arc_band(cx, cy, r, w, cls):
    """Banda semicircular (arco) de radio r y ancho w, con su relleno."""
    r2 = r - w
    d = f"M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy} L{cx + r2} {cy} A{r2} {r2} 0 0 0 {cx - r2} {cy} Z"
    return f'<path d="{d}" class="{cls}"/><path d="{d}" class="as-svg__ink"/>'

def plane(x, y, s=1.0):
    """Avión visto de lado, mirando a la derecha; (x, y) = centro del fuselaje."""
    body = f"M{x - 60 * s} {y - 6 * s} L{x + 46 * s} {y - 8 * s} Q{x + 66 * s} {y} {x + 46 * s} {y + 8 * s} L{x - 56 * s} {y + 6 * s} Z"
    tail = f"M{x - 60 * s} {y - 6 * s} L{x - 70 * s} {y - 30 * s} L{x - 52 * s} {y - 30 * s} L{x - 38 * s} {y - 6 * s} Z"
    wing = f"M{x - 10 * s} {y + 2 * s} L{x + 16 * s} {y + 2 * s} L{x - 4 * s} {y + 22 * s} L{x - 22 * s} {y + 22 * s} Z"
    return shape(body, "as-svg__warm") + shape(tail, "as-svg__fill") + shape(wing, "as-svg__fill")

def wing(x, y, w=150, ang=0, cls="as-svg__warm"):
    """Perfil de ala visto de costado; (x, y) = borde delantero."""
    d = (f"M{x} {y} C{x + w * 0.1} {y - 22} {x + w * 0.5} {y - 20} {x + w} {y + 4} "
         f"C{x + w * 0.5} {y + 4} {x + w * 0.1} {y + 10} {x} {y} Z")
    return f'<g transform="rotate({ang} {x} {y})">' + shape(d, cls) + '</g>'

def coin_stack(x, base, n, w=34, h=9, cls="as-svg__warm"):
    return "".join(f'<rect x="{x}" y="{base - (i + 1) * h}" width="{w}" height="{h - 1}" rx="3" class="{cls}"/><rect x="{x}" y="{base - (i + 1) * h}" width="{w}" height="{h - 1}" rx="3" class="as-svg__ink"/>' for i in range(n))

def germ(x, y, r=14, cls="as-svg__fill"):
    spikes = "".join(line(x + r * math.cos(a), y + r * math.sin(a), x + (r + 7) * math.cos(a), y + (r + 7) * math.sin(a)) +
                     f'<circle cx="{f(x + (r + 8) * math.cos(a))}" cy="{f(y + (r + 8) * math.sin(a))}" r="2.2" class="as-svg__label"/>'
                     for a in [i * math.pi / 4 for i in range(8)])
    return spikes + disc(x, y, r, cls)

def shield(x, y, s=1.0, cls="as-svg__warm"):
    d = f"M{x} {y - 34 * s} L{x + 28 * s} {y - 24 * s} L{x + 26 * s} {y + 6 * s} Q{x + 20 * s} {y + 26 * s} {x} {y + 36 * s} Q{x - 20 * s} {y + 26 * s} {x - 26 * s} {y + 6 * s} L{x - 28 * s} {y - 24 * s} Z"
    return shape(d, cls)

def antibody(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + line(0, 0, 0, 18, 'stroke-width="3"') +
            line(0, 0, -10, -12, 'stroke-width="3"') + line(0, 0, 10, -12, 'stroke-width="3"') + '</g>')

def syringe(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">' + box(-30, -8, 50, 16, "as-svg__cool", 3) + line(20, 0, 40, 0, 'stroke-width="2"') +
            line(-30, 0, -44, 0, 'stroke-width="3"') + line(-44, -9, -44, 9, 'stroke-width="3"') + line(-22, -8, -22, -2) + line(-12, -8, -12, -2) + line(-2, -8, -2, -2) + '</g>')

def plant(x, base, h=70):
    return (line(x, base, x, base - h, 'stroke-width="3"') + leaf(x - 18, base - h * 0.55, 0.45, "as-svg__fill", -50) +
            leaf(x + 18, base - h * 0.8, 0.45, "as-svg__fill", 50) + leaf(x, base - h - 14, 0.4, "as-svg__fill", 0))

def roots(x, y):
    return "".join(f'<path d="M{x} {y} q{dx / 2} 10 {dx} {dy}" class="as-svg__ink"/>' for dx, dy in ((-22, 26), (0, 30), (20, 24), (-10, 18)))

def tree(x, base, crown_cls="as-svg__fill", r=36):
    return box(x - 6, base - 50, 12, 50, "as-svg__warm", 2) + disc(x, base - 70, r, crown_cls)

# =================================================================== 25-11 iman-funciona (física)
L = "iman-funciona"; A = arrow_def(L)
def clip(x, y):
    return f'<path d="M{x} {y} l0 -18 a5 5 0 0 1 10 0 l0 22 a4 4 0 0 1 -8 0 l0 -16" class="as-svg__ink" stroke-width="2"/>'
VIS[L] = {
 "c1": svg("Un imán de barra atrae clavos de hierro sin tocarlos: esa fuerza se llama magnetismo",
   BG + A + bar(40, 70, 120, 34) + arrow(L, 230, 87, 172, 87, 3) +
   line(240, 70, 290, 70, 'stroke-width="3"') + line(240, 87, 290, 87, 'stroke-width="3"') + line(240, 104, 290, 104, 'stroke-width="3"') +
   text(265, 130, "hierro", 16) + text(100, 40, "imán", 17) + text(160, 176, "magnetismo: atrae sin tocar", 17)),
 "c2": svg("Polos distintos, norte y sur, se atraen; polos iguales, norte y norte, se rechazan",
   BG + A + bar(20, 34, 100, 28, "N", "S") + bar(180, 34, 100, 28, "N", "S") +
   arrow(L, 134, 48, 166, 48, 2) + text(150, 82, "se atraen", 16) +
   bar(20, 118, 100, 28, "S", "N") + bar(180, 118, 100, 28, "N", "S") +
   arrow(L, 140, 132, 126, 132, 2) + arrow(L, 160, 132, 174, 132, 2) + text(150, 172, "se rechazan", 16)),
 "c4": svg("El hierro, el cobalto y el níquel son atraídos por un imán; la madera, el cobre y el agua casi no responden",
   BG + A + bar(110, 18, 100, 28) +
   box(16, 66, 136, 110, "as-svg__warm", 8) + text(84, 90, "atraídos", 16) + text(84, 116, "hierro", 16) + text(84, 138, "cobalto", 16) + text(84, 160, "níquel", 16) +
   box(168, 66, 136, 110, "as-svg__soft", 8) + text(236, 90, "casi no responden", 15) + text(236, 116, "madera", 16) + text(236, 138, "cobre", 16) + text(236, 160, "agua", 16) +
   arrow(L, 84, 64, 120, 50, 2)),
 "c5": svg("Dentro de un trozo de hierro común hay pequeñas zonas, los dominios, que apuntan en direcciones al azar",
   BG + A + box(40, 28, 240, 120, "as-svg__warm", 8) +
   "".join(arrow(L, f(70 + 60 * i - 14 * math.cos(a)), f(58 + 40 * j - 14 * math.sin(a)), f(70 + 60 * i + 14 * math.cos(a)), f(58 + 40 * j + 14 * math.sin(a)), 2)
           for (i, j), a in zip([(i, j) for j in range(3) for i in range(4)], [0.3, 2.2, 4.1, 1.0, 5.3, 3.0, 0.8, 4.6, 2.6, 5.9, 1.6, 3.7])) +
   text(160, 174, "hierro común: dominios al azar", 16)),
 "c7": svg("La Tierra con un imán de barra dibujado por dentro: su campo magnético se parece al de un imán simple",
   BG + disc(160, 96, 66, "as-svg__cool") +
   '<path d="M160 22 C60 40 60 152 160 170" class="as-svg__ink" stroke-dasharray="4 4"/><path d="M160 22 C260 40 260 152 160 170" class="as-svg__ink" stroke-dasharray="4 4"/>' +
   '<rect x="146" y="54" width="28" height="42" class="as-svg__fill"/><rect x="146" y="96" width="28" height="42" class="as-svg__warm"/><rect x="146" y="54" width="28" height="84" rx="3" class="as-svg__ink"/>' +
   line(146, 96, 174, 96) + text(160, 81, "N", 17) + text(160, 123, "S", 17) + text(272, 24, "imán", 15) + text(272, 42, "de barra", 15) + line(246, 48, 176, 70) +
   text(160, 194, "como un imán de barra por dentro", 15)),
 "c8": svg("Una roca que atrae clavos de hierro: una piedra imán",
   BG + shape("M60 120 L80 74 L130 62 L170 82 L180 124 L140 144 L84 142 Z", "as-svg__warm") +
   line(196, 90, 250, 70, 'stroke-width="3"') + line(196, 108, 256, 104, 'stroke-width="3"') + line(190, 126, 246, 140, 'stroke-width="3"') +
   text(120, 108, "roca", 16) + text(230, 50, "hierro", 16) + text(160, 182, "piedra imán", 17)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Cómo funciona un imán?", "Dos polos, unos pocos metales y una Tierra que también es un imán.",
  [card("c1", "portada", titulo="¿Cómo funciona un imán?", texto="Algunos objetos atraen el hierro sin tocarlo. Esa fuerza se llama magnetismo, y los objetos que la ejercen son imanes.", fuentes=["brit-iman"]),
   card("c2", "idea", titulo="Dos polos", texto="Un imán tiene dos polos, norte y sur, uno en cada extremo. Los polos distintos se atraen y los iguales se rechazan.", fuentes=["brit-iman", "nrcan-campo"]),
   card("c3", "pregunta", pregunta="Si cortas un imán de barra por la mitad, ¿qué obtienes?", correctaId="b", opciones=[
     ("a", "Un trozo con solo polo norte y otro con solo polo sur", "No: cada mitad queda con su propio norte y su propio sur."),
     ("b", "Dos imanes completos, cada uno con norte y sur", "¡Exacto! Cada mitad se convierte en un imán completo."),
     ("c", "Dos trozos que ya no atraen nada", "No: cada mitad sigue siendo un imán completo.")], fuentes=["brit-iman", "dupage-magnetismo"]),
   card("c4", "idea", titulo="No todo se pega", texto="El hierro, el cobalto y el níquel son atraídos con fuerza por un imán. La mayoría de los materiales, como la madera, el cobre o el agua, casi no responden.", fuentes=["brit-iman"]),
   card("c5", "idea", titulo="Pequeñas zonas por dentro", texto="Dentro del hierro hay pequeñas zonas llamadas dominios. En un trozo de hierro común apuntan en direcciones al azar, y por eso el conjunto pierde su fuerza magnética.", fuentes=["dupage-magnetismo", "boise-dominios"]),
   card("c6", "pregunta", pregunta="La aguja de una brújula es un imán. ¿Por qué se orienta siempre de la misma forma?", correctaId="a", opciones=[
     ("a", "Porque la Tierra se comporta como un imán gigante", "¡Así es! La Tierra ejerce una fuerza sobre todos los imanes de su superficie."),
     ("b", "Porque la empuja el viento", "No: la brújula funciona igual sin viento. La orienta la Tierra, que se comporta como un imán gigante."),
     ("c", "Porque la atrae la Luna", "No: la orienta la Tierra, que se comporta como un imán gigante.")], fuentes=["brit-iman", "dupage-magnetismo"]),
   card("c7", "revelar", titulo="La Tierra, un imán", texto="¿A qué se parece el campo magnético de la Tierra?",
        revelado="Se parece al de un imán de barra simple, como si hubiera uno dentro del planeta.", fuentes=["nrcan-campo"]),
   card("c8", "dato", texto="Hace siglos ya se conocían rocas que atraían el hierro por sí solas. Se las llamaba piedras imán.", fuentes=["brit-iman"])],
  ("El imán", ["Un imán tiene polo norte y polo sur: los distintos se atraen y los iguales se rechazan.",
               "Atrae con fuerza al hierro, al cobalto y al níquel; la mayoría de los materiales casi no responde.",
               "La Tierra se comporta como un imán gigante, y por eso se orienta la brújula."]),
  [src("brit-iman", "Encyclopaedia Britannica (Britannica Kids)", "Magnet and Magnetism", "https://kids.britannica.com/students/article/magnet-and-magnetism/275612", "Introducción; secciones Magnetic Poles y Magnetism and Electricity",
       ["La fuerza se llama magnetismo y los objetos que la ejercen son imanes", "Los polos iguales se rechazan y los distintos se atraen", "Si una barra imantada se corta por la mitad, cada mitad se vuelve un imán completo", "El hierro, el cobalto y el níquel son atraídos con fuerza en un campo magnético", "La mayoría de los materiales, como madera, cobre, aire y agua, no parecen responder a los imanes permanentes", "La Tierra es un imán gigante que ejerce una fuerza sobre todos los imanes de su superficie", "Esas rocas se llamaban piedras imán (lodestones)"],
       ["c1", "c2", "c3", "c4", "c6", "c8"], HOY),
   src("dupage-magnetismo", "College of DuPage (Pressbooks), Conceptual Physics", "24. Magnetism", "https://cod.pressbooks.pub/physics1100/chapter/magnetism/", "Capítulo 24",
       ["Al partir un imán en dos, cada trozo tiene su propio polo norte y sur", "La Tierra se comporta como un gran imán de barra", "Una brújula es un imán equilibrado sobre un pivote", "Las regiones se llaman dominios magnéticos; en una barra de hierro común están orientados al azar"],
       ["c3", "c5", "c6"], HOY),
   src("boise-dominios", "Boise State University", "Questions by Kids: What are magnets made of and how do they work?", "https://www.boisestate.edu/news/2025/09/08/questions-by-kids-what-are-magnets-made-of-and-how-do-they-work/", "Texto principal",
       ["Se llaman dominios magnéticos", "Si los dominios apuntan en direcciones distintas, el trozo de hierro pierde su fuerza magnética"],
       ["c5"], HOY),
   src("nrcan-campo", "Gobierno de Canadá, Natural Resources Canada", "Earth's magnetic field", "https://www.geomag.nrcan.gc.ca/mag_fld/default-en.php", "Texto principal",
       ["El campo magnético de la Tierra se parece al de un imán de barra simple", "Los polos están en los extremos del imán, donde el campo es más intenso"],
       ["c2", "c7"], HOY)]))

# =================================================================== 26-11 vacuna-protege (salud)
L = "vacuna-protege"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Una vacuna y un escudo frente a un germen: el cuerpo aprende a defenderse antes de enfermar",
   BG + A + syringe(70, 92, 1.1) + arrow(L, 120, 92, 160, 92, 3) + shield(200, 92, 1.3) + germ(272, 92, 14) +
   text(160, 176, "defenderse de un germen nuevo", 16)),
 "c2": svg("Una vacuna lleva partes debilitadas o inactivas de un germen, o las instrucciones para fabricarlas; el cuerpo aprende sin enfermar",
   BG + A + germ(54, 60, 12, "as-svg__soft") + text(54, 104, "partes", 15) + text(54, 122, "debilitadas", 15) +
   box(110, 42, 100, 40, "as-svg__soft", 6) + text(160, 60, "instrucciones", 15) + line(124, 70, 196, 70, 'stroke-dasharray="6 4"') +
   arrow(L, 160, 100, 160, 130, 3) + shield(250, 70, 1.0) + text(250, 124, "aprende", 15) +
   text(160, 160, "el cuerpo aprende", 16) + text(160, 182, "sin pasar por la enfermedad", 16)),
 "c4": svg("Una célula de memoria reconoce al germen la segunda vez y responde más rápido y con más fuerza",
   BG + A + disc(80, 92, 40, "as-svg__warm") + text(80, 98, "memoria", 15) + arrow(L, 124, 92, 196, 92, 4) + germ(234, 92, 16) +
   antibody(196, 64, 1, 40) + antibody(204, 124, 1, 140) +
   text(160, 160, "la segunda vez:", 16) + text(160, 182, "más rápido y con más fuerza", 16)),
 "c5": svg("Una línea de tiempo: la protección tarda en formarse y algunas vacunas necesitan varias dosis, separadas por semanas o meses",
   BG + line(30, 110, 290, 110, 'stroke-width="2"') + syringe(66, 80, 0.6) + syringe(160, 80, 0.6) +
   text(66, 136, "dosis", 15) + text(160, 136, "dosis", 15) + text(254, 136, "…", 18) +
   text(113, 104, "semanas", 15, muted=True) + text(207, 104, "o meses", 15, muted=True) +
   text(160, 40, "la protección toma tiempo", 17) + text(160, 180, "algunas vacunas: varias dosis", 16)),
 "c7": svg("Ninguna vacuna protege al 100%, pero cuando mucha gente está vacunada al germen le cuesta circular",
   BG + "".join(shield(40 + 40 * i, 72, 0.55, "as-svg__warm" if i != 3 else "as-svg__soft") for i in range(7)) +
      text(160, 134, "ninguna protege al 100%", 16) + text(160, 164, "con muchos vacunados,", 15) + text(160, 184, "al germen le cuesta circular", 15)),
 "c8": svg("Una vaca: la palabra vacuna viene del latín vacca, que significa vaca",
   BG + shape("M70 80 L190 80 Q206 80 206 96 L206 120 L70 120 Q56 120 56 104 L56 96 Q56 80 70 80 Z", "as-svg__warm") +
   disc(222, 84, 22, "as-svg__warm") + disc(84, 96, 8, "as-svg__label") + disc(150, 104, 10, "as-svg__label") +
   line(76, 120, 76, 150, 'stroke-width="4"') + line(100, 120, 100, 150, 'stroke-width="4"') + line(170, 120, 170, 150, 'stroke-width="4"') + line(194, 120, 194, 150, 'stroke-width="4"') +
   line(212, 64, 206, 54) + line(234, 64, 240, 54) +
   text(160, 40, "vacca = vaca", 18) + text(160, 182, "de ahí viene «vacuna»", 16)),
}
LOTE.append(lesson(L, "Salud", "salud",
  "¿Cómo protege una vacuna?", "Un ensayo para el sistema inmune, sin pasar por la enfermedad.",
  [card("c1", "portada", titulo="¿Cómo protege una vacuna?", texto="Una vacuna enseña al cuerpo a defenderse de un germen antes de encontrarlo. ¿Cómo lo logra?", fuentes=["oms-vacunas"]),
   card("c2", "idea", titulo="Un ensayo sin enfermedad", texto="Las vacunas contienen partes debilitadas o inactivas de un germen, o las instrucciones para fabricarlas. Así el cuerpo aprende a defenderse sin pasar por la enfermedad.", fuentes=["oms-vacunas", "cdc-vacunas"]),
   card("c3", "pregunta", pregunta="¿Qué son los anticuerpos?", correctaId="a", opciones=[
     ("a", "Proteínas que identifican y neutralizan sustancias extrañas", "¡Exacto! Los producen los glóbulos blancos, y cada uno reconoce un blanco específico."),
     ("b", "Gérmenes debilitados", "No: eso es parte de algunas vacunas. Los anticuerpos son proteínas que fabrica el cuerpo."),
     ("c", "Un tipo de vitamina", "No: son proteínas que fabrican los glóbulos blancos para identificar y neutralizar sustancias extrañas.")], fuentes=["cdc-vacunas", "oms-vacunas"]),
   card("c4", "idea", titulo="El cuerpo recuerda", texto="Después de la vacuna, el cuerpo guarda células de memoria. Si más adelante aparece el germen real, responde más rápido y con más fuerza.", fuentes=["oms-vacunas"]),
   card("c5", "idea", titulo="Toma tiempo", texto="La protección no es inmediata: el sistema inmune necesita tiempo para producir anticuerpos. Algunas vacunas requieren varias dosis, separadas por semanas o meses.", fuentes=["oms-vacunas"]),
   card("c6", "pregunta", pregunta="¿Cómo pueden las vacunas proteger también a quienes no pueden vacunarse?", correctaId="b", opciones=[
     ("a", "Porque la vacuna se contagia de una persona a otra", "No: lo que ocurre es que el germen tiene menos personas por donde pasar."),
     ("b", "Cuando mucha gente está vacunada, al germen le cuesta circular", "¡Así es! Eso protege también a quienes no pueden vacunarse."),
     ("c", "No pueden protegerlos de ninguna forma", "Sí pueden: cuando mucha gente está vacunada, al germen le cuesta circular.")], fuentes=["oms-vacunas"]),
   card("c7", "revelar", titulo="¿Protege al 100%?", texto="¿Una vacuna garantiza que nunca te enfermarás?",
        revelado="No. La OMS indica que ninguna vacuna protege al 100%. Aun así, cuando mucha gente está vacunada, al germen le cuesta circular.", fuentes=["oms-vacunas"]),
   card("c8", "dato", texto="La palabra vacuna viene del latín vacca, que significa vaca. En 1796, el médico inglés Edward Jenner usó material de la viruela de las vacas para proteger contra la viruela.", fuentes=["cdc-etimologia"])],
  ("La vacuna", ["Una vacuna lleva partes debilitadas o inactivas de un germen, o las instrucciones para fabricarlas.",
                 "El cuerpo aprende sin enfermar y guarda memoria: si el germen aparece, responde más rápido.",
                 "La protección toma tiempo, a veces requiere varias dosis, y crece cuando mucha gente se vacuna."]),
  [src("oms-vacunas", "Organización Mundial de la Salud", "How do vaccines work?", "https://www.who.int/news-room/feature-stories/detail/how-do-vaccines-work", "Secciones The body's natural response, How vaccines help fight disease y Herd immunity",
       ["Las vacunas contienen partes debilitadas o inactivas de un organismo (antígeno); las más nuevas contienen las instrucciones (ADN o ARN) para producirlo", "La versión debilitada no causa la enfermedad en quien recibe la vacuna", "Cada anticuerpo está entrenado para reconocer un antígeno específico", "El sistema inmune necesita tiempo para responder y producir anticuerpos", "Se crean células de memoria que permiten responder más rápido ante una nueva exposición", "Algunas vacunas requieren varias dosis, separadas por semanas o meses", "Cuando mucha gente en una comunidad está vacunada, al patógeno le cuesta circular; esto protege a quienes no pueden vacunarse", "Ninguna vacuna da 100% de protección"],
       ["c1", "c2", "c3", "c4", "c5", "c6", "c7"], HOY),
   src("cdc-vacunas", "Centros para el Control y la Prevención de Enfermedades (CDC, Estados Unidos)", "Explaining How Vaccines Work", "https://www.cdc.gov/vaccines/basics/explaining-how-vaccines-work.html", "Secciones Vaccines work by imitating an infection y Many vaccines require more than one dose",
       ["El antígeno puede ser bacterias o virus debilitados o muertos, o partes de su superficie o de su material genético", "Las vacunas ayudan al cuerpo a aprender a defenderse sin los peligros de una infección completa", "Los anticuerpos son proteínas producidas por los glóbulos blancos para identificar y neutralizar sustancias extrañas"],
       ["c2", "c3"], HOY),
   src("cdc-etimologia", "CDC, revista Emerging Infectious Diseases, vol. 17, n.° 4 (abril de 2011)", "Etymologia: Variola and Vaccination", "https://wwwnc.cdc.gov/eid/article/17/4/ET-1704_article", "Sección Vaccination",
       ["Del latín vacca, vaca", "El médico inglés Edward Jenner acuñó el término vacunación en 1796", "Jenner usó material de lesiones de viruela de las vacas para proteger contra la viruela"],
       ["c8"], HOY)]))

# =================================================================== 27-11 interes-compuesto (economía)
L = "interes-compuesto"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Dos montones de monedas que crecen con el tiempo, uno más que otro: hay dos formas de calcular el interés",
   BG + A + coin_stack(50, 160, 4) + coin_stack(100, 160, 5) + coin_stack(150, 160, 6) +
   coin_stack(200, 160, 4, cls="as-svg__fill") + coin_stack(240, 160, 6, cls="as-svg__fill") + coin_stack(280, 160, 9, cls="as-svg__fill") +
   arrow(L, 40, 182, 300, 182, 2) + text(160, 32, "dos formas de calcular el interés", 15) + text(116, 196, "tiempo", 15, muted=True)),
 "c2": svg("Interés simple: con 100.000 pesos al 10% anual, cada año se ganan los mismos 10.000 pesos",
   BG + box(30, 34, 90, 120, "as-svg__warm", 6) + text(75, 88, "$100.000", 16) + text(75, 110, "inicial", 15) +
   "".join(box(140 + 56 * i, 74, 46, 40, "as-svg__fill", 6) + text(163 + 56 * i, 100, "+10", 15) + text(163 + 56 * i, 134, f"año {i + 1}", 15) for i in range(3)) +
   text(222, 54, "en miles de pesos", 15, muted=True) + text(160, 184, "siempre sobre el monto inicial", 16)),
 "c3": svg("Interés compuesto: el interés de cada período se suma al capital y ese total es la base del período siguiente",
   BG + A + box(20, 70, 80, 50, "as-svg__warm", 6) + text(60, 100, "capital", 15) + box(100, 70, 30, 50, "as-svg__fill", 0) +
   arrow(L, 140, 95, 170, 95, 3) +
   box(180, 64, 110, 62, "as-svg__warm", 6) + text(235, 92, "nueva base", 15) + text(235, 112, "con interés", 15) +
   text(160, 40, "el interés se suma al capital", 16) + text(160, 170, "y gana interés después", 16)),
 "c5": svg("En una deuda impaga, se cobra interés sobre el saldo y sobre los intereses anteriores no pagados: la deuda crece",
   BG + A + box(30, 40, 160, 36, "as-svg__warm", 6) + text(110, 64, "saldo impago", 15) +
   box(30, 84, 160, 30, "as-svg__fill", 6) + text(110, 104, "intereses no pagados", 15) +
   arrow(L, 204, 78, 236, 78, 3) + box(250, 70, 18, 56, "as-svg__fill", 3) + box(274, 30, 18, 96, "as-svg__fill", 3) + text(270, 20, "deuda", 15) +
   text(160, 156, "se cobra interés sobre ambos", 16) + text(160, 180, "y la deuda crece", 16)),
 "c7": svg("La regla del 72: 72 dividido por la tasa anual da los años aproximados para duplicar; al 12%, unos 6 años",
   BG + box(40, 40, 240, 50, "as-svg__warm", 8) + text(160, 72, "72 ÷ tasa anual ≈ años", 18) +
   text(160, 130, "al 12%: unos 6 años", 17) + text(160, 156, "al 2%: unos 36 años", 17) + text(160, 186, "es una aproximación", 15, muted=True)),
 "c8": svg("Al 8% anual el dinero se duplica cerca de cada 9 años: en 36 años, cuatro veces",
   BG + "".join(f'<rect x="{38 + 52 * i}" y="{160 - 7 * 2 ** i}" width="38" height="{7 * 2 ** i}" class="as-svg__fill"/><rect x="{38 + 52 * i}" y="{160 - 7 * 2 ** i}" width="38" height="{7 * 2 ** i}" class="as-svg__ink"/>' +
                text(57 + 52 * i, 182, f"{9 * i}", 15) for i in range(5)) +
   text(160, 196, "años", 15, muted=True) + text(100, 34, "al 8% anual:", 16) + text(100, 54, "se duplica 4 veces", 16)),
}
LOTE.append(lesson(L, "Economía cotidiana", "economia",
  "¿Qué es el interés compuesto?", "Cuando el interés también gana interés, el tiempo hace una gran diferencia.",
  [card("c1", "portada", titulo="¿Qué es el interés compuesto?", texto="Al ahorrar o al endeudarse se pagan intereses. Hay dos formas de calcularlos, y con el tiempo la diferencia puede ser grande.", fuentes=["cmf-simple", "cmf-compuesto", "stl-compuesto"]),
   card("c2", "idea", titulo="Interés simple", texto="El interés simple se calcula solo sobre el monto inicial. Con $100.000 al 10% anual, ganas $10.000 cada año.", fuentes=["cmf-simple"]),
   card("c3", "idea", titulo="Interés sobre interés", texto="En el interés compuesto, el interés de cada período se suma al capital. Ese nuevo total es la base para calcular el interés siguiente.", fuentes=["cmf-compuesto", "stl-compuesto"]),
   card("c4", "pregunta", pregunta="Depositas $100.000 al 10% anual con interés compuesto. ¿Cuánto tienes después de 2 años?", correctaId="b", opciones=[
     ("a", "$120.000", "Eso sería con interés simple. Con interés compuesto, el segundo año ganas el 10% de $110.000."),
     ("b", "$121.000", "¡Exacto! Primer año: $110.000. Segundo año: $110.000 más el 10% de $110.000 ($11.000)."),
     ("c", "$200.000", "No: eso sería duplicar el dinero en dos años. Al 10% anual se llega a $121.000.")], fuentes=["cmf-compuesto"]),
   card("c5", "idea", titulo="También en las deudas", texto="El interés compuesto también corre en contra: en una deuda, se cobra interés sobre el saldo impago y sobre los intereses anteriores no pagados. Así puede crecer una deuda de tarjeta de crédito.", fuentes=["stl-compuesto"]),
   card("c6", "pregunta", pregunta="Según la CMF, ¿qué hace que el interés compuesto rinda más para quien ahorra?", correctaId="a", opciones=[
     ("a", "Que el interés se calcule y se sume con más frecuencia", "¡Así es! Mientras más frecuente es el cálculo, mayor es el interés efectivo."),
     ("b", "Que el depósito se haga en billetes nuevos", "No: lo que importa es cada cuánto se calcula y se suma el interés."),
     ("c", "Nada: rinde siempre igual que el interés simple", "No: al sumar el interés al capital, rinde más; y más aún si se calcula con más frecuencia.")], fuentes=["cmf-compuesto"]),
   card("c7", "revelar", titulo="La regla del 72", texto="¿Hay una forma rápida de saber cuánto demora en duplicarse un ahorro?",
        revelado="Sí, aproximada: divide 72 por la tasa de interés anual. Al 12%, el dinero se duplica en unos 6 años; al 2%, en unos 36.", fuentes=["stl-compuesto"]),
   card("c8", "dato", texto="Al 8% anual, el dinero se duplica cerca de cada 9 años. En 36 años se duplica cuatro veces.", fuentes=["stl-compuesto"])],
  ("El interés compuesto", ["El interés simple se calcula solo sobre el monto inicial.",
                            "El compuesto suma cada interés al capital, así que el interés también gana interés.",
                            "Funciona a favor al ahorrar y en contra en las deudas impagas, y su efecto crece con el tiempo."]),
  [src("cmf-simple", "Comisión para el Mercado Financiero (CMF Educa)", "Interés simple", "https://www.cmfchile.cl/educa/621/w3-propertyvalue-1649.html", "Glosario",
       ["El interés simple es aquel que se calcula únicamente sobre la inversión inicial", "Cálculo propio: el 10% de $100.000 es $10.000"],
       ["c1", "c2"], HOY),
   src("cmf-compuesto", "Comisión para el Mercado Financiero (CMF Educa)", "Interés compuesto", "https://www.cmfchile.cl/educa/621/w3-propertyvalue-1208.html", "Glosario",
       ["En cada período de cálculo el interés se acumula al capital", "Esa cifra sirve de base para calcular los intereses del período siguiente", "El interés efectivo para el acreedor es tanto mayor cuanto más frecuentemente se haga el cálculo", "Cálculos propios: $100.000 × 1,10 = $110.000; $110.000 × 1,10 = $121.000; con interés simple serían $100.000 + 2 × $10.000 = $120.000"],
       ["c1", "c3", "c4", "c6"], HOY),
   src("stl-compuesto", "Federal Reserve Bank of St. Louis (Open Vault)", "How Does Compound Interest Work?", "https://www.stlouisfed.org/open-vault/2018/september/how-compound-interest-works", "Texto principal",
       ["Para quien ahorra, el interés compuesto es ganar interés sobre el capital original y sobre el interés generado", "En una deuda, el interés se calcula sobre el saldo impago y sobre los intereses anteriores no pagados; así puede crecer una deuda de tarjeta de crédito", "Regla del 72: dividir 72 por la tasa de interés; al 2% se duplica en unos 36 años y al 12% en unos 6", "Al 8%, el dinero se duplica cerca de cada 9 años; en 36 años se duplica cuatro veces", "Mientras antes se empieza a invertir, más tiempo tiene el dinero para crecer"],
       ["c1", "c3", "c5", "c7", "c8"], HOY)]))

# =================================================================== 28-11 arcoiris-colores (física)
L = "arcoiris-colores"; A = arrow_def(L)
def rainbow(cx, cy, r, w=9, order=("as-svg__sun", "as-svg__soft", "as-svg__sun", "as-svg__soft")):
    return "".join(arc_band(cx, cy, r - i * w, w, c) for i, c in enumerate(order))
VIS[L] = {
 "c1": svg("Un arcoíris después de la lluvia: la luz del Sol se ve blanca, pero el arco es de colores",
   BG + rainbow(170, 170, 120) + sun(48, 46, 14) + drop(270, 50, 0.5) + drop(292, 74, 0.5) + drop(250, 82, 0.5) +
   text(160, 194, "¿de dónde salen los colores?", 16)),
 "c2": svg("La luz blanca del Sol es una mezcla de muchos colores",
   BG + A + sun(56, 96, 22) + arrow(L, 92, 96, 150, 96, 3) + text(120, 84, "blanca", 15) +
   "".join(line(170, 96, 290, 50 + 23 * i, 'stroke-width="5"') for i in range(5)) +
   "".join(f'<line x1="170" y1="96" x2="290" y2="{50 + 23 * i}" class="{c}"/>' for i, c in enumerate(("as-svg__warmline", "as-svg__coolline", "as-svg__warmline", "as-svg__coolline", "as-svg__warmline"))) +
   text(160, 176, "una mezcla de muchos colores", 17)),
 "c3": svg("La luz entra en una gota, se desvía, rebota en el fondo y vuelve a salir; cada color se desvía distinto y se separan",
   BG + A + disc(170, 96, 62, "as-svg__soft") +
   arrow(L, 30, 70, 116, 70, 3) + line(116, 70, 226, 120, 'stroke-width="2"') + line(226, 120, 140, 148, 'stroke-width="2"') +
   arrow(L, 140, 148, 60, 172, 2) + arrow(L, 136, 144, 70, 150, 2) +
   text(64, 58, "entra", 15) + text(268, 128, "rebota", 15) + text(100, 192, "salen separados", 15) +
   text(160, 28, "dentro de una gota", 16)),
 "c5": svg("En el arcoíris principal el rojo queda arriba, por fuera, y el violeta abajo, por dentro",
   BG + A + rainbow(160, 176, 130, 12) + arrow(L, 40, 32, 64, 60, 2) + text(40, 24, "rojo: arriba", 15, anchor="start") +
   arrow(L, 160, 134, 160, 100, 2) + text(160, 152, "violeta: abajo,", 15) + text(160, 170, "por dentro", 15)),
 "c7": svg("Un segundo arco con los colores en orden inverso: rojo abajo y violeta arriba",
   BG + rainbow(160, 190, 150, 9) + rainbow(160, 190, 104, 9) +
   text(160, 162, "afuera:", 15) + text(160, 182, "orden inverso", 15)),
 "c8": svg("Un arcoíris completo es un círculo: desde el suelo se ve una parte y desde un avión se puede ver entero",
   BG + f'<circle cx="80" cy="100" r="50" class="as-svg__coolline"/><circle cx="80" cy="100" r="42" class="as-svg__warmline"/>' +
   text(80, 106, "círculo", 15) + text(80, 180, "desde un avión", 15) +
   '<path d="M190 140 A50 50 0 0 1 290 140" class="as-svg__coolline"/><path d="M198 140 A42 42 0 0 1 282 140" class="as-svg__warmline"/>' +
   line(180, 140, 300, 140, 'stroke-width="2"') + text(240, 180, "desde el suelo", 15)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Por qué el arcoíris tiene esos colores?", "La luz blanca del Sol se separa dentro de las gotas de lluvia.",
  [card("c1", "portada", titulo="¿Por qué el arcoíris tiene esos colores?", texto="La luz del Sol se ve blanca, pero con lluvia a veces aparece un arco de colores. ¿De dónde salen?", fuentes=["nesdis-arcoiris"]),
   card("c2", "idea", titulo="La luz blanca es una mezcla", texto="La luz del Sol está formada por muchos colores. Juntos, los vemos blancos.", fuentes=["nesdis-arcoiris", "nws-arcoiris"]),
   card("c3", "idea", titulo="Dentro de cada gota", texto="Al entrar en una gota de agua, la luz se desvía un poco, rebota en el fondo de la gota y vuelve a salir. Cada color se desvía distinto, así que los colores se separan.", fuentes=["nesdis-arcoiris", "nws-arcoiris"]),
   card("c4", "pregunta", pregunta="Para ver un arcoíris, ¿dónde debe estar el Sol?", correctaId="a", opciones=[
     ("a", "Detrás de ti, con la lluvia al frente", "¡Exacto! El Sol a la espalda y las gotas delante."),
     ("b", "Frente a ti, detrás de la lluvia", "No: el Sol debe quedar a tu espalda y la lluvia delante."),
     ("c", "Justo encima de tu cabeza", "No: si el Sol está muy alto no se ve arcoíris. Debe estar a tu espalda.")], fuentes=["met-arcoiris", "nws-arcoiris"]),
   card("c5", "idea", titulo="Un orden fijo", texto="En el arcoíris principal, el rojo queda arriba, por fuera del arco, y el violeta abajo, por dentro.", fuentes=["nesdis-arcoiris"]),
   card("c6", "pregunta", pregunta="¿Qué pasa si el Sol está a más de 42 grados sobre el horizonte?", correctaId="b", opciones=[
     ("a", "El arcoíris se ve más grande", "No: con el Sol tan alto, no se ve arcoíris."),
     ("b", "No se ve arcoíris", "¡Así es! El Sol debe estar bajo, a menos de 42 grados sobre el horizonte."),
     ("c", "Se ve solo el color rojo", "No: con el Sol tan alto, no se ve arcoíris.")], fuentes=["nws-arcoiris", "met-arcoiris"]),
   card("c7", "revelar", titulo="Arcoíris doble", texto="A veces aparece un segundo arco. ¿Qué tiene de especial?",
        revelado="Sus colores van en orden inverso: el rojo abajo y el violeta arriba.", fuentes=["nesdis-arcoiris", "nws-arcoiris"]),
   card("c8", "dato", texto="Un arcoíris completo es en realidad un círculo. Desde el suelo vemos solo una parte, pero desde un avión, en las condiciones adecuadas, se puede ver entero.", fuentes=["nesdis-arcoiris"])],
  ("El arcoíris", ["La luz blanca del Sol es una mezcla de muchos colores.",
                   "En cada gota, la luz se desvía, rebota y sale; cada color se desvía distinto y se separan.",
                   "Para verlo, el Sol debe estar bajo y a tu espalda, con la lluvia al frente."]),
  [src("nesdis-arcoiris", "NOAA, National Environmental Satellite, Data, and Information Service (NESDIS)", "What Causes a Rainbow?", "https://www.nesdis.noaa.gov/about/k-12-education/optical-phenomena/what-causes-rainbow", "Texto completo",
       ["La luz del Sol está formada por muchas longitudes de onda o colores", "Al entrar en la gota la luz se desvía (se refracta), rebota en el fondo de la gota y sale", "Algunas longitudes de onda se desvían más que otras", "El violeta queda abajo y el rojo arriba", "En el arco secundario el orden se invierte: rojo abajo y violeta arriba", "Un arcoíris completo es un círculo; desde el suelo vemos solo una parte", "Desde un avión, en las condiciones adecuadas, se puede ver el círculo completo"],
       ["c1", "c2", "c3", "c5", "c7", "c8"], HOY),
   src("nws-arcoiris", "NOAA, National Weather Service", "How Do Rainbows Form?", "https://www.weather.gov/fgz/Rainbow", "Secciones What is a rainbow?, What makes the bow? y What makes a double rainbow?",
       ["Los colores que forman la luz blanca tienen longitudes de onda algo distintas", "Cada color se separa un poco de los demás al refractarse y reflejarse en la gota", "Hay que estar con el Sol a la espalda y la lluvia al frente", "Si el Sol está a más de 42° sobre el horizonte, no se ve arcoíris", "En el arcoíris doble los colores están invertidos respecto del principal"],
       ["c2", "c3", "c4", "c6", "c7"], HOY),
   src("met-arcoiris", "Met Office (servicio meteorológico del Reino Unido)", "How are rainbows formed?", "https://www.metoffice.gov.uk/learning/optics/rainbows/how-are-rainbows-formed", "Secciones The effect of light hitting a raindrop y Seeing the rainbow",
       ["El Sol debe estar detrás del observador", "La lluvia u otra fuente de gotas debe estar delante del observador", "El Sol debe estar bajo, a menos de 42° sobre el horizonte"],
       ["c4", "c6"], HOY)]))

# =================================================================== 29-11 plantas-luz (biología)
L = "plantas-luz"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Una planta bajo el Sol: fabrica su propio alimento usando la luz",
   BG + A + sun(60, 50, 18) + arrow(L, 86, 70, 140, 104, 3) + plant(190, 170, 80) + line(140, 170, 240, 170, 'stroke-width="2"') +
   text(160, 194, "fabrica su propio alimento", 16)),
 "c2": svg("Energía del Sol, dióxido de carbono del aire y agua del suelo entran; salen azúcar y oxígeno",
   BG + A + box(110, 70, 100, 60, "as-svg__fill", 10) + text(160, 98, "planta", 16) + text(160, 118, "fabrica", 15) +
   text(52, 46, "luz del Sol", 15) + text(52, 106, "dióxido de", 15) + text(52, 124, "carbono", 15) + text(52, 170, "agua", 15) +
   arrow(L, 82, 54, 112, 76, 2) + arrow(L, 92, 110, 108, 104, 2) + arrow(L, 78, 164, 112, 124, 2) +
   arrow(L, 212, 86, 244, 70, 2) + arrow(L, 212, 116, 244, 134, 2) + text(272, 66, "azúcar", 16) + text(272, 146, "oxígeno", 16)),
 "c3": svg("El agua entra por las raíces y sube; el dióxido de carbono entra por pequeños poros, los estomas",
   BG + A + line(20, 130, 300, 130, 'stroke-width="2"') + plant(100, 130, 76) + roots(100, 130) +
   arrow(L, 100, 180, 100, 140, 2) + text(48, 176, "agua", 15) + text(48, 194, "por las raíces", 15, anchor="start") +
   disc(236, 70, 30, "as-svg__soft") + '<ellipse cx="236" cy="70" rx="12" ry="6" class="as-svg__ink"/>' +
   text(236, 120, "estoma", 15) + arrow(L, 270, 34, 250, 54, 2) + text(220, 24, "dióxido de carbono", 15) + line(124, 70, 204, 70, 'stroke-dasharray="3 4"')),
 "c5": svg("La luz se transforma en energía química, guardada en azúcares y almidón",
   BG + A + sun(56, 96, 22) + arrow(L, 92, 96, 140, 96, 3) +
   box(150, 60, 130, 72, "as-svg__warm", 10) + text(215, 90, "energía química", 15) + text(215, 112, "azúcar y almidón", 15) +
   text(56, 150, "luz", 16) + text(160, 180, "de luz a alimento", 17)),
 "c7": svg("Cerca de la mitad del oxígeno que se produce en la Tierra viene del océano, cuya superficie está llena de plancton",
   BG + box(30, 40, 260, 30, "as-svg__soft", 6) + '<rect x="30" y="40" width="130" height="30" rx="6" class="as-svg__cool"/>' + line(160, 40, 160, 70) +
   text(95, 92, "océano", 15) + text(225, 92, "resto", 15) + text(160, 28, "producción de oxígeno (aprox.)", 15) +
   waves(30, 290, 130, 6, 26) + "".join(f'<circle cx="{x}" cy="{y}" r="3" class="as-svg__fill"/>' for x, y in ((60, 146), (100, 152), (140, 144), (190, 150), (230, 146), (270, 152))) +
   text(160, 182, "plancton que hace fotosíntesis", 15)),
 "c8": svg("Una gota con plancton invisible a simple vista junto a un árbol enorme: el plancton produce más oxígeno",
   BG + drop(70, 110, 1.6, "as-svg__soft") + "".join(f'<circle cx="{x}" cy="{y}" r="2" class="as-svg__fill"/>' for x, y in ((60, 116), (74, 108), (82, 122), (66, 130))) +
   text(70, 170, "invisible", 15) + tree(230, 168, "as-svg__fill", 30) + text(230, 190, "secuoya", 15) +
   text(150, 40, "más oxígeno que", 15) + text(150, 60, "las secuoyas más grandes", 15)),
}
LOTE.append(lesson(L, "Biología", "biologia",
  "¿Qué hacen las plantas con la luz del Sol?", "Con luz, aire y agua, fabrican su propio alimento y liberan oxígeno.",
  [card("c1", "portada", titulo="¿Qué hacen las plantas con la luz del Sol?", texto="Las plantas fabrican su propio alimento, y para eso usan la energía del Sol.", fuentes=["osu-crecimiento"]),
   card("c2", "idea", titulo="La receta", texto="Con energía del Sol, dióxido de carbono del aire y agua del suelo, la planta fabrica azúcar. El oxígeno queda como subproducto.", fuentes=["osu-crecimiento"]),
   card("c3", "idea", titulo="Por dónde entra", texto="El agua entra por las raíces y sube por la planta. El dióxido de carbono entra por pequeños poros llamados estomas.", fuentes=["osu-crecimiento"]),
   card("c4", "pregunta", pregunta="¿Qué hace verdes a las hojas?", correctaId="a", opciones=[
     ("a", "La clorofila", "¡Exacto! La clorofila es el pigmento que hace verdes a las hojas."),
     ("b", "El agua", "No: el verde viene de un pigmento, la clorofila."),
     ("c", "El oxígeno", "No: el oxígeno es lo que la planta libera. El verde viene de la clorofila.")], fuentes=["osu-crecimiento"]),
   card("c5", "idea", titulo="De luz a alimento", texto="La fotosíntesis transforma la energía de la luz en energía química. Esa energía queda guardada en azúcares y en almidón.", fuentes=["brit-fotosintesis"]),
   card("c6", "pregunta", pregunta="¿Qué pasaría con el aire de la Tierra sin fotosíntesis?", correctaId="a", opciones=[
     ("a", "Quedaría casi sin oxígeno", "¡Así es! Según la Enciclopedia Británica, la atmósfera quedaría casi sin oxígeno."),
     ("b", "Tendría más oxígeno", "No: la fotosíntesis es la que devuelve oxígeno al aire."),
     ("c", "Nada cambiaría", "Sí cambiaría: la atmósfera quedaría casi sin oxígeno.")], fuentes=["brit-fotosintesis"]),
   card("c7", "revelar", titulo="¿Solo en tierra firme?", texto="¿El oxígeno de la Tierra sale solo de bosques y jardines?",
        revelado="No. Se estima que cerca de la mitad del oxígeno que se produce en la Tierra viene del océano. Su superficie está llena de plancton que hace fotosíntesis.", fuentes=["noaa-oxigeno"]),
   card("c8", "dato", texto="Ese plancton es invisible a simple vista, pero produce más oxígeno que las secuoyas más grandes.", fuentes=["noaa-oxigeno"])],
  ("La fotosíntesis", ["Con luz del Sol, dióxido de carbono y agua, las plantas fabrican azúcar y liberan oxígeno.",
                       "La clorofila hace verdes a las hojas; el agua entra por las raíces y el aire por los estomas.",
                       "Sin fotosíntesis el aire quedaría casi sin oxígeno; cerca de la mitad se produce en el océano."]),
  [src("osu-crecimiento", "Oregon State University Extension Service", "Plant growth and development", "https://extension.oregonstate.edu/gardening/vegetables/plant-growth-development", "Sección Photosynthesis",
       ["Para producir alimento, la planta necesita energía del Sol, dióxido de carbono del aire y agua del suelo", "Dióxido de carbono + agua + luz solar = azúcar + oxígeno; el oxígeno es un subproducto", "La clorofila, el pigmento que hace verdes a las hojas, está en los cloroplastos", "El agua entra por las raíces y sube por el xilema", "El dióxido de carbono entra a la planta por los estomas"],
       ["c1", "c2", "c3", "c4"], HOY),
   src("brit-fotosintesis", "Encyclopaedia Britannica", "Photosynthesis", "https://www.britannica.com/science/photosynthesis", "General characteristics; Overall reaction of photosynthesis",
       ["La fotosíntesis transforma la energía de la luz en energía química", "Los carbohidratos, en especial el almidón y la sacarosa, son los principales productos orgánicos directos", "Sin fotosíntesis, la atmósfera de la Tierra quedaría casi sin oxígeno"],
       ["c5", "c6"], HOY),
   src("noaa-oxigeno", "NOAA, National Ocean Service", "How much oxygen comes from the ocean?", "https://oceanservice.noaa.gov/facts/ocean-oxygen.html", "Texto completo",
       ["Se estima que cerca de la mitad de la producción de oxígeno de la Tierra viene del océano", "La capa superficial del océano está llena de plancton fotosintético", "Aunque es invisible a simple vista, produce más oxígeno que las secuoyas más grandes"],
       ["c7", "c8"], HOY)]))

# =================================================================== 30-11 avion-vuela (física)
L = "avion-vuela"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Un avión en el aire: tiene peso, así que necesita una fuerza que venza ese peso",
   BG + A + plane(160, 80, 1.3) + arrow(L, 160, 120, 160, 168, 3) + text(196, 160, "peso", 16) +
   text(160, 192, "¿qué lo mantiene arriba?", 16)),
 "c2": svg("Las cuatro fuerzas sobre un avión: peso hacia la Tierra, sustentación que lo vence, resistencia del aire y empuje que la vence",
   BG + A + plane(160, 96, 1.0) + arrow(L, 160, 76, 160, 30, 3) + arrow(L, 160, 120, 160, 166, 3) +
   arrow(L, 92, 96, 40, 96, 3) + arrow(L, 228, 96, 284, 96, 3) +
   text(160, 22, "sustentación", 15) + text(160, 186, "peso", 15) + text(52, 124, "resistencia", 15) + text(270, 124, "empuje", 15)),
 "c3": svg("El ala desvía el aire hacia un lado y recibe una fuerza en el sentido contrario",
   BG + A + wing(80, 100, 160, 6) +
   '<path d="M20 70 C80 70 180 80 290 130" class="as-svg__coolline"/><path d="M20 126 C80 126 180 128 290 160" class="as-svg__coolline"/>' +
   arrow(L, 260, 140, 280, 166, 2) + text(250, 186, "aire desviado", 15) + arrow(L, 160, 84, 160, 36, 3) + text(160, 28, "fuerza contraria", 15)),
 "c5": svg("El ángulo de ataque es el ángulo entre el ala y la dirección del vuelo",
   BG + A + wing(70, 110, 170, -14) + line(70, 110, 260, 110, 'stroke-dasharray="5 5"') +
   '<path d="M190 110 A120 120 0 0 0 186 80" class="as-svg__ink" stroke-width="2"/>' +
   arrow(L, 40, 150, 120, 150, 2) + text(80, 172, "dirección del vuelo", 15) + text(228, 136, "ángulo de ataque", 15)),
 "c7": svg("Los motores generan el empuje, que vence la resistencia del aire",
   BG + A + box(110, 74, 100, 40, "as-svg__warm", 20) + box(200, 82, 18, 24, "as-svg__fill", 4) +
   arrow(L, 224, 94, 290, 94, 3) + arrow(L, 100, 94, 40, 94, 3) +
   text(258, 132, "empuje", 16) + text(64, 132, "resistencia", 16) + text(160, 60, "motor", 16) + text(160, 178, "el empuje vence la resistencia", 15)),
 "c8": svg("Un avión de cabeza junto a un signo de pregunta: la explicación del mismo tiempo no explica el vuelo invertido",
   BG + f'<g transform="rotate(180 160 92)">{plane(160, 92, 1.2)}</g>' + text(160, 40, "?", 18) +
   text(160, 168, "la explicación del «mismo tiempo»", 15) + text(160, 188, "no explica el vuelo de cabeza", 15)),
}
LOTE.append(lesson(L, "Física cotidiana", "fisica",
  "¿Cómo se mantiene un avión en el aire?", "Las alas desvían el aire, y el aire empuja las alas en sentido contrario.",
  [card("c1", "portada", titulo="¿Cómo se mantiene un avión en el aire?", texto="Un avión tiene peso, como todo. Para volar necesita una fuerza que venza ese peso. ¿De dónde sale?", fuentes=["nasa-fuerzas"]),
   card("c2", "idea", titulo="Cuatro fuerzas", texto="Sobre un avión actúan cuatro fuerzas: el peso, que tira hacia la Tierra; la sustentación, que lo vence; la resistencia del aire, que frena; y el empuje, que vence esa resistencia.", fuentes=["nasa-fuerzas"]),
   card("c3", "idea", titulo="El ala desvía el aire", texto="La sustentación aparece cuando el ala desvía el aire que pasa a su alrededor. El aire se desvía hacia un lado y el ala recibe una fuerza en el sentido contrario.", fuentes=["nasa-sustentacion"]),
   card("c4", "pregunta", pregunta="¿Puede un ala producir sustentación si el avión está detenido y no hay nada de viento?", correctaId="b", opciones=[
     ("a", "Sí, el ala la produce siempre", "No: sin movimiento entre el ala y el aire, no hay sustentación."),
     ("b", "No: sin movimiento entre el ala y el aire, no hay sustentación", "¡Exacto! La NASA lo resume así: sin movimiento, no hay sustentación."),
     ("c", "Sí, si los motores están encendidos", "No por sí solo: la sustentación necesita que el aire y el ala se muevan uno respecto del otro.")], fuentes=["nasa-sustentacion"]),
   card("c5", "idea", titulo="El ángulo importa", texto="El ángulo entre el ala y la dirección del vuelo se llama ángulo de ataque, y cambia mucho la sustentación. Si es demasiado grande, el ala pierde sustentación de golpe.", fuentes=["nasa-angulo"]),
   card("c6", "pregunta", pregunta="Una explicación popular dice que el aire de arriba y el de abajo del ala deben llegar al borde trasero al mismo tiempo. ¿Qué dice la NASA?", correctaId="c", opciones=[
     ("a", "Que es la explicación correcta", "No: la NASA la considera incorrecta."),
     ("b", "Que solo vale para aviones pequeños", "No: la NASA la considera incorrecta en general."),
     ("c", "Que es una de las explicaciones incorrectas más difundidas", "¡Así es! Parte de un supuesto que no corresponde a la realidad.")], fuentes=["nasa-incorrecta"]),
   card("c7", "revelar", titulo="¿Y los motores?", texto="Si las alas producen la sustentación, ¿para qué sirven los motores?",
        revelado="Generan el empuje: la fuerza que vence la resistencia del aire.", fuentes=["nasa-fuerzas"]),
   card("c8", "dato", texto="La explicación del «mismo tiempo» falla en algo más: según la NASA, tampoco explica cómo un avión puede volar de cabeza.", fuentes=["nasa-incorrecta"])],
  ("El vuelo de un avión", ["Sobre un avión actúan cuatro fuerzas: peso, sustentación, resistencia y empuje.",
                            "El ala desvía el aire y recibe una fuerza contraria; sin movimiento, no hay sustentación.",
                            "Los motores dan el empuje que vence la resistencia del aire."]),
  [src("nasa-fuerzas", "NASA Glenn Research Center", "Forces on an Airplane", "https://www.grc.nasa.gov/WWW/K-12/VirtualAero/BottleRocket/airplane/forces.html", "Texto completo",
       ["El peso es una fuerza dirigida siempre hacia el centro de la Tierra", "Para que un avión vuele hay que generar una fuerza que venza el peso: la sustentación", "El aire resiste el movimiento del avión; esa resistencia se llama arrastre", "Para vencer el arrastre, la mayoría de los aviones tiene un sistema de propulsión que genera empuje"],
       ["c1", "c2", "c7"], HOY),
   src("nasa-sustentacion", "NASA Glenn Research Center", "What is Lift?", "https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/what-is-lift/", "Texto principal",
       ["La sustentación ocurre cuando un flujo de gas en movimiento es desviado por un objeto sólido", "En un ala, la superficie superior y la inferior contribuyen a desviar el flujo", "El flujo se desvía en un sentido y la sustentación se genera en el sentido opuesto", "Debe haber movimiento entre el objeto y el fluido: sin movimiento, no hay sustentación"],
       ["c3", "c4"], HOY),
   src("nasa-angulo", "NASA Glenn Research Center", "Fluid Dynamics Interactive", "https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/foilinc", "Texto principal",
       ["El ángulo entre la cuerda del ala y la dirección del vuelo se llama ángulo de ataque", "Tiene un gran efecto sobre la sustentación del ala", "Las alas pierden sustentación de forma abrupta con ángulos muy grandes"],
       ["c5"], HOY),
   src("nasa-incorrecta", "NASA Glenn Research Center", "Incorrect Lift Theory", "https://www.grc.nasa.gov/WWW/K-12/VirtualAero/BottleRocket/airplane/wrong1.html", "Texto completo",
       ["La teoría del «tiempo de tránsito igual» es una de las explicaciones incorrectas más difundidas", "Se basa en un supuesto no físico sobre la velocidad del aire sobre el ala", "Tampoco explica cómo los aviones pueden volar de cabeza"],
       ["c6", "c8"], HOY)]))

# =================================================================== 01-12 hojas-otono (biología)
L = "hojas-otono"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Tres hojas: una verde, una amarilla y una roja; en otoño muchas hojas cambian de color",
   BG + leaf(80, 92, 1.0, "as-svg__fill") + leaf(160, 92, 1.0, "as-svg__sun") + leaf(240, 92, 1.0, "as-svg__soft") +
   text(80, 172, "verde", 15) + text(160, 172, "amarillo", 15) + text(240, 172, "rojo", 15) + text(160, 194, "¿de dónde salen los colores?", 15)),
 "c2": svg("Durante la temporada de crecimiento, la hoja fabrica clorofila sin parar, y la clorofila la hace verde",
   BG + A + leaf(110, 96, 1.4, "as-svg__fill") + text(228, 70, "clorofila", 17) + arrow(L, 196, 80, 150, 92, 2) +
   text(228, 110, "se fabrica", 15) + text(228, 130, "sin parar", 15) + text(160, 190, "por eso la hoja es verde", 16)),
 "c3": svg("A fines del verano, las noches cada vez más largas avisan al árbol que el crecimiento se acaba",
   BG + "".join(f'<rect x="{30 + 66 * i}" y="70" width="56" height="40" rx="6" class="as-svg__sun"/><rect x="{30 + 66 * i}" y="70" width="{10 + 12 * i}" height="40" rx="6" class="as-svg__fill"/><rect x="{30 + 66 * i}" y="70" width="56" height="40" rx="6" class="as-svg__ink"/>' for i in range(4)) +
   text(160, 50, "noches cada vez más largas", 16) + '<rect x="96" y="124" width="14" height="14" class="as-svg__fill"/>' + text(116, 136, "noche", 15, anchor="start") + '<rect x="184" y="124" width="14" height="14" class="as-svg__sun"/>' + text(204, 136, "día", 15, anchor="start") + text(160, 166, "aviso para el árbol:", 15) + text(160, 186, "el crecimiento se acaba", 15)),
 "c5": svg("Los rojos y morados vienen de las antocianinas, que se fabrican en otoño a partir de azúcares atrapados en la hoja",
   BG + A + leaf(220, 96, 1.3, "as-svg__soft") + "".join(f'<circle cx="{x}" cy="{y}" r="4" class="as-svg__label"/>' for x, y in ((206, 80), (232, 90), (212, 110), (234, 118))) +
   box(30, 56, 110, 36, "as-svg__soft", 6) + text(85, 79, "azúcares", 15) + arrow(L, 144, 74, 188, 90, 2) +
   text(85, 130, "antocianinas:", 15) + text(85, 150, "rojos y morados", 15) + text(160, 190, "se fabrican en otoño", 16)),
 "c7": svg("En la base del tallo de la hoja se forma una capa que corta el paso entre la hoja y el árbol, y la hoja cae",
   BG + A + line(30, 40, 290, 40, 'stroke-width="7"') + text(60, 30, "árbol", 15) + line(110, 40, 110, 64, 'stroke-width="3"') +
   '<rect x="100" y="44" width="20" height="7" class="as-svg__fill"/>' + leaf(110, 104, 0.8, "as-svg__fill") +
   line(126, 48, 168, 70) + text(220, 76, "capa en la base", 15) + text(220, 94, "del tallo", 15) +
   arrow(L, 150, 126, 196, 140, 2) + leaf(232, 136, 0.6, "as-svg__soft", -60) +
   text(160, 186, "corta el paso y la hoja cae", 16)),
 "c8": svg("Una hoja con muchas manchas de tonos amarillos y naranjos: más de 80 pigmentos distintos",
   BG + leaf(110, 96, 1.4, "as-svg__sun") + "".join(f'<circle cx="{x}" cy="{y}" r="5" class="{c}"/>' for (x, y), c in zip(((96, 70), (122, 80), (100, 102), (124, 118), (106, 132), (92, 88)), ("as-svg__warm", "as-svg__fill") * 3)) +
   text(236, 90, "más de 80", 18) + text(236, 114, "pigmentos", 16) + text(236, 136, "amarillos y naranjos", 15)),
}
LOTE.append(lesson(L, "Biología", "biologia",
  "¿Por qué las hojas cambian de color en otoño?", "El amarillo estaba ahí desde antes; el rojo se fabrica en otoño.",
  [card("c1", "portada", titulo="¿Por qué las hojas cambian de color en otoño?", texto="En otoño, las hojas de muchos árboles pasan del verde al amarillo, naranjo o rojo. ¿De dónde salen esos colores?", fuentes=["psu-otono", "usda-otono"]),
   card("c2", "idea", titulo="El verde de la clorofila", texto="Durante la temporada de crecimiento, la hoja fabrica clorofila sin parar. Ese pigmento, que convierte la luz del Sol en azúcares, la hace verde.", fuentes=["psu-otono", "clemson-otono"]),
   card("c3", "idea", titulo="Las noches largas avisan", texto="A fines del verano, las noches cada vez más largas le indican al árbol que la temporada de crecimiento se acaba.", fuentes=["psu-otono"]),
   card("c4", "pregunta", pregunta="Cuando la clorofila se degrada, aparecen el amarillo y el naranjo. ¿De dónde vienen?", correctaId="a", opciones=[
     ("a", "Estaban en la hoja desde antes, tapados por el verde", "¡Exacto! Son pigmentos llamados carotenoides, que estaban ahí todo el tiempo."),
     ("b", "Los pinta el frío", "No: ya estaban en la hoja; se ven cuando la clorofila se degrada."),
     ("c", "Suben desde la tierra", "No: ya estaban en la hoja, tapados por el verde.")], fuentes=["psu-otono", "illinois-otono"]),
   card("c5", "idea", titulo="El rojo se fabrica en otoño", texto="Los rojos y morados vienen de otros pigmentos, las antocianinas. La mayoría se fabrica en la hoja durante el otoño, a partir de azúcares que quedan atrapados en ella.", fuentes=["psu-otono", "clemson-otono"]),
   card("c6", "pregunta", pregunta="¿Qué clima favorece colores de otoño más intensos?", correctaId="b", opciones=[
     ("a", "Días nublados y noches cálidas", "No: los días soleados y las noches frescas favorecen mejores colores."),
     ("b", "Días soleados y noches frescas", "¡Así es! Junto con suficiente humedad en el suelo."),
     ("c", "Mucho viento y lluvia", "No: el viento y la lluvia no ayudan. Lo mejor son días soleados y noches frescas.")], fuentes=["psu-otono", "clemson-otono", "illinois-otono"]),
   card("c7", "revelar", titulo="¿Por qué se cae la hoja?", texto="Después de cambiar de color, la hoja se suelta del árbol. ¿Qué pasa?",
        revelado="En la base del tallo de la hoja se forma una capa que corta el paso de materiales entre la hoja y el árbol, y que finalmente deja caer la hoja.", fuentes=["illinois-otono", "clemson-otono"]),
   card("c8", "dato", texto="Las hojas contienen más de 80 pigmentos distintos de tonos amarillos y naranjos.", fuentes=["clemson-otono"])],
  ("Las hojas en otoño", ["Las noches más largas avisan al árbol, y la clorofila verde se degrada.",
                          "El amarillo y el naranjo estaban desde antes; el rojo se fabrica en otoño.",
                          "Días soleados y noches frescas favorecen colores más intensos."]),
  [src("psu-otono", "Penn State Extension (Pennsylvania State University)", "The Science Behind Autumn Leaf Color", "https://extension.psu.edu/the-science-behind-autumn-leaf-color", "Texto principal",
       ["Durante la temporada de crecimiento, la clorofila se produce y se degrada continuamente", "A fines del verano y comienzos del otoño, las noches cada vez más largas indican a los árboles que la temporada de crecimiento termina", "Los amarillos y naranjos que estaban ahí todo el tiempo se vuelven visibles", "La mayoría de las antocianinas del color de otoño se producen en la hoja durante el otoño", "Los días soleados favorecen la producción de azúcar y las noches frescas frenan su salida de la hoja"],
       ["c1", "c2", "c3", "c4", "c5", "c6"], HOY),
   src("usda-otono", "Departamento de Agricultura de Estados Unidos (USDA)", "The Biology of Fall Leaves: It's all about Chemistry", "https://www.usda.gov/node/19309", "Texto principal",
       ["Los días más cortos y las temperaturas más frías del otoño son menos favorables para el crecimiento", "Los carotenoides dan el color amarillo", "Algunas especies tienen pigmentos rojos y morados llamados antocianinas"],
       ["c1"], HOY),
   src("illinois-otono", "Illinois Extension (University of Illinois)", "Why do tree leaves change color in autumn?", "https://extension.illinois.edu/blogs/good-growing/2019-10-08-why-do-tree-leaves-change-color-autumn", "Texto principal",
       ["En otoño la clorofila se degrada más rápido y deja ver el amarillo y el naranjo de los carotenoides", "La capa de abscisión es una barrera que se forma en la base del pecíolo y corta el flujo de materiales entre la hoja y el árbol", "El clima ventoso y lluvioso no favorece los colores"],
       ["c4", "c6", "c7"], HOY),
   src("clemson-otono", "Clemson Cooperative Extension, Home & Garden Information Center", "Color Changes in Autumn Leaves (HGIC 1029)", "https://hgic.clemson.edu/factsheet/color-changes-in-autumn-leaves/", "Texto completo",
       ["La clorofila es el pigmento principal para convertir la luz solar en azúcares", "Las antocianinas se producen a partir de glucosa acumulada y atrapada en las hojas; dan colores rojos y morados", "Para el mejor color se necesita humedad suficiente en el suelo, días cálidos con sol brillante y noches frescas", "Las hojas tienen una capa de abscisión (separación) en el pecíolo que finalmente permite que caigan", "Las hojas contienen más de 80 pigmentos carotenoides y xantofilas distintos"],
       ["c2", "c5", "c6", "c7", "c8"], HOY)]))

# Agrega las ilustraciones a la portada y a las tarjetas idea, revelar y dato.
for L_ in LOTE:
    for c in L_["tarjetas"]:
        if c["tipo"] in ("portada", "idea", "revelar", "dato"):
            c["visual"] = VIS[L_["id"]][c["id"]]

if __name__ == "__main__":
    for L_ in LOTE:
        validate_visuals(L_)
    for lid, rev, sha in write("lote7", LOTE):
        print(f"{lid} r{rev}  {sha[:12]}")
