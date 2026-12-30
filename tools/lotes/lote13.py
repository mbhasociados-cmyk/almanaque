# Lote 13 (opción A, 30-12-2026): 7 lecciones nuevas en tarjetas (esquema 2.0), del 06-01-2027 al 12-01-2027.
# Producidas por Claude bajo la delegación de Max del 20-10-2026. Fuentes abiertas y comprobadas el 30-12-2026.
# Cada ilustración muestra solo lo que dice el texto de su tarjeta.
# Salida: borradores/lote13/
import os, sys, math, re
HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "visuales"))
from almanaque_lib import card, src, lesson, write, validate_visuals
from svgkit import svg, BG, arrow_def, arrow, text, f, sat

HOY = "2026-12-30"
LOTE = []
VIS = {}

def box(x, y, w, h, cls="as-svg__warm", rx=6):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" class="{cls}"/><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" class="as-svg__ink"/>'

def shape(d, cls):
    return f'<path d="{d}" class="{cls}"/><path d="{d}" class="as-svg__ink"/>'

def disc(x, y, r, cls):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" class="{cls}"/><circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" class="as-svg__ink"/>'

def ell(x, y, rx, ry, cls, rot=0):
    t = f' transform="rotate({f(rot)} {f(x)} {f(y)})"' if rot else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" class="{cls}"{t}/><ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" class="as-svg__ink"{t}/>'

def line(x1, y1, x2, y2, extra=""):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" class="as-svg__ink" {extra}/>'

def dash(x1, y1, x2, y2, w=2):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" class="as-svg__ink" stroke-width="{w}" stroke-dasharray="5 4"/>'

def cross(x, y, s=8):
    return line(x - s, y - s, x + s, y + s, 'stroke-width="3"') + line(x - s, y + s, x + s, y - s, 'stroke-width="3"')

def check(x, y, s=8):
    return f'<path d="M{f(x - s)} {f(y)} L{f(x - s / 3)} {f(y + s * 0.7)} L{f(x + s)} {f(y - s * 0.7)}" class="as-svg__ink" stroke-width="3"/>'

def sunr(x, y, r=16):
    out = ""
    for k in range(8):
        a = k * math.pi / 4
        out += line(x + (r + 4) * math.cos(a), y + (r + 4) * math.sin(a), x + (r + 11) * math.cos(a), y + (r + 11) * math.sin(a), 'stroke-width="2.5"')
    return out + disc(x, y, r, "as-svg__sun")

def thermo(x, y, h=80, level=0.3):
    out = box(x - 7, y, 14, h, "as-svg__soft", 7) + disc(x, y + h + 6, 11, "as-svg__fill")
    out += f'<rect x="{f(x - 3)}" y="{f(y + h * (1 - level))}" width="6" height="{f(h * level + 4)}" class="as-svg__fill"/>'
    return out

def firefly(x, y, s=1.0, lit=True, flip=False):
    k = -1 if flip else 1
    out = ""
    if lit:
        out += f'<circle cx="{f(x - 14 * s * k)}" cy="{f(y)}" r="{f(15 * s)}" class="as-svg__sun"/>'
        out += f'<circle cx="{f(x - 14 * s * k)}" cy="{f(y)}" r="{f(21 * s)}" class="as-svg__ink" stroke-dasharray="3 4"/>'
    out += ell(x - 12 * s * k, y, 10 * s, 6.5 * s, "as-svg__sun" if lit else "as-svg__soft")
    out += ell(x + 2 * s * k, y, 7 * s, 6 * s, "as-svg__warm")
    out += disc(x + 12 * s * k, y, 4.5 * s, "as-svg__fill")
    out += ell(x - 4 * s * k, y - 8 * s, 12 * s, 4.5 * s, "as-svg__soft", -20 * k)
    out += line(x + 15 * s * k, y - 3 * s, x + 21 * s * k, y - 10 * s)
    return out

def glass(x, y, w=70, h=110):
    return shape(f"M{x} {y} L{x + 8} {y + h} L{x + w - 8} {y + h} L{x + w} {y}", "as-svg__surface")

def panel(x, y, cols=4, rows=3, c=14):
    out = box(x - 3, y - 3, cols * c + 6, rows * c + 6, "as-svg__soft", 3)
    for i in range(cols):
        for j in range(rows):
            out += f'<rect x="{f(x + i * c + 1)}" y="{f(y + j * c + 1)}" width="{f(c - 2)}" height="{f(c - 2)}" class="as-svg__cool"/>'
    return out

def bolt(x, y, s=1.0):
    return shape(f"M{f(x + 4 * s)} {f(y - 16 * s)} L{f(x - 8 * s)} {f(y + 2 * s)} L{f(x)} {f(y + 2 * s)} L{f(x - 4 * s)} {f(y + 16 * s)} L{f(x + 8 * s)} {f(y - 2 * s)} L{f(x)} {f(y - 2 * s)} Z", "as-svg__fill")

def face(x, y, r=30, yawn=False):
    out = disc(x, y, r, "as-svg__warm")
    if yawn:
        out += line(x - r * 0.45, y - r * 0.25, x - r * 0.15, y - r * 0.25, 'stroke-width="2.5"') + line(x + r * 0.15, y - r * 0.25, x + r * 0.45, y - r * 0.25, 'stroke-width="2.5"')
        out += ell(x, y + r * 0.35, r * 0.22, r * 0.35, "as-svg__fill")
    else:
        out += disc(x - r * 0.3, y - r * 0.2, 2.5, "as-svg__fill") + disc(x + r * 0.3, y - r * 0.2, 2.5, "as-svg__fill")
        out += f'<path d="M{f(x - r * 0.3)} {f(y + r * 0.35)} Q{f(x)} {f(y + r * 0.5)} {f(x + r * 0.3)} {f(y + r * 0.35)}" class="as-svg__ink" stroke-width="2"/>'
    return out

def brain(x, y, s=1.0, cls="as-svg__warm"):
    d = (f"M{f(x - 34 * s)} {f(y + 10 * s)} Q{f(x - 44 * s)} {f(y - 10 * s)} {f(x - 24 * s)} {f(y - 22 * s)} Q{f(x - 10 * s)} {f(y - 36 * s)} {f(x + 6 * s)} {f(y - 26 * s)} "
         f"Q{f(x + 26 * s)} {f(y - 34 * s)} {f(x + 34 * s)} {f(y - 14 * s)} Q{f(x + 46 * s)} {f(y + 4 * s)} {f(x + 30 * s)} {f(y + 18 * s)} Q{f(x)} {f(y + 30 * s)} {f(x - 34 * s)} {f(y + 10 * s)} Z")
    return shape(d, cls) + f'<path d="M{f(x - 6 * s)} {f(y - 24 * s)} Q{f(x - 14 * s)} {f(y - 4 * s)} {f(x + 2 * s)} {f(y + 6 * s)}" class="as-svg__ink"/>'

def moonc(x, y, r=14):
    return shape(f"M{f(x)} {f(y - r)} A{r} {r} 0 1 0 {f(x)} {f(y + r)} A{f(r * 0.6)} {r} 0 1 1 {f(x)} {f(y - r)} Z", "as-svg__sun")

def zigzag(x, y, n=6, w=14, h=8):
    pts = [f"{f(x + i * w)} {f(y + (h if i % 2 else 0))}" for i in range(n + 1)]
    return f'<path d="M{" L".join(pts)}" class="as-svg__ink" stroke-width="3"/>'

def water_mol(x, y, s=1.0, signs=True):
    out = disc(x - 14 * s, y + 12 * s, 8 * s, "as-svg__soft") + disc(x + 14 * s, y + 12 * s, 8 * s, "as-svg__soft") + disc(x, y, 13 * s, "as-svg__cool")
    if signs:
        out += text(x, y + 5, "−", 16) + text(x - 14 * s, y + 17 * s, "+", 15) + text(x + 14 * s, y + 17 * s, "+", 15)
    return out

def building(x, y, w=80, h=60, cls="as-svg__warm"):
    out = box(x, y, w, h, cls, 2)
    for i in range(3):
        for j in range(2):
            out += f'<rect x="{f(x + 10 + i * (w - 20) / 3)}" y="{f(y + 10 + j * 22)}" width="{f((w - 20) / 3 - 8)}" height="12" class="as-svg__soft"/>'
    return out

def pin(x, y, cls="as-svg__fill"):
    return shape(f"M{f(x)} {f(y)} C{f(x - 10)} {f(y - 12)} {f(x - 10)} {f(y - 26)} {f(x)} {f(y - 26)} C{f(x + 10)} {f(y - 26)} {f(x + 10)} {f(y - 12)} {f(x)} {f(y)} Z", cls) + f'<circle cx="{f(x)}" cy="{f(y - 17)}" r="3.5" class="as-svg__soft"/>'

def abstract(x, y, w, h):
    out = box(x, y, w, h, "as-svg__soft", 3)
    out += f'<path d="M{f(x + 10)} {f(y + h * 0.7)} Q{f(x + w * 0.3)} {f(y + 6)} {f(x + w * 0.55)} {f(y + h * 0.55)} T{f(x + w - 10)} {f(y + h * 0.3)}" class="as-svg__ink" stroke-width="3"/>'
    out += disc(x + w * 0.3, y + h * 0.35, h * 0.12, "as-svg__fill") + disc(x + w * 0.72, y + h * 0.68, h * 0.1, "as-svg__sun")
    out += f'<path d="M{f(x + w * 0.15)} {f(y + h * 0.25)} L{f(x + w * 0.45)} {f(y + h * 0.85)}" class="as-svg__ink" stroke-width="1.5" stroke-dasharray="3 3"/>'
    return out

def earth(x, y, r=26):
    return disc(x, y, r, "as-svg__cool") + shape(f"M{f(x - r * 0.5)} {f(y - r * 0.4)} Q{f(x)} {f(y - r * 0.8)} {f(x + r * 0.3)} {f(y - r * 0.2)} Q{f(x)} {f(y + r * 0.1)} {f(x - r * 0.5)} {f(y - r * 0.4)} Z", "as-svg__fill")

# =================================================================== 06-01 luciernagas-brillan (biología)
L = "luciernagas-brillan"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Una luciérnaga, que es un escarabajo, con la parte final del abdomen encendida",
   BG + A + firefly(170, 92, 3.0) + text(250, 40, "escarabajo", 16) + arrow(L, 250, 48, 214, 70) +
   text(120, 172, "su abdomen se enciende", 16) + arrow(L, 120, 156, 120, 128)),
 "c2": svg("En la linterna del abdomen se mezclan luciferina, oxígeno y la enzima luciferasa, y esa reacción produce luz",
   BG + A + box(10, 22, 92, 34, "as-svg__warm") + text(56, 45, "luciferina", 15) + text(112, 45, "+", 18) +
   box(122, 22, 76, 34, "as-svg__cool") + text(160, 45, "oxígeno", 15) + text(208, 45, "+", 18) +
   box(218, 22, 92, 34, "as-svg__soft") + text(264, 45, "luciferasa", 15) +
   arrow(L, 160, 64, 160, 96) + f'<circle cx="160" cy="128" r="28" class="as-svg__sun"/><circle cx="160" cy="128" r="36" class="as-svg__ink" stroke-dasharray="3 4"/>' +
   text(160, 134, "luz", 18) + text(160, 188, "reacción química en la linterna", 16)),
 "c4": svg("Comparación: en la luciérnaga casi toda la energía sale como luz; en la ampolleta incandescente solo cerca de un 10 % sale como luz y el resto como calor",
   BG + text(20, 36, "luciérnaga", 16, "start") + box(20, 46, 280, 30, "as-svg__soft", 4) + f'<rect x="20" y="46" width="272" height="30" rx="4" class="as-svg__sun"/>' +
   text(156, 67, "casi todo es luz", 16) +
   text(20, 112, "ampolleta incandescente", 16, "start") + box(20, 122, 280, 30, "as-svg__fill", 4) + f'<rect x="20" y="122" width="28" height="30" rx="4" class="as-svg__sun"/><rect x="20" y="122" width="28" height="30" rx="4" class="as-svg__ink"/>' +
   text(34, 175, "luz: cerca de 10 %", 15, "start") + text(300, 175, "el resto: calor", 15, "end")),
 "c5": svg("El macho destella mientras vuela y la hembra le responde desde abajo; cada especie tiene su patrón",
   BG + A + firefly(110, 50, 1.6) + dash(150, 34, 166, 30) + dash(150, 50, 170, 50) + dash(150, 66, 166, 70) +
   text(240, 46, "macho:", 16) + text(240, 66, "destella volando", 16) +
   line(20, 160, 300, 160, 'stroke-width="3"') + firefly(110, 146, 1.2) + text(240, 136, "hembra:", 16) + text(240, 156, "responde abajo", 16) +
   f'<path d="M150 136 Q190 100 150 72" class="as-svg__ink as-svg__accent" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#{L}-ah)"/>' +
   text(160, 188, "cada especie, su propio patrón", 16)),
 "c7": svg("Las luciérnagas de esa especie destellan al unísono: de cinco a ocho destellos y luego una pausa a oscuras",
   BG + "".join(firefly(50 + i * 75, 52, 0.9) for i in range(4)) + text(160, 98, "al mismo tiempo", 16) +
   line(20, 136, 300, 136, 'stroke-width="2"') +
   "".join(f'<circle cx="{30 + i * 20}" cy="136" r="7" class="as-svg__sun"/><circle cx="{30 + i * 20}" cy="136" r="7" class="as-svg__ink"/>' for i in range(6)) +
   f'<rect x="160" y="126" width="130" height="20" rx="4" class="as-svg__label"/>' +
   text(80, 170, "5 a 8 destellos", 16) + text(225, 170, "pausa a oscuras", 16)),
 "c8": svg("Una hembra Photuris imita los destellos de otra especie para atraer a un macho y comérselo",
   BG + A + line(20, 160, 300, 160, 'stroke-width="3"') + firefly(90, 140, 1.5) + text(90, 186, "hembra Photuris", 16) +
   firefly(240, 60, 1.3, lit=False, flip=True) + text(250, 30, "macho", 16) +
   f'<path d="M210 74 Q160 90 130 122" class="as-svg__ink as-svg__accent" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#{L}-ah)"/>' +
   text(232, 126, "imita destellos", 16) + text(232, 146, "para atraerlo", 16)),
}
LOTE.append(lesson(L, "Biología", "biologia",
  "¿Por qué brillan las luciérnagas?", "Una luz fría hecha por un escarabajo.",
  [card("c1", "portada", titulo="¿Por qué brillan las luciérnagas?", texto="Las luciérnagas son escarabajos que pueden encender una parte de su abdomen. ¿Cómo producen esa luz y para qué la usan?", fuentes=["nps-luciernagas"]),
   card("c2", "idea", titulo="Una reacción química", texto="En una parte del abdomen llamada linterna, la luciérnaga mezcla una sustancia llamada luciferina con oxígeno y con una enzima, la luciferasa. Esa reacción química produce luz.", fuentes=["nps-luciernagas", "mcgill-luciernagas"]),
   card("c3", "pregunta", pregunta="¿La luz de una luciérnaga produce mucho calor?", correctaId="a", opciones=[
     ("a", "No: es una luz \"fría\", con muy poco calor", "¡Correcto! Su reacción química genera luz con un mínimo de calor."),
     ("b", "Sí, calienta como una ampolleta antigua", "No: al contrario, casi toda su energía sale como luz y muy poca como calor."),
     ("c", "Sí, por eso solo brillan de noche", "No: su luz es \"fría\", con un mínimo de calor.")], fuentes=["nps-luciernagas"]),
   card("c4", "idea", titulo="Casi pura luz", texto="Casi toda la energía de esa reacción sale como luz. Una ampolleta incandescente tradicional, en cambio, entrega solo cerca de un 10 % de su energía como luz y el resto como calor.", fuentes=["nps-luciernagas"]),
   card("c5", "idea", titulo="Un mensaje para encontrar pareja", texto="Los destellos sirven para atraer pareja, y cada especie tiene su propio patrón. Por lo general, los machos destellan mientras vuelan y las hembras responden desde abajo.", fuentes=["nps-luciernagas", "nps-destellos"]),
   card("c6", "pregunta", pregunta="Hay más de 2.000 especies de luciérnagas en el mundo. ¿Todas brillan?", correctaId="b", opciones=[
     ("a", "Sí, todas brillan de noche", "No: muchas especies no brillan, y algunas son activas de día."),
     ("b", "No: muchas especies no brillan", "¡Así es! Entre las más de 2.000 especies hay muchas que no brillan; algunas no destellan y son activas de día."),
     ("c", "Solo brillan las que viven en el agua", "No: las que brillan lo hacen en tierra; además, muchas especies no brillan.")], fuentes=["mcgill-luciernagas", "nps-destellos"]),
   card("c7", "revelar", titulo="Luces al mismo tiempo", texto="En el Parque Nacional Great Smoky Mountains, en Estados Unidos, vive una especie de luciérnaga muy especial. ¿Qué hace de distinto?",
        revelado="Sus luciérnagas destellan al unísono: una serie de cinco a ocho destellos y luego una pausa a oscuras. Todavía no se entiende del todo por qué lo hacen.", fuentes=["nps-luciernagas", "nps-destellos"]),
   card("c8", "dato", texto="Algunas luciérnagas engañan: las hembras del grupo Photuris imitan los destellos de las hembras de otras especies para atraer a sus machos y comérselos.", fuentes=["mcgill-luciernagas", "nps-destellos"])],
  ("Las luciérnagas", ["Producen luz con una reacción química entre luciferina, oxígeno y una enzima, la luciferasa.",
                       "Es una luz fría: casi toda la energía sale como luz y muy poca como calor.",
                       "Usan sus destellos para encontrar pareja, y cada especie tiene su propio patrón."]),
  [src("nps-luciernagas", "National Park Service (EE. UU.), Great Smoky Mountains", "Synchronous Fireflies", "https://www.nps.gov/grsm/learn/nature/fireflies.htm", "Texto completo",
       ["Las luciérnagas son escarabajos; muchas pueden encender su abdomen", "En sus linternas, una parte del abdomen, mezclan luciferina con oxígeno y la enzima luciferasa", "Reacciones químicas muy eficientes que generan luz con un mínimo de calor, un brillo 'frío' de casi 100 % luz", "Las ampolletas incandescentes tradicionales emiten solo cerca de 10 % de su energía como luz y el 90 % restante como calor", "El destello sirve para atraer pareja; cada especie tiene un patrón de destellos único", "Normalmente los machos destellan en vuelo y las hembras, posadas abajo, responden", "Las luciérnagas sincrónicas hacen una secuencia de cinco a ocho destellos seguida de una pausa a oscuras; el comportamiento sincrónico aún no se entiende del todo"],
       ["c1", "c2", "c3", "c4", "c5", "c7"], HOY),
   src("nps-destellos", "National Park Service (EE. UU.), Great Smoky Mountains", "Firefly Flash Patterns", "https://www.nps.gov/grsm/learn/nature/firefly-flash-patterns.htm", "Texto completo",
       ["Un grupo de luciérnagas no destella y es activo de día", "El momento y el patrón de los destellos es único para cada especie; los machos usan los destellos para cortejar a las hembras", "Photinus carolinus: serie de 5 a 8 destellos, con todos los individuos de un área mostrando ese patrón, seguida de oscuridad", "Las especies Photuris cazan luciérnagas del género Photinus atrayendo a los machos con una imitación de la respuesta de las hembras"],
       ["c5", "c6", "c7", "c8"], HOY),
   src("mcgill-luciernagas", "McGill University, Office for Science and Society", "How do fireflies glow?", "https://www.mcgill.ca/oss/node/9200", "Texto completo (11-08-2022)",
       ["La luz se produce con la molécula luciferina y su enzima luciferasa, con oxígeno, magnesio y ATP", "Hay más de 2.000 especies de luciérnagas en el mundo, incluidas muchas que no brillan", "Las hembras del género Photuris imitan los patrones de destellos para atraer y comerse a los machos que buscan pareja"],
       ["c2", "c6", "c8"], HOY)]))

# =================================================================== 07-01 panel-solar (tecnología)
L = "panel-solar"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("El Sol ilumina un panel solar, que convierte esa luz directamente en electricidad, sin partes mecánicas",
   BG + A + sunr(50, 56, 20) + arrow(L, 82, 70, 116, 86, 2.5) + panel(124, 72, 5, 3, 16) + arrow(L, 216, 96, 250, 96, 2.5) + bolt(272, 96, 1.4) +
   text(50, 110, "luz", 16) + text(166, 146, "panel solar", 16) + text(272, 134, "electricidad", 15) + text(160, 182, "sin partes mecánicas", 16)),
 "c2": svg("La celda solar está hecha de un semiconductor; el más usado es el silicio, que se encuentra en la arena",
   BG + A + panel(30, 50, 3, 3, 22) + text(66, 140, "celda solar", 16) + text(66, 160, "semiconductor", 16) +
   shape("M190 150 Q240 96 300 150 Z", "as-svg__warm") + "".join(f'<circle cx="{208 + (i * 13) % 80}" cy="{140 - (i * 7) % 26}" r="2" class="as-svg__label"/>' for i in range(14)) +
   text(245, 176, "arena", 16) + text(245, 88, "silicio", 18) + arrow(L, 210, 84, 120, 84, 2.5)),
 "c4": svg("Los fotones de la luz sueltan electrones en la celda; al conectarla a un circuito, la electricidad fluye",
   BG + A + sunr(36, 40, 16) + "".join(f'<circle cx="{70 + i * 16}" cy="{48 + i * 8}" r="4" class="as-svg__sun"/><circle cx="{70 + i * 16}" cy="{48 + i * 8}" r="4" class="as-svg__ink"/>' for i in range(3)) +
   text(70, 100, "fotones", 16) + box(120, 86, 90, 34, "as-svg__cool", 3) +
   "".join(disc(136 + i * 20, 103, 6, "as-svg__soft") for i in range(4)) +
   f'<path d="M210 103 L270 103 L270 168 L100 168 L100 124 L120 124" class="as-svg__ink" stroke-width="2.5"/>' + arrow(L, 270, 130, 270, 150, 2.5) + arrow(L, 160, 168, 120, 168, 2.5) +
   text(185, 152, "electrones sueltos", 16) + text(166, 190, "circuito: fluye la electricidad", 16)),
 "c5": svg("Una celda produce apenas 1 o 2 watts; varias celdas forman un panel y varios paneles forman un arreglo",
   BG + A + box(22, 70, 24, 24, "as-svg__cool", 2) + text(34, 130, "celda", 16) + text(34, 150, "1 o 2 W", 16) +
   arrow(L, 56, 82, 80, 82, 2.5) + panel(92, 60, 4, 3, 14) + text(122, 130, "panel", 16) +
   arrow(L, 160, 82, 184, 82, 2.5) + panel(196, 40, 2, 2, 12) + panel(236, 40, 2, 2, 12) + panel(276, 40, 2, 2, 12) + panel(196, 82, 2, 2, 12) + panel(236, 82, 2, 2, 12) + panel(276, 82, 2, 2, 12) +
   text(256, 130, "arreglo", 16)),
 "c7": svg("A mediados de los años 80 los paneles convertían en promedio menos del 10 % de la luz; hoy los mejores se acercan al 25 %. El calor, el polvo y la sombra lo reducen",
   BG + text(20, 34, "luz convertida en electricidad", 16, "start") +
   box(20, 48, 280, 28, "as-svg__soft", 4) + f'<rect x="20" y="48" width="26" height="28" rx="4" class="as-svg__fill"/>' + text(56, 68, "años 80: menos de 10 %", 15, "start") +
   box(20, 92, 280, 28, "as-svg__soft", 4) + f'<rect x="20" y="92" width="70" height="28" rx="4" class="as-svg__fill"/>' + text(100, 112, "hoy: cerca de 25 %", 15, "start") +
   text(160, 160, "lo reducen al aire libre:", 16) + text(160, 182, "calor, polvo y sombra", 16)),
 "c8": svg("Línea de tiempo: en 1954 se crea la primera celda solar práctica y desde fines de los años 50 las celdas dan energía a satélites",
   BG + line(30, 120, 290, 120, 'stroke-width="3"') + disc(80, 120, 9, "as-svg__fill") + disc(240, 120, 9, "as-svg__fill") +
   text(80, 96, "1954", 18) + text(80, 150, "primera celda", 16) + text(80, 170, "práctica", 16) +
   sat(240, 60, 1.2) + text(240, 150, "fines de los 50:", 16) + text(240, 170, "satélites", 16)),
}
LOTE.append(lesson(L, "Tecnología", "tecnologia",
  "¿Cómo funciona un panel solar?", "Luz que se convierte en electricidad.",
  [card("c1", "portada", titulo="¿Cómo funciona un panel solar?", texto="Un panel solar convierte la luz del Sol directamente en electricidad, sin partes mecánicas. ¿Cómo lo logra?", fuentes=["eia-solar"]),
   card("c2", "idea", titulo="Hecho de un semiconductor", texto="Cada celda solar está hecha de un material semiconductor. El más usado es el silicio, un elemento abundante que se encuentra en la arena.", fuentes=["doe-celda", "doe-pv101"]),
   card("c3", "pregunta", pregunta="¿Qué ocurre cuando la luz del Sol llega a la celda?", correctaId="b", opciones=[
     ("a", "La celda se calienta y mueve una turbina", "No: un panel solar no tiene partes mecánicas. La luz entrega su energía a los electrones del material."),
     ("b", "Su energía pone en movimiento electrones, y eso es corriente eléctrica", "¡Correcto! La celda absorbe la energía de la luz y se la traspasa a los electrones, que fluyen como corriente eléctrica."),
     ("c", "La luz queda guardada dentro de la celda", "No: la energía de la luz pasa a los electrones, que fluyen como corriente eléctrica.")], fuentes=["doe-celda"]),
   card("c4", "idea", titulo="Luz que suelta electrones", texto="La luz está hecha de partículas de energía llamadas fotones. Cuando la celda absorbe suficiente luz, se sueltan electrones del material, y si la celda está conectada a un circuito, la electricidad fluye.", fuentes=["eia-solar"]),
   card("c5", "idea", titulo="De celda a panel", texto="Una sola celda produce apenas 1 o 2 watts. Por eso muchas celdas se conectan dentro de un panel, y varios paneles se agrupan en un arreglo.", fuentes=["eia-solar"]),
   card("c6", "pregunta", pregunta="Las celdas solares entregan corriente continua. ¿Qué aparato la transforma en corriente alterna?", correctaId="a", opciones=[
     ("a", "Un inversor", "¡Así es! Los inversores convierten la corriente continua de los paneles en corriente alterna."),
     ("b", "Un termostato", "No: el termostato controla la temperatura. El que cambia la corriente es el inversor."),
     ("c", "Una batería", "No: una batería puede guardar energía para cuando no hay sol, pero el que transforma la corriente es el inversor.")], fuentes=["eia-solar", "doe-pv101"]),
   card("c7", "revelar", titulo="¿Cuánta luz aprovecha?", texto="A mediados de los años 80, los paneles comerciales convertían en promedio menos del 10 % de la luz en electricidad. ¿Y hoy?",
        revelado="Los mejores módulos actuales se acercan al 25 %. Al aire libre, el calor, el polvo y la sombra pueden reducir ese rendimiento.", fuentes=["eia-solar", "doe-pv101"]),
   card("c8", "dato", texto="La primera celda solar práctica la crearon en 1954 investigadores de la compañía telefónica Bell. Desde fines de los años 50, las celdas solares dieron energía a satélites espaciales de Estados Unidos.", fuentes=["eia-solar"])],
  ("El panel solar", ["Un panel solar convierte la luz del Sol directamente en electricidad, sin partes mecánicas.",
                      "Sus celdas son de un semiconductor, casi siempre silicio; la luz suelta electrones que forman una corriente.",
                      "Las celdas se agrupan en paneles, y un inversor transforma su corriente continua en alterna."]),
  [src("eia-solar", "U.S. Energy Information Administration (EIA)", "Photovoltaics and electricity", "https://www.eia.gov/energyexplained/solar/photovoltaics-and-electricity.php", "Texto completo",
       ["Una celda fotovoltaica es un dispositivo no mecánico que convierte la luz solar directamente en electricidad", "La luz solar está compuesta de fotones, partículas de energía solar", "Cuando el semiconductor absorbe suficiente luz, se desprenden electrones de los átomos del material; al conectarlo a una carga externa, la electricidad fluye por el circuito", "Una celda solo puede producir 1 o 2 watts; las celdas se conectan en un panel y los paneles se agrupan en un arreglo", "Las celdas generan corriente continua; los inversores la convierten en corriente alterna", "La eficiencia de los paneles comerciales promediaba menos de 10 % a mediados de los años 80 y hoy se acerca a 25 % en los módulos más avanzados", "La primera celda fotovoltaica práctica fue desarrollada en 1954 por investigadores de Bell Telephone; desde fines de los años 50 se usaron en satélites de EE. UU.", "Los sistemas pueden cargar una batería para dar electricidad cuando no hay sol"],
       ["c1", "c4", "c5", "c6", "c7", "c8"], HOY),
   src("doe-celda", "U.S. Department of Energy, Solar Energy Technologies Office", "Solar Photovoltaic Cell Basics", "https://www.energy.gov/eere/solar/solar-photovoltaic-cell-basics", "Texto completo",
       ["La celda fotovoltaica está compuesta de material semiconductor; el silicio es por lejos el más común", "La celda absorbe la energía de la luz y la transfiere a los electrones, que fluyen por el material como corriente eléctrica"],
       ["c2", "c3"], HOY),
   src("doe-pv101", "U.S. Department of Energy, Solar Energy Technologies Office", "PV Cells 101: A Primer on the Solar Photovoltaic Cell", "https://www.energy.gov/eere/solar/articles/pv-cells-101-primer-solar-photovoltaic-cell", "Texto completo (03-12-2019)",
       ["El principal semiconductor de las celdas solares es el silicio, un elemento abundante que se encuentra en la arena", "El inversor convierte la corriente continua en corriente alterna", "En exteriores, el calor, la suciedad y la sombra pueden reducir la eficiencia de conversión"],
       ["c2", "c6", "c7"], HOY)]))

# =================================================================== 08-01 aceite-agua (química)
L = "aceite-agua"; A = arrow_def(L)
def layers(x, y, w=80, h=110, oil=34):
    out = f'<path d="M{x + 1} {y + 10} L{x + 8} {y + h} L{x + w - 8} {y + h} L{x + w - 1} {y + 10} Z" class="as-svg__cool"/>'
    out += f'<path d="M{x + 1} {y + 10} L{x + 2.5} {y + 10 + oil} L{x + w - 2.5} {y + 10 + oil} L{x + w - 1} {y + 10} Z" class="as-svg__sun"/>'
    out += line(x + 2.5, y + 10 + oil, x + w - 2.5, y + 10 + oil, 'stroke-width="2"')
    return out + glass(x, y, w, h)
VIS[L] = {
 "c1": svg("Un vaso con agua y aceite: el aceite queda en una capa aparte, sobre el agua",
   BG + A + layers(60, 34, 90, 130, 36) + text(186, 67, "capa de aceite", 16, "start") + arrow(L, 180, 62, 154, 62) +
   text(186, 131, "agua", 16, "start") + arrow(L, 180, 126, 154, 126) + text(160, 188, "no se mezclan", 16)),
 "c2": svg("La molécula de agua es polar: el lado del oxígeno tiene carga negativa y el lado de los hidrógenos, carga positiva",
   BG + A + water_mol(160, 82, 2.6) + text(160, 30, "oxígeno: carga negativa", 16) + text(60, 172, "hidrógeno:", 16) + text(60, 190, "carga positiva", 16) +
   text(260, 172, "hidrógeno:", 16) + text(260, 190, "carga positiva", 16)),
 "c4": svg("Las moléculas de aceite no son polares y no son atraídas por las moléculas de agua: el aceite es hidrófobo",
   BG + zigzag(24, 70, 8, 14, 10) + zigzag(24, 104, 8, 14, 10) + text(80, 140, "aceite: sin polos", 16) +
   water_mol(230, 60, 1.0, False) + water_mol(270, 92, 1.0, False) + water_mol(222, 112, 1.0, False) + text(244, 150, "agua", 16) +
   cross(170, 88, 10) + text(160, 186, "\"le teme al agua\": hidrófobo", 16)),
 "c5": svg("Lo semejante disuelve a lo semejante: la sal y el azúcar se disuelven en agua gracias a su polaridad",
   BG + text(160, 30, "lo polar con lo polar", 17) +
   f'<path d="M50 58 L56 150 L114 150 L120 58 Z" class="as-svg__cool"/>' + glass(50, 50, 70, 100) + check(85, 100, 12) + text(85, 176, "sal", 16) +
   f'<path d="M200 58 L206 150 L264 150 L270 58 Z" class="as-svg__cool"/>' + glass(200, 50, 70, 100) + check(235, 100, 12) + text(235, 176, "azúcar", 16) +
   text(160, 196, "se disuelven en agua", 15)),
 "c7": svg("El aceite es menos denso que el agua, por eso flota y forma una capa en la superficie",
   BG + A + layers(40, 34, 90, 130, 36) + arrow(L, 175, 110, 175, 52, 3) + text(245, 60, "menos denso:", 16) + text(245, 80, "flota", 16) +
   text(245, 130, "el agua,", 16) + text(245, 150, "más densa, abajo", 16)),
 "c8": svg("Una molécula de detergente tiene una parte polar en el agua y una parte no polar en el aceite: hace de puente",
   BG + f'<rect x="10" y="100" width="300" height="90" rx="12" class="as-svg__cool"/>' + ell(115, 54, 95, 34, "as-svg__sun") +
   zigzag(110, 46, 5, 10, 8) + line(160, 54, 160, 112, 'stroke-width="3"') + disc(160, 122, 12, "as-svg__fill") +
   text(60, 60, "aceite", 16) + text(60, 160, "agua", 16) +
   text(258, 136, "parte polar", 16) + text(264, 50, "parte no polar", 15) + text(258, 172, "un puente", 16)),
}
LOTE.append(lesson(L, "Química", "quimica",
  "¿Por qué el aceite y el agua no se mezclan?", "Moléculas con y sin polos.",
  [card("c1", "portada", titulo="¿Por qué el aceite y el agua no se mezclan?", texto="Si echas aceite en un vaso con agua, el aceite queda en una capa aparte, sobre el agua. ¿Por qué no se mezclan?", fuentes=["sciam-aceite"]),
   card("c2", "idea", titulo="El agua tiene dos lados", texto="La molécula de agua es polar: el lado del oxígeno tiene carga negativa y el lado de los hidrógenos, carga positiva.", fuentes=["usgs-solvente", "yale-agua"]),
   card("c3", "pregunta", pregunta="¿Qué hacen las moléculas de agua entre sí?", correctaId="c", opciones=[
     ("a", "Se repelen y se alejan", "No: gracias a su polaridad, se atraen entre sí."),
     ("b", "No tienen ninguna relación", "No: se atraen y forman enlaces llamados puentes de hidrógeno."),
     ("c", "Se atraen y forman enlaces llamados puentes de hidrógeno", "¡Correcto! Su polaridad les permite formar puentes de hidrógeno entre ellas.")], fuentes=["yale-agua", "sciam-aceite"]),
   card("c4", "idea", titulo="El aceite no tiene polos", texto="Las moléculas del aceite no son polares, así que no son atraídas por las del agua. Por eso se dice que el aceite es hidrófobo: que \"le teme al agua\".", fuentes=["sciam-aceite", "libretexts-aceite"]),
   card("c5", "idea", titulo="Lo semejante disuelve a lo semejante", texto="En química se dice que \"lo semejante disuelve a lo semejante\": lo polar se mezcla con lo polar. La sal y el azúcar, en cambio, sí se disuelven en agua gracias a su polaridad.", fuentes=["libretexts-aceite", "sciam-aceite", "yale-agua"]),
   card("c6", "pregunta", pregunta="Si agitas fuerte una botella con agua y aceite, ¿qué pasa?", correctaId="b", opciones=[
     ("a", "Se mezclan para siempre", "No: el aceite se rompe en gotitas, pero no se mezcla con el agua."),
     ("b", "El aceite se rompe en gotitas, pero al poco rato vuelve a separarse", "¡Así es! Las gotitas no se mezclan con el agua y, al dejar reposar la botella, se separan otra vez."),
     ("c", "El aceite desaparece", "No: solo se rompe en gotitas, que después vuelven a separarse del agua.")], fuentes=["sciam-aceite"]),
   card("c7", "revelar", titulo="¿Por qué arriba?", texto="El aceite no solo se separa del agua: siempre termina sobre ella. ¿Por qué arriba y no abajo?",
        revelado="Porque el aceite es menos denso que el agua. Por eso flota y forma una capa en la superficie.", fuentes=["sciam-aceite"]),
   card("c8", "dato", texto="El detergente de lavaloza tiene moléculas con una parte polar y otra no polar. Por eso actúa como un puente entre el aceite y el agua.", fuentes=["sciam-aceite"])],
  ("El aceite y el agua", ["El agua es polar: sus moléculas tienen un lado negativo y otro positivo, y se atraen entre sí.",
                           "El aceite no es polar, así que no se mezcla con el agua; como es menos denso, flota.",
                           "Un detergente hace de puente entre ambos porque tiene una parte polar y otra no polar."]),
  [src("usgs-solvente", "U.S. Geological Survey (USGS), Water Science School", "Water, the Universal Solvent", "https://www.usgs.gov/water-science-school/science/water-universal-solvent", "Texto completo",
       ["Un lado de la molécula de agua (hidrógeno) tiene carga eléctrica positiva y el otro (oxígeno), carga negativa", "Se llama al agua 'solvente universal' porque disuelve más sustancias que cualquier otro líquido"],
       ["c2"], HOY),
   src("yale-agua", "Yale University, Water Knowledge For All", "Water as a Molecule", "https://watermanagement.yale.edu/topics/water-science/water-as-a-molecule", "Texto completo",
       ["El agua es una molécula polar: el oxígeno adquiere una carga parcial negativa y los hidrógenos quedan con carga positiva", "Esto produce una atracción entre moléculas llamada puente de hidrógeno", "Las moléculas no polares se disuelven mal en agua y se llaman hidrófobas; entre ellas, los aceites vegetales", "El azúcar se disuelve fácilmente porque es una molécula polar ('lo semejante disuelve a lo semejante')"],
       ["c2", "c3", "c5"], HOY),
   src("libretexts-aceite", "LibreTexts Chemistry (University of North Texas, CHEM 1410)", "Oil and Water", "https://chem.libretexts.org/Courses/University_of_North_Texas/UNT%3A_CHEM_1410_-_General_Chemistry_for_Science_Majors_I/Text/10%3A_Solids_Liquids_and_Solutions/10.17%3A_Miscibility/Oil_and_Water", "Texto completo",
       ["En química se aprende que lo semejante disuelve a lo semejante: los solventes polares disuelven solutos polares", "En el aceite ningún enlace es polar; como el aceite no es polar y el agua sí, no se mezclan"],
       ["c4", "c5"], HOY),
   src("sciam-aceite", "Scientific American / Science Buddies", "Mix It Up with Oil and Water", "https://www.scientificamerican.com/article/mix-it-up-with-oil-and-water/", "Texto completo",
       ["La polaridad permite a las moléculas de agua formar fuertes puentes de hidrógeno entre sí", "Los aceites no son polares y no son atraídos por la polaridad del agua; son hidrófobos, 'temen al agua'", "Como el aceite es menos denso que el agua, siempre flota sobre ella y forma una capa en la superficie", "Al agitar la botella el aceite se rompe en gotitas que no se mezclan con el agua y que empiezan a separarse de nuevo casi de inmediato", "Las sales y los azúcares se disuelven en agua gracias a su polaridad", "El detergente es en parte polar y en parte no polar, y actúa como puente entre las moléculas de aceite y de agua"],
       ["c1", "c3", "c4", "c5", "c6", "c7", "c8"], HOY)]))

# =================================================================== 09-01 pib-mide (economía)
L = "pib-mide"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("La sigla PIB junto a una lupa y la pregunta de qué mide",
   BG + box(70, 50, 120, 70, "as-svg__fill", 10) + text(130, 96, "PIB", 18) +
   disc(236, 84, 26, "as-svg__soft") + line(254, 104, 280, 132, 'stroke-width="6"') + text(236, 90, "?", 18) +
   text(160, 168, "¿qué mide exactamente?", 16)),
 "c2": svg("El PIB resume en un solo valor lo que produce una economía en un período, como un trimestre o un año",
   BG + A + "".join(box(20 + i * 34, 120 - (i % 3) * 18, 28, 40 + (i % 3) * 18, "as-svg__warm", 3) for i in range(5)) +
   text(100, 186, "lo producido", 16) + arrow(L, 196, 120, 222, 120, 2.5) + box(232, 60, 70, 100, "as-svg__fill", 6) + text(267, 115, "PIB", 18) +
   text(160, 34, "en un trimestre o un año", 16)),
 "c4": svg("Valor agregado: lo que vale lo producido menos lo que se gastó en insumos",
   BG + text(20, 36, "lo que vale lo producido", 16, "start") + box(20, 46, 280, 32, "as-svg__soft", 4) +
   text(20, 112, "menos los insumos", 16, "start") + box(20, 122, 100, 32, "as-svg__warm", 4) +
   box(120, 122, 180, 32, "as-svg__fill", 4) + text(210, 144, "valor agregado", 16) +
   text(160, 186, "así no se cuenta dos veces", 16)),
 "c5": svg("Tres enfoques para calcular el PIB: producción, gasto e ingreso, que deben ser consistentes",
   BG + A + box(14, 24, 92, 36, "as-svg__warm") + text(60, 48, "producción", 15) + box(114, 24, 92, 36, "as-svg__warm") + text(160, 48, "gasto", 16) +
   box(214, 24, 92, 36, "as-svg__warm") + text(260, 48, "ingreso", 16) +
   arrow(L, 60, 64, 132, 108) + arrow(L, 160, 64, 160, 104) + arrow(L, 260, 64, 188, 108) +
   box(116, 112, 88, 40, "as-svg__fill", 8) + text(160, 138, "PIB", 18) + text(160, 182, "los tres, consistentes", 16)),
 "c7": svg("El PIB se publica por trimestre y por año; el Imacec resume la actividad de cada mes",
   BG + text(20, 34, "Imacec: cada mes", 16, "start") + "".join(box(20 + i * 23.5, 44, 19, 26, "as-svg__fill", 3) for i in range(12)) +
   text(20, 104, "PIB: cada trimestre", 16, "start") + "".join(box(20 + i * 70.5, 114, 66, 26, "as-svg__soft", 3) for i in range(4)) +
   text(160, 176, "y también cada año", 16)),
 "c8": svg("El Imacec no minero corresponde al Imacec sin la actividad minera",
   BG + box(20, 40, 280, 50, "as-svg__soft", 6) + box(20, 40, 80, 50, "as-svg__warm", 6) + cross(60, 65, 14) + text(60, 114, "minería", 16) +
   text(200, 70, "resto de la actividad", 16) + text(160, 152, "Imacec no minero:", 17) + text(160, 176, "excluye la minería", 16)),
}
LOTE.append(lesson(L, "Economía", "economia",
  "¿Qué mide el PIB?", "La producción de un país, sin contar dos veces.",
  [card("c1", "portada", titulo="¿Qué mide el PIB?", texto="El PIB es una de las cifras que más se mencionan cuando se habla de la economía. ¿Qué mide exactamente?", fuentes=["bcch-conceptos"]),
   card("c2", "idea", titulo="La producción de un país", texto="El Producto Interno Bruto, o PIB, resume el valor total de lo que produce una economía en un período, por ejemplo, un trimestre o un año.", fuentes=["bcch-conceptos", "bcch-produccion"]),
   card("c3", "pregunta", pregunta="¿Quiénes generan la producción que resume el PIB?", correctaId="c", opciones=[
     ("a", "Solo las grandes empresas", "No: también cuentan los hogares y el gobierno."),
     ("b", "Solo el gobierno", "No: también cuentan las empresas y los hogares."),
     ("c", "Las empresas, los hogares y el gobierno que residen en el país", "¡Correcto! El PIB resume la producción de los agentes que residen en el territorio nacional.")], fuentes=["bcch-conceptos"]),
   card("c4", "idea", titulo="Sin contar dos veces", texto="Para no contar dos veces lo mismo, el PIB se basa en el valor agregado: lo que vale lo producido menos lo que se usó como insumo para producirlo.", fuentes=["bcch-produccion"]),
   card("c5", "idea", titulo="Tres maneras de mirarlo", texto="El PIB se puede calcular con tres enfoques: la producción, el gasto y el ingreso. Las cuentas nacionales cuidan que los tres sean consistentes entre sí.", fuentes=["bcch-conceptos"]),
   card("c6", "pregunta", pregunta="¿Quién elabora y difunde en Chile las cuentas nacionales, donde se calcula el PIB?", correctaId="a", opciones=[
     ("a", "El Banco Central de Chile", "¡Así es! El Banco Central es el responsable de elaborar y difundir las cuentas nacionales."),
     ("b", "El Servicio de Impuestos Internos", "No: el SII administra los impuestos. Las cuentas nacionales las elabora el Banco Central."),
     ("c", "Cada empresa por separado", "No: las cuentas nacionales las elabora y difunde el Banco Central de Chile.")], fuentes=["bcch-conceptos"]),
   card("c7", "revelar", titulo="Una pista cada mes", texto="El PIB se calcula por trimestre y por año. ¿Hay alguna forma de seguir la actividad mes a mes?",
        revelado="Sí: el Imacec, una estimación que resume la actividad de los distintos sectores en un mes. Su variación respecto del mismo mes del año anterior es una aproximación de cómo va el PIB.", fuentes=["bcch-conceptos", "bcch-glosario"]),
   card("c8", "dato", texto="El Banco Central también calcula un Imacec no minero, que corresponde al Imacec sin la actividad minera.", fuentes=["bcch-glosario"])],
  ("El PIB", ["El PIB resume el valor de lo que produce una economía en un trimestre o un año.",
              "Se basa en el valor agregado para no contar dos veces lo mismo, y se puede calcular por producción, gasto o ingreso.",
              "En Chile lo calcula el Banco Central; el Imacec da una aproximación mes a mes."]),
  [src("bcch-conceptos", "Banco Central de Chile", "Cuentas Nacionales de Chile, métodos y fuentes de información: Capítulo 1, Aspectos conceptuales", "https://www.bcentral.cl/en/content/-/detalle/capitulo-i-aspectos-conceptuales", "Capítulo 1",
       ["El PIB sintetiza el valor total de la producción de una economía, para un período determinado, realizada por agentes (empresas, hogares y gobierno) que residen en el territorio nacional", "El cuadro de oferta y utilización asegura la consistencia del PIB entre sus tres enfoques: producción, gasto e ingreso", "Las cuentas se compilan en frecuencia trimestral y anual, en términos nominales y reales", "El Banco Central de Chile es el ente responsable de la elaboración y difusión de las cuentas nacionales"],
       ["c1", "c2", "c3", "c5", "c6", "c7"], HOY),
   src("bcch-produccion", "Banco Central de Chile", "Cuentas Nacionales de Chile, métodos y fuentes de información: Capítulo 2, Perspectiva de la producción", "https://www.bcentral.cl/w/capitulo-ii-perspectiva-de-la-produccion-1", "Capítulo 2",
       ["El PIB es la medida de la producción generada en la economía en un periodo contable, por ejemplo, un año o un trimestre", "El PIB está basado en el concepto de valor agregado, el valor de los bienes y servicios producidos en un periodo, libre de duplicaciones: la diferencia entre la producción y el consumo intermedio"],
       ["c2", "c4"], HOY),
   src("bcch-glosario", "Banco Central de Chile", "Informe de Política Monetaria, marzo 2021: Glosario", "https://www.bcentral.cl/documents/33528/2917755/Glosario_IPoM_2021.pdf/440b13ea-3657-a8f8-8982-0388ea305775?t=1617193043613", "Entradas Imacec e Imacec no minero",
       ["Imacec: estimación que resume la actividad de los distintos sectores económicos en un determinado mes; su variación interanual constituye una aproximación de la evolución mensual del PIB", "Imacec no minero: corresponde al Imacec, excluyendo la actividad minería"],
       ["c7", "c8"], HOY)]))

# =================================================================== 10-01 roberto-matta (arte)
L = "roberto-matta"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Un globo terráqueo con una marca en Santiago, donde nació Roberto Matta en 1911; su obra fue reconocida en todo el mundo",
   BG + disc(110, 100, 66, "as-svg__cool") + f'<ellipse cx="110" cy="100" rx="30" ry="66" class="as-svg__ink"/>' + line(44, 100, 176, 100) +
   shape("M96 96 Q102 120 104 150 Q92 130 90 104 Z", "as-svg__warm") + pin(100, 116) +
   text(250, 80, "Santiago,", 17) + text(250, 102, "1911", 18) + text(250, 140, "reconocido en", 16) + text(250, 160, "todo el mundo", 16)),
 "c2": svg("De Santiago, donde estudió arquitectura en la Universidad Católica, a París en 1934, como aprendiz del arquitecto Le Corbusier",
   BG + A + building(20, 70, 90, 60) + text(65, 152, "Santiago:", 16) + text(65, 172, "arquitectura", 16) +
   arrow(L, 122, 100, 196, 100, 3) + shape("M220 130 L270 50 L270 130 Z", "as-svg__soft") + line(232, 130, 232, 112) + line(246, 130, 246, 116) + line(258, 130, 258, 112) +
   text(255, 152, "París, 1934:", 16) + text(255, 172, "aprendiz de", 16) + text(255, 190, "Le Corbusier", 16)),
 "c4": svg("Un caballete con una tela de formas fantásticas: en 1938 Matta empezó a pintar al óleo los paisajes que llamó morfologías psicológicas",
   BG + line(70, 170, 110, 40, 'stroke-width="3"') + line(190, 170, 150, 40, 'stroke-width="3"') + line(130, 40, 130, 180, 'stroke-width="3"') +
   abstract(60, 50, 140, 90) + text(260, 60, "1938", 18) + text(260, 90, "al óleo", 16) + text(260, 130, "paisajes", 16) + text(260, 150, "fantásticos", 16)),
 "c5": svg("En 1939 Matta se fue a Nueva York; su pintura influyó en artistas de la Escuela de Nueva York",
   BG + A + text(60, 70, "Europa", 17) + text(260, 70, "Nueva York", 17) + text(260, 92, "1939", 18) +
   f'<path d="M80 84 Q160 20 228 84" class="as-svg__ink as-svg__accent" stroke-width="3" marker-end="url(#{L}-ah)"/>' +
   "".join(box(200 + i * 22, 140 - i * 12, 18, 40 + i * 12, "as-svg__warm", 2) for i in range(4)) +
   text(100, 140, "influyó en la", 16) + text(100, 160, "Escuela de", 16) + text(100, 180, "Nueva York", 16)),
 "c7": svg("Un muro con un mural junto a una piscina municipal: La Granja, 1971, pintado con jóvenes de la Brigada Ramona Parra",
   BG + box(20, 26, 280, 96, "as-svg__warm", 4) + abstract(36, 38, 248, 72) +
   f'<rect x="20" y="132" width="280" height="30" rx="4" class="as-svg__cool"/>' + text(160, 153, "piscina municipal", 16) +
   text(160, 186, "La Granja, 1971", 17)),
 "c8": svg("Un edificio en París con un mural: Matta pintó un mural para la UNESCO en 1956",
   BG + box(30, 40, 150, 130, "as-svg__soft", 3) + box(55, 70, 100, 56, "as-svg__fill", 3) + text(105, 150, "mural", 16) +
   text(240, 70, "UNESCO,", 17) + text(240, 92, "París", 17) + text(240, 130, "mural de", 16) + text(240, 152, "1956", 18)),
}
LOTE.append(lesson(L, "Arte", "arte",
  "¿Qué distingue la pintura de Roberto Matta?", "Un arquitecto chileno que pintó paisajes de la mente.",
  [card("c1", "portada", titulo="¿Qué distingue la pintura de Roberto Matta?", texto="Roberto Matta nació en Santiago en 1911 y llegó a ser un artista reconocido en todo el mundo. ¿Qué hace especial su obra?", fuentes=["uc-matta", "mc-matta"]),
   card("c2", "idea", titulo="De arquitecto a pintor", texto="Matta estudió arquitectura en la Universidad Católica. En 1934 viajó a París para trabajar como aprendiz del arquitecto Le Corbusier.", fuentes=["guggenheim-matta", "uc-matta"]),
   card("c3", "pregunta", pregunta="En 1937, Matta dejó el taller de Le Corbusier. ¿A qué movimiento artístico se unió?", correctaId="b", opciones=[
     ("a", "Al impresionismo", "No: se unió al movimiento surrealista."),
     ("b", "Al surrealismo", "¡Correcto! En 1937 se unió al surrealismo, y en Europa conoció de cerca a André Breton."),
     ("c", "A ninguno: dejó de pintar", "No: en ese momento se unió al movimiento surrealista.")], fuentes=["guggenheim-matta", "uc-matta"]),
   card("c4", "idea", titulo="Paisajes de la mente", texto="En 1938 empezó a pintar al óleo una serie de paisajes fantásticos, a los que llamó \"morfologías psicológicas\".", fuentes=["guggenheim-matta"]),
   card("c5", "idea", titulo="Una huella en Nueva York", texto="En 1939 dejó Europa y se fue a Nueva York. Su pintura se adelantó a muchas novedades del expresionismo abstracto e influyó en artistas de la llamada Escuela de Nueva York.", fuentes=["guggenheim-matta"]),
   card("c6", "pregunta", pregunta="¿Qué reconocimiento recibió Matta en Chile en 1990?", correctaId="a", opciones=[
     ("a", "El Premio Nacional de Arte", "¡Así es! En 1990 recibió el Premio Nacional de Arte."),
     ("b", "El Premio Nobel", "No: en 1990 recibió el Premio Nacional de Arte de Chile."),
     ("c", "Ninguno: nunca fue premiado en Chile", "No: en 1990 recibió el Premio Nacional de Arte.")], fuentes=["mc-matta", "uc-matta"]),
   card("c7", "revelar", titulo="Un mural en La Granja", texto="En 1971, Matta pintó junto a jóvenes de la Brigada Ramona Parra un mural en la piscina municipal de La Granja. ¿Cómo se llama?",
        revelado="\"El primer gol del pueblo chileno\".", fuentes=["uc-matta"]),
   card("c8", "dato", texto="Matta también pintó un mural para el edificio de la UNESCO en París, en 1956.", fuentes=["guggenheim-matta"])],
  ("Roberto Matta", ["Nació en Santiago en 1911 y estudió arquitectura antes de dedicarse a la pintura.",
                     "Se unió al surrealismo y pintó paisajes fantásticos que llamó \"morfologías psicológicas\".",
                     "Influyó en la Escuela de Nueva York y recibió el Premio Nacional de Arte en 1990."]),
  [src("uc-matta", "Pontificia Universidad Católica de Chile", "Roberto Matta Echaurren (Premios Nacionales)", "https://www.uc.cl/universidad/premios-nacionales/roberto-matta-echaurren/", "Texto completo",
       ["Nació el 11 de noviembre de 1911 en Santiago de Chile", "Cursó estudios en la Escuela de Arquitectura de la Universidad Católica", "En Europa pasó a formar parte del movimiento surrealista y conoció de cerca a André Breton, entre otros", "Premio Nacional de Arte, 1990", "Pintó en colaboración con jóvenes de la Brigada Ramona Parra el mural El primer gol del pueblo chileno en la piscina municipal de la comuna de La Granja, en 1971"],
       ["c1", "c2", "c3", "c6", "c7"], HOY),
   src("guggenheim-matta", "Peggy Guggenheim Collection (Fundación Solomon R. Guggenheim)", "Roberto Sebastián Matta", "https://www.guggenheim-venice.it/en/art/artists/roberto-sebastian-matta/", "Biografía",
       ["Tras estudiar arquitectura en la Universidad Católica de Santiago, fue a París en 1934 a trabajar como aprendiz del arquitecto Le Corbusier", "Dejó el taller de Le Corbusier en 1937 y se unió al movimiento surrealista", "En 1938 empezó a pintar al óleo una serie de paisajes fantásticos que llamó 'inscapes' o 'morfologías psicológicas'", "Huyó de Europa a Nueva York en 1939", "Su pintura anticipó muchas innovaciones del expresionismo abstracto e influyó en muchos artistas de la llamada Escuela de Nueva York", "En 1956 ejecutó un mural para el edificio de la UNESCO en París", "En 1990 recibió el Premio Nacional de Arte de Chile"],
       ["c2", "c3", "c4", "c5", "c8"], HOY),
   src("mc-matta", "Memoria Chilena, Biblioteca Nacional de Chile", "Roberto Matta (Premio Nacional de Arte)", "https://www.memoriachilena.gob.cl/602/w3-article-96930.html", "Presentación",
       ["En 1990 se otorgó el Premio Nacional de Arte al mundialmente reconocido artista Roberto Matta"],
       ["c1", "c6"], HOY)]))

# =================================================================== 11-01 mareas (astronomía)
L = "mareas"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("En la playa el mar sube y baja: marea alta y marea baja",
   BG + A + shape("M10 170 L200 170 L310 110 L310 190 L10 190 Z", "as-svg__warm") +
   f'<path d="M10 70 L250 70" class="as-svg__coolline"/>' + f'<path d="M10 130 L180 130" class="as-svg__coolline"/>' +
   f'<rect x="10" y="130" width="170" height="40" class="as-svg__cool"/>' +
   text(70, 60, "marea alta", 16) + text(70, 122, "marea baja", 16) + arrow(L, 220, 124, 220, 80, 2.5) + arrow(L, 250, 80, 250, 120, 2.5) +
   text(240, 40, "sube y baja", 16)),
 "c2": svg("La gravedad de la Luna y del Sol atrae los océanos; la Luna es la que más influye",
   BG + A + sunr(36, 100, 22) + earth(170, 100, 30) + disc(270, 100, 14, "as-svg__soft") +
   arrow(L, 248, 100, 206, 100, 4) + arrow(L, 72, 100, 134, 100, 1.5) +
   text(262, 140, "Luna:", 16) + text(240, 160, "la que más influye", 15) + text(50, 152, "Sol", 16) + text(170, 40, "océanos atraídos", 16)),
 "c4": svg("El agua se abulta hacia la Luna y en el lado opuesto; al girar la Tierra, las costas pasan por esos abultamientos",
   BG + A + ell(140, 100, 80, 46, "as-svg__cool") + earth(140, 100, 38) + disc(290, 100, 14, "as-svg__soft") + text(290, 140, "Luna", 16) +
   text(240, 60, "abultamiento", 15) + text(50, 40, "abultamiento", 15) + text(50, 58, "opuesto", 15) +
   f'<path d="M110 160 Q140 176 170 160" class="as-svg__ink as-svg__accent" stroke-width="2.5" marker-end="url(#{L}-ah)"/>' + text(140, 194, "la Tierra gira", 16)),
 "c5": svg("En la mayoría de las costas hay dos mareas altas y dos bajas en cada ciclo de 24 horas y 50 minutos",
   BG + line(20, 100, 300, 100, 'stroke-dasharray="4 4"') +
   f'<path d="M20 100 C50 40 80 40 90 100 S130 160 160 100 S200 40 230 100 S270 160 300 100" class="as-svg__coolline"/>' +
   text(55, 40, "alta", 16) + text(195, 40, "alta", 16) + text(125, 168, "baja", 16) + text(265, 168, "baja", 16) +
   text(160, 192, "un ciclo: 24 horas y 50 minutos", 16)),
 "c7": svg("Cuando el Sol, la Tierra y la Luna se alinean, en luna nueva o llena, las mareas se suman: mareas vivas. Cuando se contrarrestan, son pequeñas: mareas muertas",
   BG + sunr(34, 50, 16) + earth(116, 50, 16) + disc(166, 50, 8, "as-svg__soft") + line(58, 50, 158, 50, 'stroke-dasharray="4 4"') +
   text(250, 46, "en línea:", 15) + text(250, 64, "mareas vivas", 15) +
   sunr(34, 136, 16) + earth(116, 136, 16) + disc(116, 182, 8, "as-svg__soft") + line(58, 136, 100, 136, 'stroke-dasharray="4 4"') + line(116, 152, 116, 174, 'stroke-dasharray="4 4"') +
   text(250, 132, "se contrarrestan:", 15) + text(250, 150, "mareas muertas", 15)),
 "c8": svg("Los continentes impiden que el agua siga perfectamente el tirón de la Luna; en algunos lugares la diferencia entre marea alta y baja es pequeña",
   BG + A + f'<rect x="10" y="70" width="200" height="74" rx="8" class="as-svg__cool"/>' + shape("M170 40 L260 30 L300 70 L290 144 L190 146 L176 106 Z", "as-svg__warm") +
   arrow(L, 40, 106, 160, 106, 3) + cross(176, 106, 9) + text(240, 96, "continente", 16) +
   text(90, 32, "el continente frena", 16) + text(90, 52, "al agua", 16) + text(160, 170, "en algunos lugares:", 16) + text(160, 190, "diferencia pequeña", 16)),
}
LOTE.append(lesson(L, "Astronomía", "astronomia",
  "¿Por qué hay mareas?", "La Luna y el Sol tiran del mar.",
  [card("c1", "portada", titulo="¿Por qué hay mareas?", texto="En la playa, el mar sube y baja varias veces al día. ¿Qué lo mueve?", fuentes=["nesdis-mareas"]),
   card("c2", "idea", titulo="La Luna tira del mar", texto="Las mareas se deben a la atracción de la gravedad de la Luna y del Sol sobre los océanos. La que más influye es la Luna.", fuentes=["noaa-causa"]),
   card("c3", "pregunta", pregunta="¿Cuánto influye el Sol en las mareas, comparado con la Luna?", correctaId="b", opciones=[
     ("a", "El doble que la Luna", "No: aunque el Sol es enorme, está mucho más lejos. Su efecto es cerca de la mitad del de la Luna."),
     ("b", "Cerca de la mitad que la Luna", "¡Correcto! La fuerza del Sol que genera mareas es cerca de la mitad de la de la Luna, porque está mucho más lejos."),
     ("c", "Nada: solo influye la Luna", "No: el Sol también produce mareas, aunque su efecto es cerca de la mitad del de la Luna.")], fuentes=["noaa-causa"]),
   card("c4", "idea", titulo="Dos abultamientos de agua", texto="El agua se abulta en el lado de la Tierra que mira a la Luna y también en el lado opuesto. Al girar la Tierra, cada costa pasa por esos abultamientos.", fuentes=["noaa-frecuencia", "nesdis-mareas"]),
   card("c5", "idea", titulo="Dos altas y dos bajas", texto="Por eso, en la mayoría de las costas del mundo hay dos mareas altas y dos mareas bajas en cada ciclo de 24 horas y 50 minutos.", fuentes=["noaa-frecuencia", "nesdis-mareas"]),
   card("c6", "pregunta", pregunta="¿Por qué el ciclo de mareas dura 24 horas y 50 minutos, y no 24 horas justas?", correctaId="c", opciones=[
     ("a", "Porque el agua es lenta para moverse", "No: se debe a la Luna, que avanza en su órbita mientras la Tierra gira."),
     ("b", "Porque el Sol se atrasa cada día", "No: se debe a la Luna, que avanza en su órbita en el mismo sentido en que gira la Tierra."),
     ("c", "Porque la Luna avanza en el mismo sentido en que gira la Tierra, y la Tierra tarda unos 50 minutos más en alcanzarla", "¡Así es! Por eso el ciclo de mareas dura 24 horas y 50 minutos.")], fuentes=["noaa-frecuencia"]),
   card("c7", "revelar", titulo="Mareas más grandes", texto="Cada cierto tiempo, el Sol, la Tierra y la Luna quedan en línea: ocurre con luna nueva o luna llena. ¿Qué pasa entonces con las mareas?",
        revelado="Las mareas de la Luna y del Sol se suman y son más extremas: se llaman mareas vivas. Cuando se contrarrestan, las mareas son pequeñas y se llaman mareas muertas.", fuentes=["nesdis-mareas"]),
   card("c8", "dato", texto="Los continentes impiden que el agua siga perfectamente el tirón de la Luna. Por eso, en algunos lugares la diferencia entre la marea alta y la baja es pequeña.", fuentes=["nesdis-mareas"])],
  ("Las mareas", ["Se deben a la gravedad de la Luna y, en menor medida, del Sol.",
                  "El agua se abulta hacia la Luna y en el lado opuesto; por eso la mayoría de las costas tiene dos mareas altas y dos bajas cada 24 horas y 50 minutos.",
                  "Con luna nueva o llena, la Luna y el Sol se suman y hay mareas más grandes, llamadas mareas vivas."]),
  [src("noaa-causa", "NOAA, National Ocean Service", "What Causes Tides? (Tides and Water Levels)", "https://oceanservice.noaa.gov/education/tutorial_tides/tides02_cause.html", "Texto completo",
       ["Las mareas oceánicas resultan de la atracción gravitacional del Sol y la Luna sobre los océanos de la Tierra", "La fuerza generadora de mareas del Sol es cerca de la mitad de la de la Luna, porque el Sol está mucho más lejos", "La Luna es la fuerza dominante en las mareas de la Tierra"],
       ["c2", "c3"], HOY),
   src("noaa-frecuencia", "NOAA, National Ocean Service", "How frequent are tides?", "https://oceanservice.noaa.gov/facts/tidefrequency.html", "Texto completo",
       ["Las zonas costeras tienen dos mareas bajas y dos altas cada día lunar, de 24 horas y 50 minutos", "La Luna gira alrededor de la Tierra en el mismo sentido en que la Tierra gira; a la Tierra le toma 50 minutos extra 'alcanzar' a la Luna", "La atracción de la Luna es más fuerte en el lado que la mira; en el lado opuesto gana la inercia, el océano se abulta y hay marea alta", "Al girar la Tierra, distintas zonas quedan frente a la Luna y las mareas recorren el planeta"],
       ["c4", "c5", "c6"], HOY),
   src("nesdis-mareas", "NOAA, National Environmental Satellite, Data, and Information Service (NESDIS)", "What Causes Tides?", "https://www.nesdis.noaa.gov/about/k-12-education/oceans-coasts/what-causes-tides", "Texto completo",
       ["La fuerza de marea hace que la Tierra y su agua se abulten en el lado más cercano a la Luna y en el más lejano", "El ciclo de dos mareas altas y dos bajas ocurre la mayoría de los días en la mayoría de las costas del mundo; un ciclo dura 24 horas y 50 minutos", "Cuando la Tierra, la Luna y el Sol se alinean, con luna llena o nueva, las mareas lunares y solares se refuerzan y hay mareas más extremas, llamadas mareas vivas", "Cuando se contrarrestan, el resultado son mareas inusualmente pequeñas, llamadas mareas muertas", "Los continentes impiden que el agua siga perfectamente el tirón de la Luna; por eso en algunos lugares la diferencia entre marea alta y baja no es muy grande"],
       ["c1", "c4", "c5", "c7", "c8"], HOY)]))

# =================================================================== 12-01 bostezo (salud)
L = "bostezo"; A = arrow_def(L)
VIS[L] = {
 "c1": svg("Una persona bosteza y, al verla, a otra persona le dan ganas de bostezar",
   BG + A + face(80, 86, 40, True) + face(240, 86, 40, True) + arrow(L, 130, 86, 190, 86, 3) +
   text(80, 156, "bosteza", 16) + text(240, 156, "al verla, bosteza", 16) + text(160, 188, "¿para qué sirve?", 16)),
 "c2": svg("Un bostezo: se abre mucho la boca, se inspira aire profundamente y luego se exhala",
   BG + A + face(100, 96, 50, True) + arrow(L, 250, 70, 130, 110, 3) + arrow(L, 136, 128, 250, 150, 2) +
   text(250, 56, "inspiración profunda", 15) + text(250, 172, "luego, exhalación", 15) + text(100, 172, "boca muy abierta", 15)),
 "c4": svg("Hipótesis del enfriamiento: en estudios con ratas, la temperatura del cerebro subía antes del bostezo y bajaba poco después",
   BG + brain(160, 70, 1.4) + text(160, 24, "¿enfría el cerebro?", 16) +
   thermo(46, 92, 60, 0.85) + text(10, 186, "antes: sube", 15, "start") + thermo(270, 92, 60, 0.3) + text(312, 186, "después: baja", 15, "end") +
   text(160, 150, "estudios", 16) + text(160, 170, "con ratas", 16)),
 "c5": svg("Aún no hay una respuesta definitiva; sí se sabe que bostezamos más con sueño en la noche y al despertar",
   BG + moonc(70, 60, 22) + text(70, 112, "de noche,", 16) + text(70, 132, "con sueño", 16) +
   sunr(250, 60, 18) + text(250, 112, "al", 16) + text(250, 132, "despertar", 16) +
   text(160, 76, "?", 18) + text(160, 182, "sin respuesta definitiva", 16)),
 "c7": svg("Antes de nacer: un bebé dentro del útero ya bosteza",
   BG + ell(160, 96, 90, 74, "as-svg__soft") + disc(140, 86, 22, "as-svg__warm") + ell(150, 98, 6, 9, "as-svg__fill") +
   shape("M156 104 Q196 108 196 140 Q176 156 150 136 Z", "as-svg__warm") +
   text(270, 186, "útero", 16) + text(80, 186, "antes de nacer", 16)),
 "c8": svg("Las especies con cerebro más grande tienen bostezos más largos",
   BG + brain(66, 70, 0.6) + text(66, 116, "cerebro menor", 15) + box(130, 58, 50, 22, "as-svg__fill", 4) +
   brain(66, 150, 1.0) + text(66, 196, "cerebro mayor", 15) + box(130, 138, 160, 22, "as-svg__fill", 4) +
   text(225, 40, "duración del bostezo", 15) + text(225, 120, "más corto", 15) + text(225, 186, "más largo", 15)),
}
LOTE.append(lesson(L, "Salud", "salud",
  "¿Por qué bostezamos?", "Un gesto de todos los días que la ciencia aún estudia.",
  [card("c1", "portada", titulo="¿Por qué bostezamos?", texto="Todos bostezamos, y muchas veces nos dan ganas de bostezar al ver a otra persona hacerlo. ¿Para qué sirve un bostezo?", fuentes=["frontiers-bostezo"]),
   card("c2", "idea", titulo="Qué es un bostezo", texto="Un bostezo es una gran apertura de la boca con una inspiración profunda de aire, seguida de una exhalación.", fuentes=["frontiers-bostezo", "smithsonian-bostezo"]),
   card("c3", "pregunta", pregunta="¿Bostezamos para conseguir más oxígeno?", correctaId="a", opciones=[
     ("a", "No: respirar oxígeno puro no cambia cuánto bostezamos", "¡Correcto! Hace décadas se comprobó que ni el oxígeno puro ni más dióxido de carbono cambian la frecuencia de los bostezos."),
     ("b", "Sí: el bostezo llena la sangre de oxígeno", "No: no hay evidencia de que bostezar cambie el oxígeno en la sangre; esa explicación es un mito."),
     ("c", "Sí, es su única función", "No: la idea del oxígeno fue descartada por las investigaciones.")], fuentes=["frontiers-bostezo", "smithsonian-bostezo"]),
   card("c4", "idea", titulo="¿Un enfriador del cerebro?", texto="Una hipótesis propone que el bostezo ayuda a enfriar el cerebro. En estudios con ratas, la temperatura del cerebro subía antes de un bostezo y bajaba poco después.", fuentes=["frontiers-bostezo"]),
   card("c5", "idea", titulo="Todavía hay misterio", texto="Los científicos aún no tienen una respuesta definitiva sobre por qué bostezamos. Sí saben que solemos bostezar de noche, cuando tenemos sueño, y al despertar.", fuentes=["cleveland-bostezo", "frontiers-bostezo"]),
   card("c6", "pregunta", pregunta="¿Qué puede provocar un bostezo contagioso?", correctaId="c", opciones=[
     ("a", "Solo ver bostezar a un familiar", "No: puede provocarlo cualquier persona, e incluso oír, leer o pensar en un bostezo."),
     ("b", "Solo el aburrimiento", "No: el bostezo contagioso aparece al ver, oír, leer o pensar en un bostezo."),
     ("c", "Ver, oír, leer o incluso pensar en un bostezo", "¡Así es! Oír, leer o pensar en un bostezo también puede hacernos bostezar.")], fuentes=["smithsonian-bostezo", "sciam-bostezo"]),
   card("c7", "revelar", titulo="¿Desde cuándo bostezamos?", texto="Bostezamos toda la vida. ¿Cuándo empieza?",
        revelado="Antes de nacer: los bebés ya bostezan dentro del útero, antes de dar su primera respiración.", fuentes=["frontiers-bostezo", "smithsonian-bostezo"]),
   card("c8", "dato", texto="Un estudio encontró que las especies con cerebros más grandes, aunque no necesariamente con cuerpos más grandes, tienen bostezos más largos.", fuentes=["frontiers-bostezo"])],
  ("El bostezo", ["Un bostezo es una gran apertura de la boca con una inspiración profunda, seguida de una exhalación.",
                  "No sirve para conseguir más oxígeno; una hipótesis es que ayuda a enfriar el cerebro, pero aún no hay respuesta definitiva.",
                  "Es contagioso: ver, oír, leer o pensar en un bostezo puede provocarlo."]),
  [src("frontiers-bostezo", "Frontiers for Young Minds (Gallup y Eldakar, 2017)", "Yawns Are Cool", "https://kids.frontiersin.org/articles/10.3389/frym.2017.00052", "Artículo completo",
       ["El bostezo es una poderosa apertura de la mandíbula con una inspiración profunda de aire", "Ni respirar oxígeno puro ni aumentar el dióxido de carbono alteraron la frecuencia de bostezos en humanos", "Se propuso que los bostezos funcionan como mecanismo para enfriar el cerebro; en ratas, la temperatura cerebral subía antes de los bostezos y bajaba poco después", "El bostezo espontáneo ocurre a menudo de noche, con sueño, y al despertar", "Bostezamos cuando vemos a otros bostezar e incluso cuando leemos sobre bostezos", "Los humanos empiezan a bostezar en el útero, antes de su primera respiración", "Las especies con cerebros más grandes, pero no necesariamente con cuerpos más grandes, tienen bostezos más largos"],
       ["c1", "c2", "c3", "c4", "c5", "c7", "c8"], HOY),
   src("smithsonian-bostezo", "Smithsonian Magazine", "Why Do We Yawn and Why Is It Contagious?", "https://www.smithsonianmag.com/science-nature/why-do-we-yawn-and-why-is-it-contagious-3749674/", "Artículo completo (28-06-2013)",
       ["El bostezo es un estiramiento de la mandíbula, una gran apertura de la boca y una inspiración larga y profunda, seguida de una exhalación", "No hay evidencia de que bostezar afecte el oxígeno en la sangre; esa explicación es un mito", "Al oír, leer o pensar en la palabra o la acción, a menudo bostezamos", "Incluso los bebés bostezan dentro del útero"],
       ["c2", "c3", "c6", "c7"], HOY),
   src("cleveland-bostezo", "Cleveland Clinic", "Why Do You Yawn and Is It Contagious?", "https://health.clevelandclinic.org/why-do-you-yawn-and-is-it-contagious", "Texto completo",
       ["No tenemos una respuesta definitiva sobre por qué bostezamos"],
       ["c5"], HOY),
   src("sciam-bostezo", "Scientific American (respuesta de Mark A. W. Andrews, 2002)", "Why do we yawn when we are tired?", "https://www.scientificamerican.com/article/why-do-we-yawn-when-we-ar/", "Respuesta completa",
       ["Ver, oír o pensar en un bostezo puede desencadenarlo"],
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
        assert sum(c["tipo"] == "pregunta" for c in L_["tarjetas"]) == 2, L_["id"]
        for c in L_["tarjetas"]:
            for s in re.findall(r'font-size="([0-9.]+)"', c.get("visual", "")):
                assert 15 <= float(s) <= 18, (L_["id"], c["id"], s)
    for lid, rev, sha in write("lote13", LOTE):
        print(f"{lid} r{rev}  {sha[:12]}")
