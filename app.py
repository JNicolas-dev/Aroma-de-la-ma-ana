# Cafetería Aroma de la Mañana
# Aplicación web ejecutable basada en el notebook original.
# Los pedidos se mantienen en memoria durante la ejecución.

import html
import itertools
from abc import ABC, abstractmethod
from datetime import datetime
import gradio as gr
import os



# ===== Código original: celda 3 =====

import html
import itertools
from abc import ABC, abstractmethod
from datetime import datetime
import gradio as gr


# ===== Código original: celda 5 =====

COLORES = {'Factory Method': '#0f766e', 'Decorator': '#b45309', 'Abstract Factory': '#7c3aed', 'Facade': '#be123c', 'Strategy': '#2563eb', 'State': '#0891b2', 'cafe': '#6f4428'}
COLORES_PESTANAS = ['#b45309', '#0d9488', '#e11d48', '#2563eb', '#7c3aed']
COLORES_ESTADO = {'Recibido': '#2563eb', 'En preparación': '#d97706', 'Listo': '#16a34a', 'Entregado': '#6f4428', 'Cancelado': '#dc2626'}
CSS = '\n.cf{font-family:\'Segoe UI\',system-ui,-apple-system,Roboto,Arial,sans-serif;line-height:1.5}\n.cf .cf-head{background:linear-gradient(135deg,#3e2415 0%,#6f4428 55%,#9c6b3c 100%);border-radius:16px;\n  padding:22px 28px;box-shadow:0 6px 18px rgba(62,36,21,.32)}\n.cf .cf-head,.cf .cf-head *{color:#fff}\n.cf .cf-head h1{margin:0;font-size:1.8rem;font-weight:700;border:none}\n.cf .cf-head p{margin:4px 0 0;font-size:1.02rem;opacity:.9}\n\n.cf .cf-card{background:#fffaf3;border:1px solid #eadfcf;border-top:5px solid var(--c,#6f4428);\n  border-radius:14px;padding:16px 20px;margin:12px 0;box-shadow:0 4px 14px rgba(62,36,21,.10);\n  transition:transform .2s ease,box-shadow .2s ease}\n.cf .cf-card:hover{transform:translateY(-3px);box-shadow:0 10px 22px rgba(62,36,21,.16)}\n.cf .cf-card,.cf .cf-card *{color:#3a2618}\n.cf .cf-card h3{margin:0 0 8px;font-size:1.25rem;font-weight:700;border:none}\n.cf .cf-card .muted{color:#85705f}\n.cf .cf-card .cf-badge{display:inline-block;padding:2px 10px;border-radius:999px;font-size:.78rem;\n  font-weight:600;background:var(--c,#6f4428);color:#fff}\n\n.cf .cf-fade{animation:cf-fade .5s ease both}\n@keyframes cf-fade{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}\n\n.cf .cf-tabla{width:100%;border-collapse:collapse;margin-top:6px;font-size:.95rem}\n.cf .cf-tabla th{background:#f5ebdc;text-align:left;padding:8px 10px;border-bottom:2px solid var(--c,#cbb8a4);\n  font-size:.8rem;text-transform:uppercase;letter-spacing:.03em}\n.cf .cf-tabla td{background:#fffaf3;padding:8px 10px;border-bottom:1px solid #eee2d0;vertical-align:top}\n.cf .cf-tabla tr.total td{font-weight:800;border-top:2px solid var(--c,#6f4428)}\n.cf .cf-tabla tr.cambio td{background:#fde68a}\n\n.cf .cf-kpis{display:flex;flex-wrap:wrap;gap:12px;margin:8px 0}\n.cf .cf-kpi{flex:1 1 140px;background:#f8efe1;border:1px solid #eadbc4;border-radius:12px;padding:10px 14px}\n.cf .cf-card .cf-kpi b{display:block;font-size:1.55rem;color:var(--c,#6f4428)}\n.cf .cf-kpi span{font-size:.82rem}\n.cf .cf-card .cf-precio{font-size:1.9rem;font-weight:800;color:var(--c,#6f4428)}\n\n.cf .cf-grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;align-items:start}\n.cf .cf-grid2 .cf-tabla{table-layout:fixed}\n.cf .cf-grid2 .cf-tabla th:first-child,.cf .cf-grid2 .cf-tabla td:first-child{width:61%}\n.cf .cf-fija{table-layout:fixed}\n.cf .cf-fija th:first-child,.cf .cf-fija td:first-child{width:30.5%}\n.cf .cf-grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}\n@media(max-width:860px){.cf .cf-grid2,.cf .cf-grid4{grid-template-columns:1fr}}\n.cf .cf-panel{display:flex;flex-wrap:wrap;gap:18px;align-items:center}\n.cf .cf-panel .cf-taza{flex:0 0 auto;text-align:center}\n.cf .cf-panel .cf-capas{flex:1 1 260px}\n\n.cf .cf-aviso{border-radius:10px;padding:10px 14px;margin:10px 0;border:1px solid}\n.cf .cf-aviso,.cf .cf-aviso *{color:#3a2618}\n.cf .cf-aviso.ok{background:#ecfdf5;border-color:#6ee7b7}\n.cf .cf-aviso.error{background:#fef2f2;border-color:#fca5a5}\n.cf .cf-aviso.info{background:#fff7ed;border-color:#fdba74}\n\n.cf .cf-detalle{border-left:5px solid var(--c,#6f4428);background:#f8efe1;border-radius:10px;padding:10px 16px;margin:10px 0}\n.cf .cf-detalle,.cf .cf-detalle *{color:#4a3526}\n.cf .cf-detalle b.t{display:block;font-size:1.02rem;margin-bottom:4px;color:#3a2618}\n\n.cf .cf-ayuda{margin:6px 2px 0;font-size:1.02rem;color:var(--body-text-color,#3a2618)}\n.cf .cf-mono{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.88rem}\n\n.cf .cf-linea{margin:10px 0 4px 10px;padding-left:24px;border-left:3px solid #d9c7b0}\n.cf .cf-paso{position:relative;margin:0 0 14px;animation:cf-fade .5s ease both}\n.cf .cf-paso::before{content:"";position:absolute;left:-33px;top:5px;width:14px;height:14px;border-radius:50%;\n  background:var(--c);border:3px solid #fffaf3;box-shadow:0 0 0 2px var(--c)}\n.cf .cf-paso .tt{font-size:1.02rem;font-weight:700}\n.cf .cf-paso.pendiente{opacity:.45}\n.cf .cf-paso.pendiente::before{background:#d9c7b0;box-shadow:0 0 0 2px #d9c7b0}\n.cf .cf-paso.actual::before{width:18px;height:18px;left:-35px;top:3px;box-shadow:0 0 0 3px var(--c),0 0 12px var(--c)}\n\n.cf .cf-ticket{max-width:380px;margin:10px auto;background:#fffdf7;border:1px dashed #b9a58f;border-radius:6px;\n  padding:16px 20px;font-family:ui-monospace,Menlo,Consolas,monospace;box-shadow:0 4px 14px rgba(62,36,21,.14);\n  animation:cf-fade .6s ease both}\n.cf .cf-ticket,.cf .cf-ticket *{color:#2b2118}\n.cf .cf-ticket h4{margin:0;text-align:center;font-size:1.05rem;border:none}\n.cf .cf-ticket .centro{text-align:center;font-size:.82rem}\n.cf .cf-ticket hr{border:none;border-top:2px dashed #b9a58f;margin:10px 0}\n.cf .cf-ticket .fila{display:flex;justify-content:space-between;font-size:.92rem}\n.cf .cf-ticket .fila.total{font-weight:800;font-size:1.05rem}\n\n/* ---- Taza ---- */\n.cf svg.cf-svg{display:block;margin:0 auto;max-width:100%;height:auto}\n.cf .cf-sube,.cf .cf-infla,.cf .cf-aparece{transform-box:fill-box}\n.cf .cf-sube{transform-origin:bottom center;animation:cf-sube .7s ease-out both}\n.cf .cf-infla{transform-origin:bottom center;animation:cf-infla .7s ease-out both}\n.cf .cf-aparece{transform-origin:center;animation:cf-aparece .5s ease-out both}\n.cf .cf-cae{animation:cf-cae .9s ease-in both}\n.cf .cf-vapor{animation:cf-vapor 3s ease-in-out infinite}\n@keyframes cf-sube{from{transform:translateY(40px) scaleY(.2);opacity:0}to{transform:none;opacity:1}}\n@keyframes cf-infla{from{transform:scaleY(.1);opacity:0}to{transform:none;opacity:1}}\n@keyframes cf-aparece{from{transform:scale(0);opacity:0}to{transform:scale(1);opacity:1}}\n@keyframes cf-cae{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}\n@keyframes cf-vapor{0%,100%{opacity:.15;transform:translateY(0)}50%{opacity:.5;transform:translateY(-5px)}}\n'
CSS += ''.join(('#tabs-cf button[role="tab"]:nth-child(%d)[aria-selected="true"]{color:%s !important;font-weight:700}\n#tabs-cf button[role="tab"]:nth-child(%d)[aria-selected="true"]::after{background:%s !important;background-color:%s !important}\n' % (i + 1, c, i + 1, c, c) for i, c in enumerate(COLORES_PESTANAS)))
CSS += '#tabs-cf button[role="tab"]{font-size:1rem}\n'
CSS += '#tabs-cf{--slider-color:#b45309;--checkbox-background-color-selected:#b45309;--checkbox-border-color-selected:#b45309}\n'
CSS += 'input[type="range"],input[type="radio"],input[type="checkbox"]{accent-color:#b45309}\n'
CSS += '#btn-confirmar{background:linear-gradient(135deg,#4a2c17,#9c6b3c) !important;color:#fff !important;border:none !important;font-weight:600 !important}\n'

def cop(n):
    n = int(round(n))
    return ('-' if n < 0 else '') + '$' + f'{abs(n):,}'.replace(',', '.')

def esc(x):
    return html.escape(str(x))

def envolver(contenido):
    return f'<div class="cf">{contenido}</div>'

def ver(html_envuelto):
    display(HTML(f'<style>{CSS}</style>' + html_envuelto))

def mostrar(contenido):
    ver(envolver(contenido))

def encabezado(titulo, frase):
    return f'<div class="cf-head"><h1>{esc(titulo)}</h1><p>{esc(frase)}</p></div>'

def insignia(texto, color):
    return f'<span class="cf-badge" style="--c:{color}">{esc(texto)}</span>'

def tarjeta(titulo, cuerpo, color, animar=True):
    anim = ' cf-fade' if animar else ''
    return f'<div class="cf-card{anim}" style="--c:{color}"><h3>{titulo}</h3>{cuerpo}</div>'

def kpis(items, color):
    celdas = ''.join((f'<div class="cf-kpi"><b>{esc(v)}</b><span class="muted">{esc(t)}</span></div>' for v, t in items))
    return f'<div class="cf-kpis" style="--c:{color}">{celdas}</div>'

def tabla_html(encabezados, filas, color='#6f4428', clases=None, fija=False):
    clases = clases or {}
    cab = ''.join((f'<th>{esc(h)}</th>' for h in encabezados))
    cuerpo = ''.join((f'''<tr class="{clases.get(i, '')}">''' + ''.join((f'<td>{c}</td>' for c in fila)) + '</tr>' for i, fila in enumerate(filas)))
    css = 'cf-tabla cf-fija' if fija else 'cf-tabla'
    return f'<table class="{css}" style="--c:{color}"><thead><tr>{cab}</tr></thead><tbody>{cuerpo}</tbody></table>'

def aviso(texto, tipo='info'):
    return f'<div class="cf-aviso {tipo} cf-fade">{texto}</div>'

def bloque_detalle(titulo, cuerpo, color='#6f4428'):
    return f'<div class="cf-detalle" style="--c:{color}"><b class="t">{esc(titulo)}</b>{cuerpo}</div>'

def linea_tiempo(pasos, detalle=False):
    partes = []
    for p in pasos:
        marca = ''
        if detalle:
            clase = f""" <span class="muted cf-mono">{esc(p['clase'])}</span>""" if p.get('clase') else ''
            marca = f"{insignia(p['patron'], p['color'])}{clase}"
        partes.append(f"""<div class="cf-paso {p.get('css', '')}" style="--c:{p['color']}">{marca}<div class="tt">{p['titulo']}</div><div class="muted">{p['detalle']}</div></div>""")
    return '<div class="cf-linea">' + ''.join(partes) + '</div>'

def ui_error(mensaje):
    return envolver(aviso(f'<b>No se pudo completar.</b> {esc(mensaje)}', 'error'))
VISUAL_BASE = {'Espresso': {'escala': 0.75, 'nivel': 0.45, 'color': '#3b1f0e', 'espuma': 0}, 'Americano': {'escala': 0.95, 'nivel': 0.7, 'color': '#4a2810', 'espuma': 0}, 'Latte': {'escala': 1.15, 'nivel': 0.8, 'color': '#c9a47c', 'espuma': 0}, 'Cappuccino': {'escala': 1.0, 'nivel': 0.75, 'color': '#7a4a26', 'espuma': 1}}
VISUAL_DEFECTO = {'escala': 1.0, 'nivel': 0.7, 'color': '#5a3318', 'espuma': 0}
_UID = itertools.count(1)

def taza_html(capas, ancho=None, envase='Para tomar aquí'):
    base = capas[0]['clave']
    extras = [c['clave'] for c in capas[1:] if c.get('tipo', 'extra') == 'extra']
    v = VISUAL_BASE.get(base, VISUAL_DEFECTO)
    w = int(ancho or 210 * v['escala'])
    cid = f'taza{next(_UID)}'
    y_top = 190 - v['nivel'] * 110
    y_sup = y_top - (22 if 'Crema' in extras else 12 if v['espuma'] else 0)
    llevar = envase == 'Para llevar'
    cuerpo = 'M52 70 L168 70 L152 192 L68 192 Z' if llevar else 'M50 70 L170 70 L150 190 Q110 212 70 190 Z'
    partes = [f'''<rect x="40" y="{y_top:.1f}" width="140" height="{215 - y_top:.1f}" fill="{v['color']}" class="cf-sube"/>''']
    if 'Shot extra' in extras:
        partes.append('<rect x="40" y="166" width="140" height="52" fill="#1e0f06" class="cf-sube" style="animation-delay:.05s"/>')
    if 'Leche' in extras:
        partes.append(f'<rect x="40" y="{y_top:.1f}" width="140" height="{(215 - y_top) * 0.42:.1f}" fill="#f6eddf" opacity=".92" class="cf-sube" style="animation-delay:.1s"/>')
    if v['espuma']:
        partes.append(f'<path d="M50 {y_top:.1f} Q110 {y_top - 26:.1f} 170 {y_top:.1f} Z" fill="#f0dcb8" stroke="#dcc294" stroke-width="1.5" class="cf-infla"/>')
    if 'Crema' in extras:
        partes.append(f'<path d="M48 {y_top:.1f} Q110 {y_top - 46:.1f} 172 {y_top:.1f} Z" fill="#f7e8c8" stroke="#dcc294" stroke-width="1.5" class="cf-infla" style="animation-delay:.15s"/>')
    if 'Jarabe' in extras:
        partes.append(f'<path d="M78 {y_sup + 4:.1f} Q94 {y_sup - 4:.1f} 110 {y_sup + 4:.1f} T142 {y_sup + 4:.1f}" stroke="#d99a1f" stroke-width="3.5" fill="none" stroke-linecap="round" class="cf-aparece" style="animation-delay:.55s"/>')
    if 'Canela' in extras:
        for i, (x, dy) in enumerate([(84, 6), (104, 2), (126, 6), (143, 3), (94, 10), (116, 11), (136, 11)]):
            partes.append(f'<circle cx="{x}" cy="{y_sup + dy:.1f}" r="2.7" fill="#7a3e18" class="cf-aparece" style="animation-delay:{0.3 + i * 0.07:.2f}s"/>')
    hilo = ''
    if 'Jarabe' in extras:
        hilo = f'<path d="M110 {(74 if llevar else 8)} L110 {y_sup:.1f}" stroke="#d99a1f" stroke-width="5" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1" class="cf-cae"/>'
    vapor = '<path d="M88 52 q-8 -12 0 -22 q8 -10 0 -22" stroke="#b9a58f" stroke-width="3" fill="none" class="cf-vapor"/><path d="M134 52 q-8 -12 0 -22 q8 -10 0 -22" stroke="#b9a58f" stroke-width="3" fill="none" class="cf-vapor" style="animation-delay:1.2s"/>'
    if llevar:
        base_svg = '<ellipse cx="110" cy="198" rx="62" ry="8" fill="#e4d5c3"/>'
        cuerpo_svg = f'<path d="{cuerpo}" fill="#f5efe6"/>'
        contorno = f'<path d="{cuerpo}" fill="none" stroke="#c9b49a" stroke-width="3"/>'
        extra_svg = '<path d="M57.5 112 L162.5 112 L155.9 162 L64.1 162 Z" fill="#b8794a" opacity=".82"/><path d="M59 124 L161 124" stroke="#fff3dc" stroke-width="2" opacity=".7"/><rect x="46" y="58" width="128" height="13" rx="5" fill="#4a2c17"/><rect x="56" y="49" width="108" height="10" rx="4" fill="#3a2618"/>'
    else:
        base_svg = '<ellipse cx="110" cy="208" rx="95" ry="11" fill="#e4d5c3"/><path d="M178 202 L216 190" stroke="#c9b49a" stroke-width="3.5" stroke-linecap="round"/><ellipse cx="218" cy="189" rx="7" ry="4" fill="#d9c7b0" transform="rotate(-18 218 189)"/><path d="M168 88 C 214 88 214 152 158 158" fill="none" stroke="#d9c7b0" stroke-width="15" stroke-linecap="round"/><path d="M168 88 C 214 88 214 152 158 158" fill="none" stroke="#fbf6ee" stroke-width="9" stroke-linecap="round"/>'
        cuerpo_svg = f'<path d="{cuerpo}" fill="#fbf6ee"/>'
        contorno = f'<path d="{cuerpo}" fill="none" stroke="#c9b49a" stroke-width="3"/>'
        extra_svg = ''
    svg = f'''<svg class="cf-svg" viewBox="0 0 240 230" width="{w}" role="img" aria-label="Taza de {esc(base)}"><defs><clipPath id="{cid}"><path d="{cuerpo}"/></clipPath></defs>{base_svg}{cuerpo_svg}<g clip-path="url(#{cid})">{''.join(partes)}</g>{contorno}{extra_svg}{hilo}{vapor}</svg>'''
    return svg


# ===== Código original: celda 7 =====

BASES = {'Espresso': 5000, 'Americano': 6000, 'Latte': 8000, 'Cappuccino': 9000}
EXTRAS = {'Leche': 1000, 'Jarabe': 1500, 'Shot extra': 2000, 'Crema': 1500, 'Canela': 500}
EXTRAS_ORDEN = list(EXTRAS)
ICONOS_EXTRA = {'Leche': '🥛', 'Jarabe': '🍯', 'Shot extra': '⚡', 'Crema': '☁️', 'Canela': '🌰'}
PREPARACION = {'Espresso': ['Moler los granos', 'Extraer un shot de espresso'], 'Americano': ['Extraer un shot de espresso', 'Agregar agua caliente'], 'Latte': ['Extraer un shot de espresso', 'Calentar la leche', 'Servir la leche sobre el espresso'], 'Cappuccino': ['Extraer un shot de espresso', 'Calentar y espumar la leche', 'Servir con una capa de espuma']}
PASO_EXTRA = {'Leche': 'Agregar un poco más de leche', 'Jarabe': 'Agregar el jarabe', 'Shot extra': 'Agregar un segundo shot de espresso', 'Crema': 'Cubrir con crema', 'Canela': 'Espolvorear canela'}
TAMANOS = {'Pequeño': 0, 'Mediano': 1500, 'Grande': 2500}
ACOMPANAMIENTOS = {'Pan': 3000, 'Croissant': 4500, 'Brownie': 5000, 'Galleta': 2500}
ICONOS_ACOMP = {'Pan': '🍞', 'Croissant': '🥐', 'Brownie': '🍫', 'Galleta': '🍪'}
MODOS = ['Para tomar aquí', 'Para llevar']
ENVASES = {'Para tomar aquí': [('Recipiente', 'Taza de cerámica', 0), ('Cubierta', 'Platillo', 0), ('Accesorio', 'Cucharita', 0)], 'Para llevar': [('Recipiente', 'Vaso de cartón', 200), ('Cubierta', 'Tapa', 100), ('Accesorio', 'Manga térmica', 200)]}


# ===== Código original: celda 9 =====

class Bebida(ABC):

    @abstractmethod
    def nombre(self):
        ...

    @abstractmethod
    def costo(self):
        ...

    @abstractmethod
    def descripcion(self):
        ...

    @abstractmethod
    def capas(self):
        ...

    @abstractmethod
    def preparacion(self):
        ...

class FichaDeBase:
    NOMBRE = ''

    def nombre(self):
        return self.NOMBRE

    def costo(self):
        return BASES[self.NOMBRE]

    def descripcion(self):
        return self.NOMBRE

    def capas(self):
        return [{'tipo': 'base', 'clave': self.NOMBRE, 'etiqueta': self.NOMBRE, 'precio': BASES[self.NOMBRE]}]

    def preparacion(self):
        return list(PREPARACION[self.NOMBRE])

class Espresso(FichaDeBase, Bebida):
    NOMBRE = 'Espresso'

class Americano(FichaDeBase, Bebida):
    NOMBRE = 'Americano'

class Latte(FichaDeBase, Bebida):
    NOMBRE = 'Latte'

class Cappuccino(FichaDeBase, Bebida):
    NOMBRE = 'Cappuccino'

class CreadorBebida(ABC):

    @abstractmethod
    def crear_bebida(self):
        ...

    def preparar(self):
        bebida = self.crear_bebida()
        return {'bebida': bebida, 'pasos': bebida.preparacion()}

class CreadorEspresso(CreadorBebida):

    def crear_bebida(self):
        return Espresso()

class CreadorAmericano(CreadorBebida):

    def crear_bebida(self):
        return Americano()

class CreadorLatte(CreadorBebida):

    def crear_bebida(self):
        return Latte()

class CreadorCappuccino(CreadorBebida):

    def crear_bebida(self):
        return Cappuccino()
CREADORES = {'Espresso': CreadorEspresso(), 'Americano': CreadorAmericano(), 'Latte': CreadorLatte(), 'Cappuccino': CreadorCappuccino()}


# ===== Código original: celda 11 =====

def datos_base(base, creadores=None):
    creadores = creadores or CREADORES
    if base not in creadores:
        raise ValueError(f'No existe la base «{base}».')
    creador = creadores[base]
    preparado = creador.preparar()
    bebida = preparado['bebida']
    return {'base': base, 'creador': type(creador).__name__, 'producto': type(bebida).__name__, 'precio': bebida.costo(), 'pasos': preparado['pasos'], 'capas': bebida.capas()}

def ui_bases(lista, detalle=False):
    col = COLORES['Factory Method']
    tarjetas = ''
    for d in lista:
        pasos = '<ol>' + ''.join((f'<li>{esc(p)}</li>' for p in d['pasos'])) + '</ol>'
        extra = f"""<p class="muted cf-mono">{esc(d['creador'])}.preparar() → {esc(d['producto'])}</p>""" if detalle else ''
        tarjetas += tarjeta(esc(d['base']), f"""<div class="cf-taza">{taza_html(d['capas'], 150)}</div><p class="cf-precio">{cop(d['precio'])}</p>{pasos}{extra}""", col)
    salida = f'<div class="cf-grid2">{tarjetas}</div>'
    if detalle:
        salida += bloque_detalle('Qué pasó en el patrón', '<p>Cada creador llamó a su método fábrica <code>crear_bebida()</code> y <code>preparar()</code> usó la bebida recibida sin comprobar de qué base era.</p>', col)
    return envolver(salida)
datos_bases = [datos_base(b) for b in CREADORES]


# ===== Código original: celda 13 =====

class Moca(Bebida):

    def nombre(self):
        return 'Moca'

    def costo(self):
        return 9500

    def descripcion(self):
        return 'Moca'

    def capas(self):
        return [{'tipo': 'base', 'clave': 'Moca', 'etiqueta': 'Moca', 'precio': 9500}]

    def preparacion(self):
        return ['Extraer un shot de espresso', 'Mezclar el chocolate con leche caliente', 'Servir sobre el espresso']

class CreadorMoca(CreadorBebida):

    def crear_bebida(self):
        return Moca()
creadores_ampliados = dict(CREADORES)
creadores_ampliados['Moca'] = CreadorMoca()


# ===== Código original: celda 15 =====

class DecoradorBebida(Bebida):
    EXTRA = ''
    TIPO = 'extra'

    def __init__(self, bebida):
        self._bebida = bebida

    def interior(self):
        return self._bebida

    def precio_extra(self):
        return EXTRAS[self.EXTRA]

    def paso(self):
        return PASO_EXTRA[self.EXTRA]

    def nombre(self):
        return self._bebida.nombre()

    def costo(self):
        return self._bebida.costo() + self.precio_extra()

    def descripcion(self):
        return f'{self._bebida.descripcion()} + {self.EXTRA}'

    def capas(self):
        return self._bebida.capas() + [{'tipo': self.TIPO, 'clave': self.EXTRA, 'etiqueta': self.EXTRA, 'precio': self.precio_extra()}]

    def preparacion(self):
        return self._bebida.preparacion() + [self.paso()]

class ConLeche(DecoradorBebida):
    EXTRA = 'Leche'

class ConJarabe(DecoradorBebida):
    EXTRA = 'Jarabe'

class ConShotExtra(DecoradorBebida):
    EXTRA = 'Shot extra'

class ConCrema(DecoradorBebida):
    EXTRA = 'Crema'

class ConCanela(DecoradorBebida):
    EXTRA = 'Canela'
DECORADORES = {'Leche': ConLeche, 'Jarabe': ConJarabe, 'Shot extra': ConShotExtra, 'Crema': ConCrema, 'Canela': ConCanela}

class DecoradorTamano(DecoradorBebida):
    TIPO = 'tamano'

    def precio_extra(self):
        return TAMANOS[self.EXTRA]

    def paso(self):
        return f'Servir en tamaño {self.EXTRA.lower()}'

    def descripcion(self):
        return f'{self._bebida.descripcion()} (tamaño {self.EXTRA.lower()})'

class ConTamanoMediano(DecoradorTamano):
    EXTRA = 'Mediano'

class ConTamanoGrande(DecoradorTamano):
    EXTRA = 'Grande'
DECORADORES_TAMANO = {'Mediano': ConTamanoMediano, 'Grande': ConTamanoGrande}

def armar_bebida(base, extras, creadores=None, tamano='Pequeño'):
    creadores = creadores or CREADORES
    if base not in creadores:
        raise ValueError(f'No existe la base «{base}».')
    preparado = creadores[base].preparar()
    bebida = preparado['bebida']
    for nombre in extras:
        if nombre not in DECORADORES:
            raise ValueError(f'No existe el extra «{nombre}».')
        bebida = DECORADORES[nombre](bebida)
    if tamano not in TAMANOS:
        raise ValueError(f'No existe el tamaño «{tamano}».')
    if tamano in DECORADORES_TAMANO:
        bebida = DECORADORES_TAMANO[tamano](bebida)
    return {'bebida': bebida, 'pasos_base': preparado['pasos']}


# ===== Código original: celda 17 =====

ICONO_BASE = '☕'

def estructura(bebida):
    nombre = type(bebida).__name__
    return f'{nombre}({estructura(bebida.interior())})' if isinstance(bebida, DecoradorBebida) else nombre

def panel_html(bebida, ancho=None, color=None, envase=None):
    color = color or COLORES['cafe']
    capas = bebida.capas()
    tipos = {'base': 'Base', 'extra': 'Extra', 'tamano': 'Tamaño'}
    filas = [[tipos[c['tipo']], f"{ICONOS_EXTRA.get(c['clave'], '📏' if c['tipo'] == 'tamano' else ICONO_BASE)} {esc(c['etiqueta'])}", cop(c['precio'])] for c in capas]
    total = bebida.costo()
    if envase:
        piezas = ', '.join((p['nombre'].lower() for p in envase['piezas']))
        filas.append(['Envase', f"""{esc(envase['modo'])} <span class="muted">({esc(piezas)})</span>""", cop(envase['precio'])])
        total += envase['precio']
    filas.append(['', '<b>Total</b>', f'<b>{cop(total)}</b>'])
    tabla = tabla_html(['Capa', 'Detalle', 'Precio'], filas, color, {len(filas) - 1: 'total'})
    modo = envase['modo'] if envase else 'Para tomar aquí'
    return f'<div class="cf-panel"><div class="cf-taza">{taza_html(capas, ancho, modo)}</div><div class="cf-capas">{tabla}</div></div>'

def ui_taza_panel(bebida, detalle=False, titulo='Tu café', envase=None):
    col = COLORES['Decorator'] if detalle else COLORES['cafe']
    salida = tarjeta(esc(titulo), f'<p class="muted">{esc(bebida.descripcion())}</p>' + panel_html(bebida, color=col, envase=envase), col)
    if detalle:
        salida += bloque_detalle('Qué pasó en el patrón', f'<p>Estructura: <code>{esc(estructura(bebida))}</code>. Cada extra envolvió a la bebida anterior y sumó su precio y su capa. Capas: <b>{len(bebida.capas())}</b> · Total: <b>{cop(bebida.costo())}</b>.</p>', col)
    return envolver(salida)
pruebas = [('Latte + Jarabe + Crema', 'Latte', ['Jarabe', 'Crema']), ('Latte + Crema + Jarabe (orden inverso)', 'Latte', ['Crema', 'Jarabe']), ('Cappuccino + Shot extra + Canela', 'Cappuccino', ['Shot extra', 'Canela']), ('Latte + Jarabe + Crema, tamaño Mediano', 'Latte', ['Jarabe', 'Crema'], 'Mediano')]


# ===== Código original: celda 19 =====

class PiezaEnvase(ABC):
    TIPO = ''

    def __init__(self, nombre, precio):
        self._nombre, self._precio = (nombre, precio)

    def nombre(self):
        return self._nombre

    def costo(self):
        return self._precio

class Recipiente(PiezaEnvase):
    TIPO = 'Recipiente'

class Cubierta(PiezaEnvase):
    TIPO = 'Cubierta'

class Accesorio(PiezaEnvase):
    TIPO = 'Accesorio'

class TazaCeramica(Recipiente):

    def __init__(self):
        super().__init__(*next((x[1:] for x in ENVASES['Para tomar aquí'] if x[0] == 'Recipiente')))

class Platillo(Cubierta):

    def __init__(self):
        super().__init__(*next((x[1:] for x in ENVASES['Para tomar aquí'] if x[0] == 'Cubierta')))

class Cucharita(Accesorio):

    def __init__(self):
        super().__init__(*next((x[1:] for x in ENVASES['Para tomar aquí'] if x[0] == 'Accesorio')))

class VasoCarton(Recipiente):

    def __init__(self):
        super().__init__(*next((x[1:] for x in ENVASES['Para llevar'] if x[0] == 'Recipiente')))

class Tapa(Cubierta):

    def __init__(self):
        super().__init__(*next((x[1:] for x in ENVASES['Para llevar'] if x[0] == 'Cubierta')))

class MangaTermica(Accesorio):

    def __init__(self):
        super().__init__(*next((x[1:] for x in ENVASES['Para llevar'] if x[0] == 'Accesorio')))

class FabricaEnvase(ABC):
    MODO = ''

    @abstractmethod
    def crear_recipiente(self):
        ...

    @abstractmethod
    def crear_cubierta(self):
        ...

    @abstractmethod
    def crear_accesorio(self):
        ...

class FabricaParaAqui(FabricaEnvase):
    MODO = 'Para tomar aquí'

    def crear_recipiente(self):
        return TazaCeramica()

    def crear_cubierta(self):
        return Platillo()

    def crear_accesorio(self):
        return Cucharita()

class FabricaParaLlevar(FabricaEnvase):
    MODO = 'Para llevar'

    def crear_recipiente(self):
        return VasoCarton()

    def crear_cubierta(self):
        return Tapa()

    def crear_accesorio(self):
        return MangaTermica()
FABRICAS = {'Para tomar aquí': FabricaParaAqui(), 'Para llevar': FabricaParaLlevar()}

def armar_envase(fabrica):
    piezas = [fabrica.crear_recipiente(), fabrica.crear_cubierta(), fabrica.crear_accesorio()]
    return {'modo': fabrica.MODO, 'fabrica': type(fabrica).__name__, 'piezas': [{'tipo': p.TIPO, 'nombre': p.nombre(), 'clase': type(p).__name__, 'precio': p.costo()} for p in piezas], 'precio': sum((p.costo() for p in piezas))}


# ===== Código original: celda 21 =====

def ui_envases(lista, detalle=False):
    col = COLORES['Abstract Factory']
    capas_ej = armar_bebida('Latte', ['Jarabe'])['bebida'].capas()
    tarjetas = ''
    for e in lista:
        filas = [[esc(p['tipo']), esc(p['nombre']), cop(p['precio'])] for p in e['piezas']]
        filas.append(['', '<b>Total del envase</b>', f"<b>{cop(e['precio'])}</b>"])
        extra = f"""<p class="muted cf-mono">{esc(e['fabrica'])} → """ + ' + '.join((esc(p['clase']) for p in e['piezas'])) + '</p>' if detalle else ''
        tarjetas += tarjeta(esc(e['modo']), f"""<div class="cf-taza">{taza_html(capas_ej, 150, e['modo'])}</div>""" + tabla_html(['Pieza', 'Nombre', 'Precio'], filas, col, {len(filas) - 1: 'total'}) + extra, col)
    salida = f'<div class="cf-grid2">{tarjetas}</div>'
    if detalle:
        salida += bloque_detalle('Qué pasó en el patrón', '<p><code>armar_envase()</code> recibió una fábrica y le pidió recipiente, cubierta y accesorio. Es el mismo código para las dos opciones; cada fábrica entregó solo piezas de su familia.</p>', col)
    return envolver(salida)
envases = [armar_envase(f) for f in FABRICAS.values()]
ENVASES['Para llevar ecológico'] = [('Recipiente', 'Vaso compostable', 300), ('Cubierta', 'Tapa de fibra', 150), ('Accesorio', 'Manga de cartón reciclado', 150)]

class VasoCompostable(Recipiente):

    def __init__(self):
        super().__init__(*next((x[1:] for x in ENVASES['Para llevar ecológico'] if x[0] == 'Recipiente')))

class TapaFibra(Cubierta):

    def __init__(self):
        super().__init__(*next((x[1:] for x in ENVASES['Para llevar ecológico'] if x[0] == 'Cubierta')))

class MangaReciclada(Accesorio):

    def __init__(self):
        super().__init__(*next((x[1:] for x in ENVASES['Para llevar ecológico'] if x[0] == 'Accesorio')))

class FabricaParaLlevarEcologico(FabricaEnvase):
    MODO = 'Para llevar ecológico'

    def crear_recipiente(self):
        return VasoCompostable()

    def crear_cubierta(self):
        return TapaFibra()

    def crear_accesorio(self):
        return MangaReciclada()
fabricas_ampliadas = dict(FABRICAS)
fabricas_ampliadas['Para llevar ecológico'] = FabricaParaLlevarEcologico()
nuevo = armar_envase(fabricas_ampliadas['Para llevar ecológico'])
del ENVASES['Para llevar ecológico']


# ===== Código original: celda 23 =====

class EstrategiaDescuento(ABC):
    nombre = ''
    descripcion = ''

    @abstractmethod
    def aplicar(self, pedido):
        ...

    def _si(self, monto, mensaje):
        return {'aplica': True, 'monto': int(round(monto)), 'mensaje': mensaje}

    def _no(self, mensaje):
        return {'aplica': False, 'monto': 0, 'mensaje': mensaje}

class SinDescuento(EstrategiaDescuento):
    nombre, descripcion = ('Sin descuento', 'Se cobra el precio completo.')

    def aplicar(self, pedido):
        return self._si(0, 'Sin descuento.')

class DescuentoEstudiante(EstrategiaDescuento):
    nombre, descripcion = ('Estudiante', '10% de descuento sobre el total.')

    def aplicar(self, pedido):
        return self._si(pedido['subtotal'] * 0.1, '10% de descuento de estudiante.')

class DescuentoManana(EstrategiaDescuento):
    nombre, descripcion = ('Promoción de la mañana', '15% de descuento sobre el total.')

    def aplicar(self, pedido):
        return self._si(pedido['subtotal'] * 0.15, '15% de descuento por la promoción de la mañana.')

class DescuentoVasoPropio(EstrategiaDescuento):
    nombre, descripcion = ('Vaso propio', 'Descuenta el costo del envase; solo para llevar.')

    def aplicar(self, pedido):
        if pedido['modo'] != 'Para llevar':
            return self._no('El descuento por vaso propio solo aplica a pedidos para llevar.')
        return self._si(pedido['precio_envase'], 'Se descuenta el envase porque traes tu vaso.')

class CalculadoraTotal:

    def __init__(self, estrategia=None):
        self._estrategia = estrategia

    def set_estrategia(self, estrategia):
        self._estrategia = estrategia

    def calcular(self, pedido):
        if self._estrategia is None:
            raise ValueError('Elige un descuento.')
        e = self._estrategia
        d = e.aplicar(pedido)
        monto = d['monto'] if d['aplica'] else 0
        return {'descuento': e.nombre, 'clase': type(e).__name__, 'aplica': d['aplica'], 'monto': monto, 'mensaje': d['mensaje'], 'subtotal': pedido['subtotal'], 'total': pedido['subtotal'] - monto}
DESCUENTOS = {e.nombre: e for e in (SinDescuento(), DescuentoEstudiante(), DescuentoManana(), DescuentoVasoPropio())}

def armar_pedido(base, extras=(), tamano='Pequeño', modo='Para tomar aquí', acompanamiento=None, descuento='Sin descuento', descuentos=None):
    descuentos = descuentos or DESCUENTOS
    if modo not in FABRICAS:
        raise ValueError(f'No existe la opción «{modo}».')
    if acompanamiento and acompanamiento not in ACOMPANAMIENTOS:
        raise ValueError(f'No existe el acompañamiento «{acompanamiento}».')
    if descuento not in descuentos:
        raise ValueError(f'No existe el descuento «{descuento}».')
    bebida = armar_bebida(base, extras, tamano=tamano)['bebida']
    envase = armar_envase(FABRICAS[modo])
    acomp = {'nombre': acompanamiento, 'precio': ACOMPANAMIENTOS[acompanamiento]} if acompanamiento else None
    subtotal = bebida.costo() + envase['precio'] + (acomp['precio'] if acomp else 0)
    datos = {'base': base, 'extras': list(extras), 'tamano': tamano, 'modo': modo, 'acompanamiento': acompanamiento, 'precio_envase': envase['precio'], 'subtotal': subtotal}
    cuenta = CalculadoraTotal(descuentos[descuento]).calcular(datos)
    return {'bebida': bebida, 'envase': envase, 'acompanamiento': acomp, 'subtotal': subtotal, 'descuento': cuenta, 'total': cuenta['total'], 'datos': datos}


# ===== Código original: celda 25 =====

def comparar_descuentos(datos, descuentos=None):
    calculadora = CalculadoraTotal()
    filas = []
    for nombre, estrategia in (descuentos or DESCUENTOS).items():
        calculadora.set_estrategia(estrategia)
        filas.append(calculadora.calcular(datos))
    return filas

def panel_pedido_html(p, ancho=None, color=None):
    color = color or COLORES['cafe']
    tipos = {'base': 'Base', 'extra': 'Extra', 'tamano': 'Tamaño'}
    filas = [[tipos[c['tipo']], f"{ICONOS_EXTRA.get(c['clave'], '📏' if c['tipo'] == 'tamano' else '☕')} {esc(c['etiqueta'])}", cop(c['precio'])] for c in p['bebida'].capas()]
    piezas = ', '.join((x['nombre'].lower() for x in p['envase']['piezas']))
    filas.append(['Envase', f"""{esc(p['envase']['modo'])} <span class="muted">({esc(piezas)})</span>""", cop(p['envase']['precio'])])
    if p['acompanamiento']:
        a = p['acompanamiento']
        filas.append(['Acompañamiento', f"{ICONOS_ACOMP.get(a['nombre'], '')} {esc(a['nombre'])}", cop(a['precio'])])
    clases = {}
    filas.append(['', '<b>Subtotal</b>', f"<b>{cop(p['subtotal'])}</b>"])
    d = p['descuento']
    if d['monto'] > 0:
        filas.append(['Descuento', esc(d['descuento']), f"<b>{cop(-d['monto'])}</b>"])
        clases[len(filas) - 1] = 'cambio'
    elif d['descuento'] != 'Sin descuento':
        filas.append(['Descuento', f"""{esc(d['descuento'])} <span class="muted">(no aplica)</span>""", cop(0)])
    filas.append(['', '<b>Total</b>', f"<b>{cop(p['total'])}</b>"])
    clases[len(filas) - 1] = 'total'
    tabla = tabla_html(['Concepto', 'Detalle', 'Precio'], filas, color, clases)
    aviso_desc = aviso(esc(d['mensaje']), 'info') if not d['aplica'] else ''
    modo = p['envase']['modo']
    return f"""<div class="cf-panel"><div class="cf-taza">{taza_html(p['bebida'].capas(), ancho, modo)}</div><div class="cf-capas">{tabla}</div></div>{aviso_desc}"""

def ui_pedido_resumen(p, detalle=False, titulo='Tu pedido'):
    col = COLORES['Strategy'] if detalle else COLORES['cafe']
    salida = tarjeta(esc(titulo), f"""<p class="muted">{esc(p['bebida'].descripcion())}</p>""" + panel_pedido_html(p, color=col), col)
    if detalle:
        d = p['descuento']
        salida += bloque_detalle('Qué pasó en el patrón', f"<p>La calculadora recibió la estrategia <code>{esc(d['clase'])}</code> con <code>set_estrategia()</code> y <code>calcular(pedido)</code> llamó a <code>{esc(d['clase'])}.aplicar(pedido)</code>: {esc(d['mensaje'])} Subtotal <b>{cop(d['subtotal'])}</b> → total <b>{cop(d['total'])}</b>. La calculadora no comprobó de qué descuento se trataba.</p>", col)
    return envolver(salida)

def ui_descuentos(filas, detalle=False):
    col = COLORES['Strategy']
    cuerpo, resaltar = ([], [])
    for i, f in enumerate(filas):
        estado = 'Sí' if f['aplica'] else f"No: {esc(f['mensaje'])}"
        cuerpo.append([f"<b>{esc(f['descuento'])}</b>", estado, cop(-f['monto']) if f['monto'] else cop(0), f"<b>{cop(f['total'])}</b>"])
        if f['total'] == min((x['total'] for x in filas)):
            resaltar.append(i)
    clases = {i: 'cambio' for i in resaltar}
    salida = tarjeta(f"Mismo pedido ({cop(filas[0]['subtotal'])}) con cada descuento", tabla_html(['Descuento', '¿Aplica?', 'Descuento', 'Total'], cuerpo, col, clases), col)
    if detalle:
        usadas = ', '.join((esc(f['clase']) for f in filas))
        salida += bloque_detalle('Qué pasó en el patrón', f'<p>Se usó <b>una sola</b> <code>CalculadoraTotal</code> y se le cambió la estrategia con <code>set_estrategia()</code> para cada descuento ({usadas}). El código de la calculadora es el mismo en todos los casos.</p>', col)
    return envolver(salida)
p_prueba = armar_pedido('Latte', ['Jarabe', 'Crema'], 'Mediano', 'Para llevar', 'Pan', 'Estudiante')
filas_desc = comparar_descuentos(p_prueba['datos'])
p_aqui = armar_pedido('Latte', ['Jarabe', 'Crema'], 'Mediano', 'Para tomar aquí', 'Pan', 'Vaso propio')


# ===== Código original: celda 27 =====

class DescuentoCupon(EstrategiaDescuento):
    nombre, descripcion = ('Cupón de $1.000', '$1.000 menos sobre el total.')

    def aplicar(self, pedido):
        return self._si(1000, '$1.000 de descuento por el cupón.')
descuentos_ampliados = dict(DESCUENTOS)
descuentos_ampliados['Cupón de $1.000'] = DescuentoCupon()
p_cupon = armar_pedido('Latte', ['Jarabe', 'Crema'], 'Mediano', 'Para llevar', 'Pan', 'Cupón de $1.000', descuentos_ampliados)


# ===== Código original: celda 29 =====

ESTADOS_ORDEN = ['Recibido', 'En preparación', 'Listo', 'Entregado']

class EstadoPedido(ABC):
    nombre = ''

    @abstractmethod
    def iniciar_preparacion(self, pedido):
        ...

    @abstractmethod
    def marcar_listo(self, pedido):
        ...

    @abstractmethod
    def entregar(self, pedido):
        ...

    @abstractmethod
    def cancelar(self, pedido):
        ...

    def _pasa_a(self, pedido, estado, mensaje):
        pedido.cambiar_estado(estado)
        return {'ok': True, 'mensaje': mensaje, 'estado': pedido.estado_nombre()}

    def _no(self, pedido, mensaje):
        return {'ok': False, 'mensaje': mensaje, 'estado': pedido.estado_nombre()}

class Recibido(EstadoPedido):
    nombre = 'Recibido'

    def iniciar_preparacion(self, pedido):
        return self._pasa_a(pedido, EnPreparacion(), 'El pedido pasó a En preparación.')

    def marcar_listo(self, pedido):
        return self._no(pedido, 'El pedido todavía no se ha empezado a preparar.')

    def entregar(self, pedido):
        return self._no(pedido, 'El pedido todavía no está listo para entregar.')

    def cancelar(self, pedido):
        return self._pasa_a(pedido, Cancelado(), 'El pedido fue cancelado.')

class EnPreparacion(EstadoPedido):
    nombre = 'En preparación'

    def iniciar_preparacion(self, pedido):
        return self._no(pedido, 'El pedido ya está en preparación.')

    def marcar_listo(self, pedido):
        return self._pasa_a(pedido, Listo(), 'El pedido está listo.')

    def entregar(self, pedido):
        return self._no(pedido, 'El pedido todavía no está listo para entregar.')

    def cancelar(self, pedido):
        return self._no(pedido, 'El pedido ya está en preparación y no se puede cancelar.')

class Listo(EstadoPedido):
    nombre = 'Listo'

    def iniciar_preparacion(self, pedido):
        return self._no(pedido, 'El pedido ya fue preparado.')

    def marcar_listo(self, pedido):
        return self._no(pedido, 'El pedido ya está listo.')

    def entregar(self, pedido):
        return self._pasa_a(pedido, Entregado(), 'El pedido fue entregado.')

    def cancelar(self, pedido):
        return self._no(pedido, 'El pedido ya está listo y no se puede cancelar.')

class Entregado(EstadoPedido):
    nombre = 'Entregado'

    def iniciar_preparacion(self, pedido):
        return self._no(pedido, 'El pedido ya fue entregado.')

    def marcar_listo(self, pedido):
        return self._no(pedido, 'El pedido ya fue entregado.')

    def entregar(self, pedido):
        return self._no(pedido, 'El pedido ya fue entregado.')

    def cancelar(self, pedido):
        return self._no(pedido, 'El pedido ya fue entregado y no se puede cancelar.')

class Cancelado(EstadoPedido):
    nombre = 'Cancelado'

    def iniciar_preparacion(self, pedido):
        return self._no(pedido, 'El pedido está cancelado.')

    def marcar_listo(self, pedido):
        return self._no(pedido, 'El pedido está cancelado.')

    def entregar(self, pedido):
        return self._no(pedido, 'El pedido está cancelado.')

    def cancelar(self, pedido):
        return self._no(pedido, 'El pedido ya está cancelado.')

class Pedido:

    def __init__(self, numero, datos):
        self.numero = numero
        self.datos = datos
        self.historial = []
        self._estado = None
        self.cambiar_estado(Recibido())

    def cambiar_estado(self, estado):
        self._estado = estado
        self.historial.append({'estado': estado.nombre, 'hora': datetime.now().strftime('%H:%M:%S')})

    def estado_nombre(self):
        return self._estado.nombre

    def iniciar_preparacion(self):
        return self._estado.iniciar_preparacion(self)

    def marcar_listo(self):
        return self._estado.marcar_listo(self)

    def entregar(self):
        return self._estado.entregar(self)

    def cancelar(self):
        return self._estado.cancelar(self)


# ===== Código original: celda 31 =====

def pasos_estado(pedido):
    actual = pedido.estado_nombre()
    horas = {h['estado']: h['hora'] for h in pedido.historial}
    etapas = ['Recibido', 'Cancelado'] if actual == 'Cancelado' else ESTADOS_ORDEN
    pasos = []
    for i, nombre in enumerate(etapas):
        if nombre == actual:
            css = 'actual'
        elif nombre in horas:
            css = ''
        else:
            css = 'pendiente'
        pasos.append({'patron': 'State', 'clase': nombre, 'titulo': nombre, 'css': css, 'detalle': f'A las {horas[nombre]}' if nombre in horas else 'Pendiente', 'color': COLORES_ESTADO[nombre]})
    return pasos

def ui_estado_pedido(pedido, detalle=False):
    actual = pedido.estado_nombre()
    col = COLORES_ESTADO[actual]
    cuerpo = f'<p>{insignia(actual, col)}</p>' + linea_tiempo(pasos_estado(pedido), detalle=False)
    salida = tarjeta(f'Pedido N° {esc(pedido.numero)}', cuerpo, col)
    if detalle:
        salida += bloque_detalle('Qué pasó en el patrón', f'<p>El estado actual es un objeto de la clase <code>{type(pedido._estado).__name__}</code>. <code>Pedido</code> no revisa el estado: le delega cada acción.</p>', COLORES['State'])
    return envolver(salida)

def probar_estados(acciones, datos=None):
    pedido = Pedido('001', datos or {'descripcion': 'Latte + Jarabe + Crema', 'total': 14400})
    filas = []
    for accion in acciones:
        antes = pedido.estado_nombre()
        r = getattr(pedido, accion)()
        filas.append({'accion': accion, 'antes': antes, 'ok': r['ok'], 'mensaje': r['mensaje'], 'despues': r['estado'], 'clase': type(pedido._estado).__name__})
    return (pedido, filas)
NOMBRES_ACCION = {'iniciar_preparacion': 'Empezar a preparar', 'marcar_listo': 'Marcar como listo', 'entregar': 'Entregar', 'cancelar': 'Cancelar'}

def ui_acciones(filas, detalle=False):
    col = COLORES['State']
    cuerpo = []
    for f in filas:
        res = '✅ ' if f['ok'] else '⛔ '
        fila = [f"<b>{esc(NOMBRES_ACCION[f['accion']])}</b>", esc(f['antes']), esc(res + f['mensaje']), insignia(f['despues'], COLORES_ESTADO[f['despues']])]
        if detalle:
            fila.append(f"""<span class="cf-mono">{esc(f['clase'])}</span>""")
        cuerpo.append(fila)
    cab = ['Acción', 'Estado antes', 'Resultado', 'Estado después'] + (['Clase del estado'] if detalle else [])
    return envolver(tarjeta('Acciones sobre el pedido', tabla_html(cab, cuerpo, col), col))
pedido, filas = probar_estados(['iniciar_preparacion', 'marcar_listo', 'entregar'])
pedido2, filas2 = probar_estados(['entregar', 'iniciar_preparacion', 'cancelar', 'marcar_listo', 'cancelar', 'entregar'])
pedido3, filas3 = probar_estados(['cancelar', 'iniciar_preparacion'])


# ===== Código original: celda 33 =====

class Caja:

    def __init__(self):
        self.ventas = []

    def cobrar(self, monto):
        self.ventas.append(monto)
        return {'monto': monto, 'total_del_dia': sum(self.ventas)}

class GeneradorTicket:

    def __init__(self):
        self.ultimo = 0

    def generar(self, bebida, envase=None, acompanamiento=None, descuento=None):
        self.ultimo += 1
        lineas = list(bebida.capas())
        subtotal = bebida.costo()
        if envase:
            lineas.append({'tipo': 'envase', 'clave': envase['modo'], 'etiqueta': f"Envase: {envase['modo'].lower()}", 'precio': envase['precio']})
            subtotal += envase['precio']
        if acompanamiento:
            lineas.append({'tipo': 'acompanamiento', 'clave': acompanamiento, 'etiqueta': acompanamiento, 'precio': ACOMPANAMIENTOS[acompanamiento]})
            subtotal += ACOMPANAMIENTOS[acompanamiento]
        monto = descuento['monto'] if descuento else 0
        if monto:
            lineas.append({'tipo': 'descuento', 'clave': descuento['descuento'], 'etiqueta': f"Descuento: {descuento['descuento']}", 'precio': -monto})
        return {'numero': f'{self.ultimo:03d}', 'fecha': datetime.now().strftime('%d/%m/%Y %H:%M'), 'descripcion': bebida.descripcion(), 'lineas': lineas, 'subtotal': subtotal, 'descuento': monto, 'total': subtotal - monto}

class CafeteriaFachada:

    def __init__(self, caja=None, generador=None):
        self.caja = caja or Caja()
        self.generador = generador or GeneradorTicket()
        self.pedidos = {}

    def confirmar_pedido(self, bebida, envase=None, acompanamiento=None, descuento='Sin descuento'):
        subtotal = bebida.costo() + (envase['precio'] if envase else 0) + (ACOMPANAMIENTOS[acompanamiento] if acompanamiento else 0)
        datos = {'base': bebida.capas()[0]['clave'], 'modo': envase['modo'] if envase else 'Para tomar aquí', 'precio_envase': envase['precio'] if envase else 0, 'acompanamiento': acompanamiento, 'subtotal': subtotal}
        cuenta = CalculadoraTotal(DESCUENTOS[descuento]).calcular(datos)
        titulo_desc = f"Descuento aplicado: {cop(cuenta['monto'])}" if cuenta['monto'] else 'Sin descuento'
        pasos = [{'patron': 'Strategy', 'clase': 'CalculadoraTotal.calcular()', 'titulo': titulo_desc, 'detalle': cuenta['mensaje'], 'color': COLORES['Strategy']}]
        pago = self.caja.cobrar(cuenta['total'])
        pasos.append({'patron': 'Facade', 'clase': 'Caja.cobrar()', 'titulo': f"Pago registrado: {cop(pago['monto'])}", 'detalle': 'El cobro quedó anotado en la caja.', 'color': COLORES['Facade']})
        ticket = self.generador.generar(bebida, envase, acompanamiento, cuenta)
        pasos.append({'patron': 'Facade', 'clase': 'GeneradorTicket.generar()', 'titulo': f"Ticket N° {ticket['numero']} generado", 'detalle': 'Tu ticket está listo.', 'color': COLORES['Facade']})
        pedido = Pedido(ticket['numero'], {'descripcion': bebida.descripcion(), 'base': datos['base'], 'modo': datos['modo'], 'acompanamiento': acompanamiento, 'descuento': cuenta['descuento'], 'total': cuenta['total'], 'ticket': ticket})
        self.pedidos[ticket['numero']] = pedido
        pasos.append({'patron': 'State', 'clase': 'Pedido', 'titulo': 'Pedido en estado Recibido', 'detalle': 'El personal lo verá en la lista y lo irá avanzando.', 'color': COLORES['State']})
        return {'ok': True, 'ticket': ticket, 'pasos': pasos, 'error': None, 'pedido': pedido}

    def cancelar_pedido(self, numero):
        pedido = self.pedidos.get(numero)
        if pedido is None:
            return {'ok': False, 'mensaje': f'No existe el pedido N° {numero}.', 'estado': None}
        return pedido.cancelar()


# ===== Código original: celda 35 =====

def ticket_html(t, nombre_cafeteria='Cafetería Aroma de la mañana'):
    filas = ''.join((f"""<div class="fila"><span>{esc(c['etiqueta'])}</span><span>{cop(c['precio'])}</span></div>""" for c in t['lineas']))
    return f"""<div class="cf-ticket cf-fade"><h4>{esc(nombre_cafeteria)}</h4><div class="centro">Ticket N° {esc(t['numero'])} · {esc(t['fecha'])}</div><hr>{filas}<hr><div class="fila total"><span>TOTAL</span><span>{cop(t['total'])}</span></div><div class="centro" style="margin-top:8px">¡Gracias por tu visita!</div></div>"""

def ui_confirmacion(r, detalle=False):
    col = COLORES['Facade'] if detalle else COLORES_PESTANAS[2]
    salida = tarjeta('Pedido confirmado', linea_tiempo(r['pasos'], detalle), col) + ticket_html(r['ticket'])
    if detalle:
        texto = '<p><code>confirmar_pedido()</code> calculó el descuento, cobró, generó el ticket y creó el pedido. La interfaz no llamó a <code>Caja</code> ni <code>GeneradorTicket</code>.</p>'
        salida += bloque_detalle('Qué pasó en el patrón', texto, col)
    return envolver(salida)
bebida = armar_bebida('Latte', ['Jarabe', 'Crema'], tamano='Mediano')['bebida']
envase = armar_envase(FABRICAS['Para llevar'])
fachada = CafeteriaFachada()
r1 = fachada.confirmar_pedido(bebida, envase, 'Pan', 'Estudiante')
b2 = armar_bebida('Latte', ['Jarabe', 'Crema'])['bebida']
r_2 = CafeteriaFachada().confirmar_pedido(b2, envase)
c1 = fachada.cancelar_pedido('001')
r3 = fachada.confirmar_pedido(bebida, envase, 'Pan', 'Estudiante')
c2 = fachada.cancelar_pedido('002')


# ===== Código original: celda 37 =====

def procesar_pedido(base, extras=(), tamano='Pequeño', modo='Para llevar', acompanamiento=None, descuento='Sin descuento', fachada=None):
    fachada = fachada or CafeteriaFachada()
    pasos = []
    p = armar_pedido(base, extras, tamano, modo, acompanamiento, descuento)
    bebida, envase = (p['bebida'], p['envase'])
    creador = CREADORES[base]
    pasos.append({'patron': 'Factory Method', 'clase': f'{type(creador).__name__}.crear_bebida()', 'color': COLORES['Factory Method'], 'titulo': f'Base preparada: {esc(base)}', 'detalle': f'Precio de la base: {cop(BASES[base])}.'})
    pasos.append({'patron': 'Decorator', 'clase': estructura(bebida), 'color': COLORES['Decorator'], 'titulo': f"Extras: {esc(', '.join(extras) or 'ninguno')} · Tamaño: {esc(tamano.lower())}", 'detalle': f'{len(bebida.capas())} capas · {cop(bebida.costo())}.'})
    fabrica = FABRICAS[modo]
    pasos.append({'patron': 'Abstract Factory', 'clase': f'{type(fabrica).__name__}', 'color': COLORES['Abstract Factory'], 'titulo': f'Envase: {esc(modo.lower())}', 'detalle': f"{esc(', '.join((x['nombre'].lower() for x in envase['piezas'])))} · +{cop(envase['precio'])}. Subtotal con acompañamiento: {cop(p['subtotal'])}."})
    d = p['descuento']
    pasos.append({'patron': 'Strategy', 'clase': f"CalculadoraTotal + {d['clase']}", 'color': COLORES['Strategy'], 'titulo': f"Descuento: {esc(d['descuento'])} ({cop(-d['monto'])})", 'detalle': f"{esc(d['mensaje'])} Total: {cop(d['total'])}."})
    resultado = fachada.confirmar_pedido(bebida, envase, acompanamiento, descuento)
    pasos.append({'patron': 'Facade', 'clase': 'CafeteriaFachada.confirmar_pedido()', 'color': COLORES['Facade'], 'titulo': 'Pedido confirmado' if resultado['ok'] else 'Pedido no confirmado', 'detalle': 'Pago y ticket registrados.' if resultado['ok'] else esc(resultado['error'])})
    if resultado['ok']:
        pasos.append({'patron': 'State', 'clase': type(resultado['pedido']._estado).__name__, 'color': COLORES['State'], 'titulo': f"Pedido N° {resultado['ticket']['numero']}: {esc(resultado['pedido'].estado_nombre())}", 'detalle': 'Desde aquí el personal lo avanza: En preparación → Listo → Entregado.'})
    return {'ok': resultado['ok'], 'pasos': pasos, 'pedido': p, 'resultado': resultado, 'precio_final': p['total'], 'datos_pedido': {'base': base, 'extras': list(extras), 'tamano': tamano, 'envase': modo, 'acompanamiento': acompanamiento, 'descuento': descuento, 'capas': bebida.capas(), 'ticket': resultado['ticket']}}

def ui_pedido_completo(d, detalle=False):
    col = COLORES['cafe']
    cuerpo = kpis([(cop(d['pedido']['subtotal']), 'Subtotal'), (cop(d['precio_final']), 'Total'), ('Recibido' if d['ok'] else 'No confirmado', 'Pedido')], col)
    salida = tarjeta('Pedido completo', cuerpo + linea_tiempo(d['pasos'], detalle), col)
    salida += ui_pedido_resumen(d['pedido'], detalle=False, titulo='Tu pedido')
    if d['resultado']['ok']:
        salida += ticket_html(d['resultado']['ticket'])
    else:
        salida += aviso(esc(d['resultado']['error']), 'error')
    return envolver(salida)
fachada_pedido = CafeteriaFachada()
pedido = procesar_pedido('Latte', ['Jarabe', 'Crema'], 'Mediano', 'Para llevar', 'Pan', 'Estudiante', fachada_pedido)


# ===== Código original: celda 39 =====

GRADIO_6 = int(gr.__version__.split('.')[0]) >= 6
CAFETERIA = CafeteriaFachada()
BASE_INICIAL, MODO_INICIAL, TAMANO_INICIAL, DESC_INICIAL = ('Latte', 'Para tomar aquí', 'Pequeño', 'Sin descuento')
SIN_ACOMP = 'Ninguno'
ESTADO_INICIAL = {'base': BASE_INICIAL, 'extras': [], 'tamano': TAMANO_INICIAL, 'modo': MODO_INICIAL, 'acomp': SIN_ACOMP, 'descuento': DESC_INICIAL}

def ayuda(texto):
    return envolver(f'<p class="cf-ayuda">{esc(texto)}</p>')

def lista_extras(extras):
    return [e for e in EXTRAS_ORDEN if e in (extras or [])]

def ui_inicio(detalle=False):
    col = COLORES_PESTANAS[0]
    menu = tarjeta('Nuestro menú', '<div class="cf-grid2">' + tabla_html(['Base', 'Precio'], [[f'<b>{esc(b)}</b>', cop(p)] for b, p in BASES.items()], col) + tabla_html(['Extra', 'Precio'], [[f'{ICONOS_EXTRA[e]} {esc(e)}', '+' + cop(p)] for e, p in EXTRAS.items()], col) + tabla_html(['Tamaño', 'Precio'], [[f'<b>{esc(t)}</b>', 'Sin costo' if p == 0 else '+' + cop(p)] for t, p in TAMANOS.items()], col) + tabla_html(['Acompañamiento', 'Precio'], [[f'{ICONOS_ACOMP[a]} {esc(a)}', cop(p)] for a, p in ACOMPANAMIENTOS.items()], col) + '</div>', col)
    envases = tarjeta('Cómo lo quieres', tabla_html(['Opción', 'Incluye', 'Costo'], [[f'<b>{esc(m)}</b>', esc(', '.join((x[1].lower() for x in ps))), cop(sum((x[2] for x in ps)))] for m, ps in ENVASES.items()], col, fija=True), col)
    descuentos = tarjeta('Descuentos', tabla_html(['Descuento', 'Cómo funciona'], [[f'<b>{esc(n)}</b>', esc(e.descripcion)] for n, e in DESCUENTOS.items() if n != 'Sin descuento'], col, fija=True), col)
    guia = tarjeta('Qué se hace en cada pestaña', tabla_html(['Pestaña', 'Qué se hace'], [['<b>Armar mi café</b>', 'Elige base, tamaño, extras, acompañamiento, envase y descuento; mira tu taza y el precio.'], ['<b>Mi pedido</b>', 'Confirma tu pedido y recibe tu ticket con su número.'], ['<b>Pedidos</b>', 'Elige tu número de ticket para ver cómo va tu pedido.'], ['<b>Personal</b>', 'El personal de la tienda prepara, entrega o cancela los pedidos.']], col, fija=True), col)
    return envolver(menu + envases + descuentos + guia)

def datos_del_pedido(estado):
    acomp = None if estado['acomp'] == SIN_ACOMP else estado['acomp']
    return (armar_pedido(estado['base'], estado['extras'], estado['tamano'], estado['modo'], acomp, estado['descuento']), acomp)

def accion_armar(base, extras, tamano, acomp, modo, descuento):
    estado = {'base': base, 'extras': lista_extras(extras), 'tamano': tamano, 'modo': modo, 'acomp': acomp, 'descuento': descuento}
    p, _ = datos_del_pedido(estado)
    return (ui_pedido_resumen(p, titulo='Tu café'), estado)

def accion_resumen(estado):
    p, _ = datos_del_pedido(estado)
    return ui_pedido_resumen(p, titulo='Vas a pedir')

def accion_confirmar(estado):
    p, acomp = datos_del_pedido(estado)
    r = CAFETERIA.confirmar_pedido(p['bebida'], p['envase'], acomp, estado['descuento'])
    return ui_confirmacion(r)

def descripcion_corta(pedido):
    d = pedido.datos
    return d['descripcion'] + (f" + {d['acompanamiento']}" if d['acompanamiento'] else '')

def lista_pedidos_html(solo_activos=False, color=None):
    color = color or COLORES_PESTANAS[3]
    pedidos = [p for p in CAFETERIA.pedidos.values() if not solo_activos or p.estado_nombre() in ('Recibido', 'En preparación', 'Listo')]
    if not pedidos:
        return envolver(aviso('Todavía no hay pedidos.' if not solo_activos else 'No hay pedidos por atender.', 'info'))
    filas = [[f'<b>N° {esc(p.numero)}</b>', esc(descripcion_corta(p)), cop(p.datos['total']), insignia(p.estado_nombre(), COLORES_ESTADO[p.estado_nombre()])] for p in reversed(list(pedidos))]
    titulo = 'Pedidos por atender' if solo_activos else 'Todos los pedidos'
    return envolver(tarjeta(titulo, tabla_html(['Ticket', 'Pedido', 'Total', 'Cómo va'], filas, color), color))

def opciones_tickets(solo_activos=False):
    return [(f'N° {p.numero} · {descripcion_corta(p)} · {p.estado_nombre()}', p.numero) for p in reversed(list(CAFETERIA.pedidos.values())) if not solo_activos or p.estado_nombre() in ('Recibido', 'En preparación', 'Listo')]

def detalle_pedido(numero):
    pedido = CAFETERIA.pedidos.get(numero)
    if pedido is None:
        return envolver(aviso('Elige tu número de ticket para ver cómo va tu pedido.', 'info'))
    return envolver(tarjeta(f'Tu pedido N° {esc(pedido.numero)}', f"""<p class="muted">{esc(descripcion_corta(pedido))} · {cop(pedido.datos['total'])}</p>""" + insignia(pedido.estado_nombre(), COLORES_ESTADO[pedido.estado_nombre()]) + linea_tiempo(pasos_estado(pedido), detalle=False), COLORES_ESTADO[pedido.estado_nombre()]))

def actualizar_pedidos(seleccion):
    opciones = opciones_tickets()
    valores_validos = {v for _, v in opciones}
    valida = seleccion if seleccion in valores_validos else None
    return (lista_pedidos_html(), gr.update(choices=opciones, value=valida), detalle_pedido(valida))

def accion_personal(seleccion, accion):
    if seleccion not in CAFETERIA.pedidos:
        aviso_html = aviso('Elige primero un pedido de la lista.', 'info')
    else:
        if accion == 'cancelar':
            r = CAFETERIA.cancelar_pedido(seleccion)
        else:
            r = getattr(CAFETERIA.pedidos[seleccion], accion)()
        aviso_html = aviso(f"<b>Pedido N° {esc(seleccion)}.</b> {esc(r['mensaje'])}", 'ok' if r['ok'] else 'error')
    activos = opciones_tickets(solo_activos=True)
    valores_validos = {v for _, v in activos}
    valida = seleccion if seleccion in valores_validos else None
    return (envolver(aviso_html), gr.update(choices=activos, value=valida), lista_pedidos_html(solo_activos=True, color=COLORES_PESTANAS[4]))

def actualizar_personal(seleccion):
    activos = opciones_tickets(solo_activos=True)
    valores_validos = {v for _, v in activos}
    valida = seleccion if seleccion in valores_validos else None
    return (gr.update(choices=activos, value=valida), lista_pedidos_html(solo_activos=True, color=COLORES_PESTANAS[4]))

def construir_interfaz():
    opciones = {} if GRADIO_6 else {'css': CSS}
    bases = [(f'{b} · {cop(p)}', b) for b, p in BASES.items()]
    tamanos = [(f'{t} · ' + ('sin costo' if p == 0 else '+' + cop(p)), t) for t, p in TAMANOS.items()]
    extras = [(f'{ICONOS_EXTRA[e]} {e} · +{cop(p)}', e) for e, p in EXTRAS.items()]
    acomps = [('Ninguno', SIN_ACOMP)] + [(f'{ICONOS_ACOMP[a]} {a} · {cop(p)}', a) for a, p in ACOMPANAMIENTOS.items()]
    modos = [(f'{m} · ' + ('sin costo' if sum((x[2] for x in ENVASES[m])) == 0 else '+' + cop(sum((x[2] for x in ENVASES[m])))), m) for m in MODOS]
    descuentos = [(n, n) for n in DESCUENTOS]
    with gr.Blocks(title='Cafetería Aroma de la mañana', **opciones) as demo:
        estado_cafe = gr.State(dict(ESTADO_INICIAL))
        gr.HTML(f'<style>{CSS}</style>' + envolver(encabezado('Cafetería Aroma de la mañana', 'Arma tu café a tu gusto, pídelo aquí y mira cómo va tu pedido.')))
        with gr.Tabs(elem_id='tabs-cf'):
            with gr.Tab('Inicio'):
                out_inicio = gr.HTML()
            with gr.Tab('Armar mi café'):
                gr.HTML(ayuda('Elige tu café, el tamaño, un acompañamiento y un descuento; tu taza y el precio cambian al instante.'))
                with gr.Row():
                    rd_base = gr.Radio(bases, value=BASE_INICIAL, label='Base', scale=3)
                    rd_tamano = gr.Radio(tamanos, value=TAMANO_INICIAL, label='Tamaño', scale=2)
                cg_extras = gr.CheckboxGroup(extras, value=[], label='Extras')
                with gr.Row():
                    rd_modo = gr.Radio(modos, value=MODO_INICIAL, label='¿Cómo lo quieres?', scale=2)
                    rd_acomp = gr.Dropdown(acomps, value=SIN_ACOMP, label='Acompañamiento (opcional)', scale=1)
                    rd_desc = gr.Dropdown(descuentos, value=DESC_INICIAL, label='Descuento', scale=2)
                out_armar = gr.HTML()
            with gr.Tab('Mi pedido') as tab_pedido:
                gr.HTML(ayuda('Revisa tu pedido y confirma: recibirás tu ticket con su número.'))
                out_resumen = gr.HTML()
                btn_confirmar = gr.Button('Confirmar pedido', elem_id='btn-confirmar')
                out_pedido = gr.HTML()
            with gr.Tab('Pedidos') as tab_pedidos:
                gr.HTML(ayuda('Mira todos los pedidos y elige tu número de ticket para ver cómo va el tuyo.'))
                with gr.Row():
                    dd_ticket = gr.Dropdown(choices=[], value=None, allow_custom_value=True, label='Tu número de ticket', scale=4)
                    btn_refrescar_pedidos = gr.Button('🔄 Actualizar lista', scale=1)
                out_detalle = gr.HTML()
                out_lista = gr.HTML()
            with gr.Tab('Personal') as tab_personal:
                gr.HTML(ayuda('Elige un pedido y avánzalo: empezar a preparar, marcar como listo, entregar o cancelar.'))
                dd_personal = gr.Dropdown(choices=[], value=None, allow_custom_value=True, label='Pedido')
                with gr.Row():
                    b_preparar = gr.Button('Empezar a preparar')
                    b_listo = gr.Button('Marcar como listo')
                    b_entregar = gr.Button('Entregar')
                    b_cancelar = gr.Button('Cancelar')
                out_aviso = gr.HTML()
                out_activos = gr.HTML()
        controles = [rd_base, cg_extras, rd_tamano, rd_acomp, rd_modo, rd_desc]
        for control in controles:
            control.change(lambda b, e, t, a, m, d: accion_armar(b, e, t, a, m, d), [rd_base, cg_extras, rd_tamano, rd_acomp, rd_modo, rd_desc], [out_armar, estado_cafe], api_name=False)
        tab_pedido.select(accion_resumen, [estado_cafe], [out_resumen], api_name=False)
        btn_confirmar.click(accion_confirmar, [estado_cafe], [out_pedido], api_name='confirmar_pedido')
        salidas_pedidos = [out_lista, dd_ticket, out_detalle]
        tab_pedidos.select(actualizar_pedidos, [dd_ticket], salidas_pedidos, api_name=False)
        btn_refrescar_pedidos.click(actualizar_pedidos, [dd_ticket], salidas_pedidos, api_name=False)
        dd_ticket.change(lambda n: detalle_pedido(n), [dd_ticket], [out_detalle], api_name=False)
        tab_personal.select(actualizar_personal, [dd_personal], [dd_personal, out_activos], api_name=False)
        for boton, accion in ((b_preparar, 'iniciar_preparacion'), (b_listo, 'marcar_listo'), (b_entregar, 'entregar'), (b_cancelar, 'cancelar')):
            boton.click(lambda sel, a=accion: accion_personal(sel, a), [dd_personal], [out_aviso, dd_personal, out_activos], api_name=False)

        def al_cargar():
            armar, estado = accion_armar(BASE_INICIAL, [], TAMANO_INICIAL, SIN_ACOMP, MODO_INICIAL, DESC_INICIAL)
            return (ui_inicio(), armar, estado, accion_resumen(estado), lista_pedidos_html(), detalle_pedido(None), lista_pedidos_html(solo_activos=True, color=COLORES_PESTANAS[4]))
        demo.load(al_cargar, None, [out_inicio, out_armar, estado_cafe, out_resumen, out_lista, out_detalle, out_activos])
    return demo

if __name__ == "__main__":
    demo = construir_interfaz()
    opciones = {"css": CSS} if GRADIO_6 else {}
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 10000)),
        **opciones
    )
