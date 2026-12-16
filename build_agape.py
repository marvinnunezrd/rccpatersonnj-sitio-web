# -*- coding: utf-8 -*-
"""
ÁGAPE NAVIDEÑO 2026 — recuento público (sábado 5 de diciembre de 2026).

Uso:  python build_agape.py
Resultado: eventos/agape-navideno-2026.html (+ fotos en assets/img/eventos/agape-2026-galeria/ y sitemap.xml)

FOTOS: la selección aprobada por Marvin (56 fotos, en orden de historia) se coloca en
  ../Equipo Comunicaciones/4 - Webmaster/entregas/Agape Navideno 2026/fotos-galeria/
  00-portada.jpg            -> foto principal (asamblea de pie en oración, salón lleno)
  01-<texto>.jpg ... 56-<texto>.jpg  -> galería en ese orden (el texto después del número se usa como descripción)
Al correr este script se generan las versiones web (WebP 1600 px + miniatura 480 px). Los originales no se suben.

Lugar confirmado por Marvin (15 dic 2026): salón de la Parroquia St. Mary Help of Christians, Paterson.
Texto: versión en español de la nota a The Beacon aprobada por Marvin (Notas de Prensa/Enviadas/2026-12-07_Agape_Navideno_The_Beacon_BORRADOR.md).
No se nombran personas. Marvin confirma (15 dic): los jóvenes son mayores de edad y los menores que aparecen están con sus padres y autorizados.
POR CONFIRMAR antes del push: las 56 fotos de la galería.
"""
import sys, os, re, glob
sys.path.insert(0, ".")
from common import head, footer, TAIL, SITE_URL
from PIL import Image

R = "../"
SLUG = "agape-navideno-2026"
URL = f"{SITE_URL}/eventos/{SLUG}"
SRC = os.path.join("..", "Equipo Comunicaciones", "4 - Webmaster", "entregas", "Agape Navideno 2026", "fotos-galeria")
GAL = "assets/img/eventos/agape-2026-galeria"
TOTAL_ESPERADO = 56

LUGAR = "el salón de la Parroquia St. Mary Help of Christians, en Paterson"   # confirmado por Marvin, 15 dic 2026

def _exporta():
    """Convierte las fotos de SRC a WebP (si existen). Devuelve lista de (base, alt)."""
    os.makedirs(GAL, exist_ok=True)
    fuentes = sorted(f for f in (os.listdir(SRC) if os.path.isdir(SRC) else []) if re.match(r"\d{2}-.*\.(jpe?g|png|webp)$", f, re.I))
    for f in fuentes:
        n = f[:2]
        base = "agape-2026-portada" if n == "00" else f"agape-2026-{n}"
        dst = f"{GAL}/{base}.webp"
        if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(os.path.join(SRC, f)):
            continue
        im = Image.open(os.path.join(SRC, f)).convert("RGB")
        try:
            from PIL import ImageOps; im = ImageOps.exif_transpose(im)
        except Exception: pass
        big = im.copy(); big.thumbnail((1600, 1600), Image.LANCZOS); big.save(dst, "WEBP", quality=80)
        th = im.copy(); th.thumbnail((480, 480), Image.LANCZOS); th.save(f"{GAL}/{base}-thumb.webp", "WEBP", quality=72)
    alts = {}
    for f in fuentes:
        txt = re.sub(r"\.(jpe?g|png|webp)$", "", f[3:], flags=re.I).replace("-", " ").replace("_", " ").strip()
        alts[f[:2]] = txt[:1].upper() + txt[1:] if txt else ""
    return alts

ALTS = _exporta()

def _galeria():
    items = []
    for th in sorted(glob.glob(f"{GAL}/agape-2026-[0-9][0-9]-thumb.webp")):
        n = os.path.basename(th).split("agape-2026-")[1][:2]
        w, h = Image.open(th).size
        alt = f"Ágape Navideño 2026, foto {int(n)}" + (f": {ALTS[n]}" if ALTS.get(n) else "")
        items.append(f'      <a class="gallery-item" href="{R}{GAL}/agape-2026-{n}.webp"><img src="{R}{th}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></a>')
    return items

FOTOS = _galeria()
PORTADA = os.path.exists(f"{GAL}/agape-2026-portada.webp")

lugar_html = LUGAR or '<mark class="pendiente">[LUGAR — por confirmar]</mark>'
RESUMEN = f"""<p><strong>PATERSON</strong> — El sábado 5 de diciembre, el equipo diocesano de la Renovación Carismática Católica de la Diócesis de Paterson y sus familias se reunieron en {lugar_html} para su Ágape Navideño: un encuentro fraternal para dar gracias a Dios al cierre del año.</p>
        <p>Durante la noche, cada miembro del Comité Diocesano compartió unas palabras de agradecimiento a Dios por la fortaleza recibida para seguir sirviendo, durante todo un año, en sus funciones y en la misión de evangelización de la Renovación. Los ministerios de música de la Diócesis ofrecieron un aguinaldo navideño, seguido de una cena compartida por todo el equipo. Las dinámicas y el intercambio de regalos llenaron la noche de alegría.</p>
        <p>El encuentro también miró al futuro: fueron presentados los jóvenes que irán al retiro juvenil de febrero, con quienes se sigue forjando el camino de una Renovación Carismática juvenil a nivel diocesano. Para reunir los fondos del retiro se sorteó una televisión.</p>
        <blockquote class="resumen-testimonio">«Gracias, equipo diocesano, por todo un año de trabajo arduo y por su entrega a sus grupos de oración y ministerios».<cite>— Departamento de Comunicación de la Renovación</cite></blockquote>
        <p>La Renovación Carismática Católica de la Diócesis de Paterson reúne 16 grupos de oración en español en toda la diócesis.</p>"""

STYLE = """<style>
.resumen-wrap{max-width:900px;margin:0 auto;}
.resumen-foto{display:block;aspect-ratio:auto!important;border:none!important;margin:0 0 26px;}
.resumen-foto img{width:100%;height:auto!important;object-fit:contain!important;border-radius:14px;box-shadow:0 18px 40px rgba(8,43,76,.22);}
.resumen-texto p{margin:0 0 14px;}
.resumen-titulo{color:var(--navy);font-size:1.45rem;line-height:1.3;margin:0 0 16px;}
.resumen-testimonio{margin:22px 0;padding:18px 22px;border-left:4px solid var(--gold);background:rgba(217,161,46,.10);border-radius:0 12px 12px 0;font-style:italic;color:var(--navy);}
.resumen-testimonio cite{display:block;margin-top:10px;font-style:normal;font-weight:700;font-size:.88rem;color:var(--wine);}
.hero-sub .event-tag--done{background:var(--gold);color:var(--navy);}
mark.pendiente{background:#ffe08a;color:#7a1420;font-weight:700;padding:0 4px;border-radius:4px;}
.gal-vacia{grid-column:1/-1;text-align:center;color:var(--gold-light);font-style:italic;}
@media (max-width:600px){#galeria .gallery-grid{grid-template-columns:repeat(2,1fr);gap:8px;}}
</style>"""

desc = ("Así vivimos el Ágape Navideño 2026 del equipo diocesano de la Renovación Carismática Católica de la Diócesis de Paterson, "
        "el sábado 5 de diciembre: acción de gracias por un año de servicio, aguinaldo navideño, cena y fotos.")
portada_html = (f'<a class="gallery-item resumen-foto" href="{R}{GAL}/agape-2026-portada.webp"><img src="{R}{GAL}/agape-2026-portada.webp" '
                f'alt="Asamblea de pie en oración durante el Ágape Navideño 2026 de la RCC Paterson" loading="lazy"></a>') if PORTADA else ""
galeria_html = "\n".join(FOTOS) if FOTOS else '      <p class="gal-vacia">Galería en preparación.</p>'

html = head("Ágape Navideño 2026 | RCC Paterson NJ", desc, root=R, path=f"eventos/{SLUG}.html",
            og_image=(f"{GAL}/agape-2026-portada.webp" if PORTADA else ""),
            og_description="La Renovación Carismática da gracias por un año de servicio en su Ágape Navideño.",
            extra=STYLE) + f'''
<header class="hero-sub">
  <div class="container">
    <div class="breadcrumb"><a href="/">Inicio</a> / Ágape Navideño 2026</div>
    <span class="event-tag event-tag--done">Realizado · 5 de diciembre de 2026</span>
    <span class="hero-edition">Renovación Carismática Católica — Diócesis de Paterson</span>
    <h1>Ágape Navideño 2026</h1>
    <p class="lema">Un año de servicio, en acción de gracias</p>
    <p class="subtitle">Sábado 5 de diciembre de 2026 · St. Mary Help of Christians, Paterson</p>
  </div>
</header>

<section id="resumen">
  <div class="container">
    <div class="section-title">
      <span class="eyebrow">Así vivimos el Ágape</span>
      <h2>Gracias por un año de servicio</h2>
    </div>
    <div class="resumen-wrap">
      {portada_html}
      <div class="resumen-texto">
        <h3 class="resumen-titulo">La Renovación Carismática da gracias por un año de servicio en su Ágape Navideño</h3>
        {RESUMEN}
      </div>
    </div>
  </div>
</section>

<section class="bg-navy" id="galeria">
  <div class="container">
    <div class="section-title">
      <span class="eyebrow">Galería · {len(FOTOS) or TOTAL_ESPERADO} fotos</span>
      <h2>Así lo vivimos</h2>
      <p>Toca una foto para verla completa.</p>
    </div>
    <div class="gallery-grid">
{galeria_html}
    </div>
  </div>
</section>

<section style="text-align:center;padding-top:50px;padding-bottom:60px;">
  <a class="btn btn-outline" href="/">&larr; Volver al inicio</a>
</section>
''' + footer(root=R) + f'''
<script src="{R}assets/js/lightbox.js"></script>
''' + TAIL

# Regla de Marvin: el recuento se publica completo (con foto principal y las 56 fotos).
# Si faltan fotos, no se genera la página; así la portada tampoco muestra la tarjeta.
if len(FOTOS) != TOTAL_ESPERADO or not PORTADA:
    import os as _os
    if _os.path.exists(f"eventos/{SLUG}.html"):
        _os.remove(f"eventos/{SLUG}.html")
    print(f"NO SE GENERÓ eventos/{SLUG}.html: fotos {len(FOTOS)} de {TOTAL_ESPERADO} · portada: {bool(PORTADA)}")
    sys.exit(1)
with open(f"eventos/{SLUG}.html", "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
from build_revista import upsert_sitemap
upsert_sitemap([(URL, "2026-12-15", "yearly", "0.5")])
print(f"eventos/{SLUG}.html", len(html.encode("utf-8")), "bytes ·", len(FOTOS), "fotos en galería · portada:", PORTADA)
pend = []
if not LUGAR: pend.append("LUGAR (St. Mary o Holy Rosary)")
if len(FOTOS) != TOTAL_ESPERADO: pend.append(f"fotos: {len(FOTOS)} de {TOTAL_ESPERADO}")
if not PORTADA: pend.append("foto principal 00-portada")
if pend: print("POR CONFIRMAR antes del push:", " · ".join(pend))
