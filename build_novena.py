# -*- coding: utf-8 -*-
"""
NOVENA DE NAVIDAD 2026 — guía de los 9 días (16 al 24 de diciembre), en línea.

Uso:  python build_novena.py
Resultado: novena-navidad-2026/index.html  (+ entrada en sitemap.xml)

Fuente de temas y villancicos: encargo de Marvin (15 dic 2026).
Letras y coros: Google Doc «Letras y coros — 10 villancicos de posada»
(16q1-eDeTEHZJc0yeq3Jlur2apIX_zvbffnQaVOLlZhE), transcripción automática.
POR CONFIRMAR antes de publicar (ver PENDIENTES):
  - Día 8, «Esta Noche Dios Llega», estrofa 5: falta el 4.º verso (no captado) — NO se publica.
  - Palabras que en el documento iban entre corchetes (no se oían con claridad).
  - Plataforma y hora de la transmisión (TRANSMISION).
"""
import sys, os, json
sys.path.insert(0, ".")
from common import head, footer, TAIL, SITE_URL

R = "../"
OUT = "novena-navidad-2026"
URL = f"{SITE_URL}/{OUT}/"

# Plataforma y hora de la transmisión. None = todavía por confirmar (se muestra un aviso genérico).
TRANSMISION = None   # ej.: "Cada noche a las 7:30 p.m., en vivo por el Facebook de la RCC Paterson"

PENDIENTES = [
    "Día 8 · Esta Noche Dios Llega · estrofa 5: 4.º verso no captado (omitido)",
    "Día 6 · Una Luz en el Camino · estrofa 3: «ante el niño que ha de nacer» (ante)",
    "Día 5 · Caminamos con María · estrofa 2: «la espera se hace fe» (fe)",
    "Día 5 · Caminamos con María · estrofa 6: «a creer, amar y servir» (servir)",
    "Día 3 · Posada del Corazón · estrofa 3: «con Jesús, Dios Emmanuel» (Dios)",
    "Día 7 · Recibamos al Niño Dios · estrofa 5: «Esta noche es bendecida» (es bendecida)",
    "Plataforma y hora de la transmisión en línea",
]

DIAS = json.loads(r'''[
 {
  "n": "1",
  "fecha": "Miércoles 16 de diciembre",
  "iso": "2026-12-16",
  "tema": "Jesús, el que esperamos",
  "villancico": "Ya Viene el Emmanuel",
  "coro": [
   "Ya viene el Emmanuel,",
   "Dios con nosotros está.",
   "Trae esperanza a los pobres",
   "y consuelo al que no tiene paz.",
   "Cantemos con alegría,",
   "Jesús pronto nacerá."
  ],
  "estrofas": [
   [
    "Ya se escucha en el camino",
    "un canto lleno de fe.",
    "Es María con José",
    "que nos vienen a enseñar",
    "que Dios llegará en silencio",
    "para el mundo iluminar."
   ],
   [
    "La noche guarda el misterio",
    "del amor que va a nacer.",
    "En un pesebre sencillo",
    "Dios se deja conocer.",
    "Hoy la tierra y el cielo",
    "se abrazan en un amén."
   ],
   [
    "Que se abran hoy las puertas",
    "de la casa y del perdón.",
    "Que Jesús nazca en el mundo",
    "desde el fondo del corazón.",
    "Esta noche es bendecida",
    "por la gracia del Señor."
   ],
   [
    "En la posada cantamos",
    "como un solo corazón.",
    "Niños, jóvenes y ancianos",
    "unidos en la canción.",
    "Hoy celebramos la vida",
    "que nos trae la salvación."
   ],
   [
    "María guarda en su pecho",
    "la promesa del amor.",
    "José confía en silencio",
    "en la palabra de Dios.",
    "Hoy cantamos con alegría",
    "porque nace el Salvador."
   ],
   [
    "Que esta noche nos transforme,",
    "que renazca el corazón.",
    "Que Jesús viva en nosotros",
    "con justicia y compasión.",
    "Hoy cantamos en las posadas",
    "para gloria del Señor."
   ]
  ]
 },
 {
  "n": "2",
  "fecha": "Jueves 17 de diciembre",
  "iso": "2026-12-17",
  "tema": "Dios escribe nuestra historia",
  "villancico": "Peregrinos de Esperanza",
  "coro": [
   "Ábrenos hoy tu corazón,",
   "que el Rey del cielo quiere entrar.",
   "Trae esperanza y salvación",
   "en esta santa Navidad.",
   "Cantemos juntos con amor,",
   "Jesús muy pronto nacerá."
  ],
  "estrofas": [
   [
    "Somos peregrinos del amor,",
    "caminando en la noche oscura.",
    "José y María van buscando",
    "un refugio lleno de ternura.",
    "Nuestros pasos van cantando",
    "que Dios ya está por llegar."
   ],
   [
    "Las estrellas nos van guiando",
    "como luz en el caminar.",
    "El silencio se hace canto",
    "en la espera del gran milagro.",
    "Dios se acerca a nuestra casa",
    "para en ella habitar."
   ],
   [
    "No hay riqueza ni grandeza,",
    "solo fe y humildad.",
    "Pero en un pesebre pobre",
    "nace el Príncipe de paz.",
    "Hoy cantamos con el alma",
    "porque Dios nos viene a amar."
   ],
   [
    "Que esta casa sea su hogar,",
    "que esta noche sea especial.",
    "Jesús llega con ternura",
    "a sanar toda herida.",
    "Con María y con José",
    "nuestra fe quiere cantar."
   ],
   [
    "En la posada hay alegría,",
    "hay oración y comunión.",
    "Los corazones se preparan",
    "para recibir al Señor.",
    "Esta noche Dios se hace niño",
    "y nos llena de su amor."
   ],
   [
    "Que resuene nuestra voz",
    "como canto celestial.",
    "Que Jesús nazca en nosotros",
    "y en cada hogar de verdad.",
    "Hoy celebramos su venida",
    "con fe, gozo y paz."
   ]
  ]
 },
 {
  "n": "3",
  "fecha": "Viernes 18 de diciembre",
  "iso": "2026-12-18",
  "tema": "José, el hombre justo",
  "villancico": "Posada del Corazón",
  "coro": [
   "Haz posada el corazón,",
   "que Jesús quiere nacer.",
   "En la fe y en el perdón",
   "hoy lo puedes recibir.",
   "Esta noche es de esperanza,",
   "Dios se queda junto a ti."
  ],
  "estrofas": [
   [
    "Hoy buscamos una posada,",
    "no de piedra ni de pan.",
    "Buscamos un corazón",
    "que se deje iluminar.",
    "Dios camina entre su pueblo",
    "para en él poder morar."
   ],
   [
    "María llama en silencio,",
    "José cuida con amor.",
    "No traen oro ni riquezas,",
    "solo fe en el Señor.",
    "En la pobreza del mundo",
    "nace hoy el Salvador."
   ],
   [
    "Cada canto es una súplica,",
    "cada paso una oración.",
    "En la noche de las posadas",
    "Dios escucha el corazón.",
    "Hoy renace la alegría",
    "con Jesús, Dios Emmanuel."
   ],
   [
    "Que esta casa sea un signo",
    "de justicia y de paz.",
    "Que el amor sea el camino",
    "para nunca rechazar",
    "al Dios pobre y sencillo",
    "que hoy nos viene a salvar."
   ],
   [
    "Niño Dios de manos tiernas,",
    "ven a nuestro caminar.",
    "Que aprendamos de tu ejemplo",
    "a servir y a perdonar.",
    "Hoy cantamos con el alma",
    "porque tú nos quieres amar."
   ],
   [
    "Que esta posada nos una",
    "en familia y comunión.",
    "Que Jesús reine en el mundo",
    "desde el fondo del corazón.",
    "Hoy celebramos su vida",
    "con fe viva y con canción."
   ]
  ]
 },
 {
  "n": "4",
  "fecha": "Sábado 19 de diciembre",
  "iso": "2026-12-19",
  "tema": "Dios escucha nuestra oración",
  "villancico": "Llamando a tu Puerta",
  "coro": [
   "Ábrenos hoy la puerta,",
   "que el Señor quiere entrar.",
   "Trae consigo la esperanza",
   "y la promesa de paz.",
   "Cantemos con alegría,",
   "Jesús va a nacer ya."
  ],
  "estrofas": [
   [
    "Llamando vamos cantando",
    "con fe, esperanza y amor.",
    "Es María con José",
    "buscando al Salvador.",
    "En la noche de las posadas",
    "Dios camina con su pueblo."
   ],
   [
    "No buscamos riquezas,",
    "ni palacios, ni poder.",
    "Solo un lugar sencillo",
    "donde Dios pueda nacer.",
    "En la pobreza del mundo",
    "brilla su luz y su fe."
   ],
   [
    "Cada canto es un llamado,",
    "cada paso es oración.",
    "En la posada del alma",
    "Dios encuentra su hogar.",
    "Hoy celebramos su vida",
    "con fe viva y con canción."
   ],
   [
    "Que esta casa sea refugio",
    "para el niño celestial.",
    "Que el amor sea la ofrenda",
    "que le podamos brindar.",
    "Hoy cantamos con el alma",
    "porque Dios quiere habitar."
   ],
   [
    "María guarda el misterio,",
    "José confía en Dios.",
    "Y nosotros caminamos",
    "con fe firme y con canción.",
    "Esta noche es diferente",
    "porque nace el Redentor."
   ],
   [
    "Que esta posada nos una",
    "en familia y comunión.",
    "Que Jesús reine en el mundo",
    "desde el fondo del corazón.",
    "Hoy cantamos en las posadas",
    "para gloria del Señor."
   ]
  ]
 },
 {
  "n": "5",
  "fecha": "Domingo 20 de diciembre",
  "iso": "2026-12-20",
  "tema": "El sí de María",
  "villancico": "Caminamos con María",
  "coro": [
   "Abre la puerta, hermano,",
   "que María va a pasar.",
   "Trae en su seno al Dios vivo",
   "que hoy nos quiere abrazar.",
   "Cantemos con alegría,",
   "Jesús está por llegar."
  ],
  "estrofas": [
   [
    "Caminamos con María",
    "por las calles del amor.",
    "Lleva en su vientre la vida,",
    "promesa del Redentor.",
    "José cuida cada paso",
    "con silencio y con oración."
   ],
   [
    "La noche se vuelve canto,",
    "la espera se hace fe.",
    "Cada casa es esperanza,",
    "cada paso es un amén.",
    "Dios se acerca en lo sencillo",
    "para el mundo renacer."
   ],
   [
    "No hay lugar en las posadas,",
    "pero hay lugar en el corazón,",
    "si dejamos que Dios entre",
    "con humildad y oración.",
    "Esta noche es diferente",
    "porque nace la salvación."
   ],
   [
    "Los faroles van brillando",
    "como estrellas de Belén.",
    "Cada canto es una ofrenda",
    "que sube hasta Dios también.",
    "Nuestra fe se hace camino",
    "para recibirlo bien."
   ],
   [
    "Que esta casa sea refugio",
    "para el niño que vendrá.",
    "Que el amor sea la posada",
    "donde Dios pueda habitar.",
    "Hoy cantamos con esperanza",
    "porque Él nos quiere salvar."
   ],
   [
    "En la fe de los sencillos",
    "Dios decide hoy nacer.",
    "Que esta posada nos enseñe",
    "a creer, amar y servir.",
    "Jesús llega a nuestras vidas",
    "para nunca más partir."
   ]
  ]
 },
 {
  "n": "6",
  "fecha": "Lunes 21 de diciembre",
  "iso": "2026-12-21",
  "tema": "Llenos del Espíritu Santo",
  "villancico": "Una Luz en el Camino",
  "coro": [
   "Una luz nos va guiando,",
   "es Jesús, Emmanuel.",
   "Nace pobre y nace humilde",
   "para darnos vida y fe.",
   "Cantemos en las posadas:",
   "gloria a Dios, gloria a Él."
  ],
  "estrofas": [
   [
    "Una luz brilla en la noche",
    "como estrella de Belén.",
    "Guía el paso del creyente",
    "que camina con su fe.",
    "María avanza en silencio,",
    "José cuida con su fe."
   ],
   [
    "La esperanza se hace canto",
    "en la voz del caminante.",
    "Cada puerta es una espera,",
    "cada casa es un altar.",
    "Dios se acerca a su pueblo",
    "para en él poder morar."
   ],
   [
    "No hay palacios ni riqueza,",
    "solo fe y sencillez.",
    "Pero el cielo se arrodilla",
    "ante el niño que ha de nacer.",
    "Hoy la noche es bendecida",
    "por su amor y su poder."
   ],
   [
    "Que esta casa sea posada",
    "para el Rey del universo.",
    "Que el amor sea la puerta",
    "que hoy le podamos abrir.",
    "Dios se queda entre nosotros",
    "para siempre compartir."
   ],
   [
    "Niños cantan con alegría,",
    "ancianos con devoción.",
    "Toda Iglesia peregrina",
    "se hace una sola canción.",
    "Hoy celebramos su venida",
    "con fe viva y corazón."
   ],
   [
    "Que esta noche nos transforme,",
    "que renazca el amor.",
    "Que Jesús viva en el mundo",
    "desde el fondo del corazón.",
    "Hoy cantamos en posadas",
    "para gloria del Señor."
   ]
  ]
 },
 {
  "n": "7",
  "fecha": "Martes 22 de diciembre",
  "iso": "2026-12-22",
  "tema": "Un corazón que alaba",
  "villancico": "Recibamos al Niño Dios",
  "coro": [
   "Ven, Niño Dios, a nacer",
   "en la casa y el corazón.",
   "Que tu paz llene la tierra",
   "y tu amor nuestra canción.",
   "Hoy te cantan las posadas",
   "con fe viva y con unión."
  ],
  "estrofas": [
   [
    "Recibamos al Niño Dios,",
    "alegría y oración.",
    "Que nazca en cada familia",
    "con justicia y con amor.",
    "Hoy la noche se hace luz",
    "porque llega el Redentor."
   ],
   [
    "María camina en silencio,",
    "José confía en el Señor.",
    "Cada paso es una promesa,",
    "cada canto una oración.",
    "Dios se hace pequeño",
    "para darnos salvación."
   ],
   [
    "Que esta noche sea distinta,",
    "que renazca la bondad.",
    "Que aprendamos de tu ejemplo",
    "a servir y a perdonar.",
    "Hoy Jesús nace en el mundo",
    "para darnos libertad."
   ],
   [
    "Los faroles nos acompañan",
    "como estrellas de Belén.",
    "Cada casa es una posada",
    "si dejamos a Dios entrar.",
    "Hoy cantamos con el alma",
    "porque Él nos quiere salvar."
   ],
   [
    "Que la fe sea el camino,",
    "que el amor sea el hogar.",
    "Que Jesús viva en nosotros",
    "hoy y siempre, sin final.",
    "Esta noche es bendecida",
    "por su gracia y su bondad."
   ],
   [
    "Con María y con José",
    "caminamos hacia Dios.",
    "Esta posada nos recuerda",
    "que Él vive entre nosotros.",
    "Hoy cantamos con alegría",
    "porque nació el Señor."
   ]
  ]
 },
 {
  "n": "8",
  "fecha": "Miércoles 23 de diciembre",
  "iso": "2026-12-23",
  "tema": "Dios es misericordioso",
  "villancico": "Esta Noche Dios Llega",
  "coro": [
   "Esta noche Dios llega",
   "a tu casa y a tu voz.",
   "Abre puertas, abre el alma,",
   "que ya viene el Salvador.",
   "Cantemos todos unidos:",
   "ha nacido el Redentor."
  ],
  "estrofas": [
   [
    "Esta noche Dios camina",
    "por las calles del corazón.",
    "Va buscando una posada",
    "donde nacer con amor.",
    "José cuida cada paso,",
    "María canta oración."
   ],
   [
    "No hay riquezas ni palacios,",
    "solo fe y humildad.",
    "Pero el cielo se arrodilla",
    "ante su divina paz.",
    "En un pesebre sencillo",
    "brilla eterna claridad."
   ],
   [
    "Cada canto es una súplica,",
    "cada paso una oración.",
    "En la posada se enciende",
    "la esperanza del Señor.",
    "Jesús nace entre los pobres",
    "para darnos salvación."
   ],
   [
    "Que los niños canten fuerte,",
    "que los grandes canten más.",
    "Que el amor sea la ofrenda",
    "que hoy podamos regalar.",
    "Dios se hace pequeño",
    "para enseñarnos a amar."
   ],
   [
    "María guarda el misterio,",
    "José confía en Dios.",
    "Y nosotros caminamos",
    "Esta noche es diferente",
    "porque nace el amor."
   ],
   [
    "Que esta posada nos una",
    "en justicia y en perdón.",
    "Que Jesús reine en el mundo",
    "desde el fondo del corazón.",
    "Hoy cantamos con alegría",
    "porque Dios ya nació."
   ]
  ]
 },
 {
  "n": "9",
  "fecha": "Jueves 24 de diciembre · Nochebuena",
  "iso": "2026-12-24",
  "tema": "El Sol que nace de lo alto",
  "villancico": "Dios Ha Nacido Entre Nosotros",
  "coro": [
   "Dios ha nacido esta noche,",
   "gloria al cielo y paz al mundo.",
   "Cantemos todos unidos",
   "que Jesús es el Señor.",
   "En las posadas cantamos",
   "con alegría y con amor."
  ],
  "estrofas": [
   [
    "Dios ha nacido entre nosotros",
    "en un pesebre de amor.",
    "Se hizo pequeño y humilde",
    "para salvar al mundo hoy.",
    "María canta en silencio,",
    "José adora al Salvador."
   ],
   [
    "No hay riquezas ni palacios,",
    "solo fe y sencillez.",
    "Pero el cielo se arrodilla",
    "ante el niño que ha de nacer.",
    "Hoy la tierra y todo el cielo",
    "cantan juntos un amén."
   ],
   [
    "Cada canto es una ofrenda,",
    "cada paso es oración.",
    "En la noche de las posadas",
    "Dios se queda en el hogar.",
    "Hoy celebramos su vida",
    "con fe viva y corazón."
   ],
   [
    "Que esta casa sea su templo,",
    "que el amor sea el altar.",
    "Que Jesús viva en nosotros",
    "hoy y siempre, sin final.",
    "Esta noche es bendecida",
    "por su gracia celestial."
   ],
   [
    "Niño Dios de manos tiernas,",
    "reina en nuestro caminar.",
    "Enséñanos con tu ejemplo",
    "a servir y a perdonar.",
    "Hoy cantamos con el alma",
    "porque tú nos quieres amar."
   ],
   [
    "Con María y con José",
    "hoy te queremos recibir.",
    "Que esta posada nos enseñe",
    "a vivir en tu verdad.",
    "Cantamos llenos de gozo",
    "porque Dios ya está aquí."
   ]
  ]
 }
]''')

STYLE = '''<style>
.nv-intro{max-width:760px;margin:0 auto;text-align:center;}
.nv-live{display:inline-block;margin:18px auto 0;padding:10px 20px;border-radius:999px;background:rgba(217,161,46,.16);color:#7a5608;font-weight:700;font-size:.95rem;}
.nv-today-btn{display:none;margin:18px auto 0;}
.nv-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:22px;margin-top:34px;align-items:start;}
.nv-day{background:#fff;border:1px solid rgba(201,162,77,.45);border-radius:18px;padding:24px 24px 18px;box-shadow:0 10px 26px -18px rgba(10,31,61,.35);scroll-margin-top:90px;}
.nv-day.is-today{border:2px solid var(--wine,#7a1420);box-shadow:0 14px 34px -14px rgba(122,20,32,.45);}
.nv-day.is-past{opacity:.72;}
.nv-num{font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:var(--wine,#7a1420);}
.nv-date{font-size:.92rem;color:#6b5f4a;margin:4px 0 10px;}
.nv-tema{font-size:1.3rem;line-height:1.25;margin:0 0 12px;color:var(--navy,#0a1f3d);}
.nv-vill{font-size:.95rem;margin:0;color:#3c3630;}
.nv-vill strong{color:var(--navy,#0a1f3d);}
.nv-badge{display:none;margin-left:8px;padding:2px 10px;border-radius:999px;background:var(--wine,#7a1420);color:#fff;font-size:.68rem;letter-spacing:.1em;}
.nv-day.is-today .nv-badge{display:inline-block;}
.nv-day details{margin-top:14px;border-top:1px solid rgba(201,162,77,.35);padding-top:10px;}
.nv-day summary{cursor:pointer;font-weight:700;color:var(--wine,#7a1420);font-size:.92rem;list-style:none;}
.nv-day summary::-webkit-details-marker{display:none;}
.nv-day summary:after{content:" ▾";}
.nv-day details[open] summary:after{content:" ▴";}
.nv-coro{background:#fbf6ea;border-left:4px solid #d9a12e;border-radius:8px;padding:12px 16px;margin:12px 0 14px;}
.nv-coro b{display:block;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:#7a5608;margin-bottom:4px;}
.nv-lyr p{margin:0 0 12px;font-size:.95rem;line-height:1.55;}
.nv-lyr .n{font-weight:700;color:var(--wine,#7a1420);margin-right:4px;}
.nv-share{text-align:center;margin-top:40px;}
</style>'''

def lineas(xs): return "<br>".join(xs)

def card(d):
    estrofas = "".join(f'<p><span class="n">{i}.</span>{lineas(e)}</p>' for i, e in enumerate(d["estrofas"], 1))
    return f'''
      <article class="nv-day" id="dia-{d["n"]}" data-fecha="{d["iso"]}">
        <div class="nv-num">Día {d["n"]}<span class="nv-badge">Hoy</span></div>
        <p class="nv-date">{d["fecha"]}</p>
        <h3 class="nv-tema">«{d["tema"]}»</h3>
        <p class="nv-vill">Villancico: <strong>{d["villancico"]}</strong></p>
        <details>
          <summary>Letra y coro</summary>
          <div class="nv-coro"><b>Coro</b>{lineas(d["coro"])}</div>
          <div class="nv-lyr">{estrofas}</div>
        </details>
      </article>'''

live = TRANSMISION or "Toda la Novena será en línea. La hora y el enlace de la transmisión se anunciarán en nuestras redes."
desc = "Novena de Navidad 2026 de la Renovación Carismática Católica de la Diócesis de Paterson: del miércoles 16 al jueves 24 de diciembre, en línea. Los 9 días con su tema, su villancico y la letra para cantar en familia."
share = "https://wa.me/?text=" + "Novena%20de%20Navidad%202026%20%E2%80%94%20RCC%20Paterson%20NJ%3A%20" + URL

html = head("Novena de Navidad 2026 — RCC Paterson NJ", desc, root=R, path=f"{OUT}/index.html",
            og_description="Del 16 al 24 de diciembre, en línea: los 9 días de la Novena con su tema y su villancico.",
            extra=STYLE) + f'''
<header class="hero-sub">
  <div class="container">
    <div class="breadcrumb"><a href="/">Inicio</a> / Novena de Navidad 2026</div>
    <span class="hero-edition">Renovación Carismática Católica — Diócesis de Paterson</span>
    <h1>Novena de Navidad 2026</h1>
    <p class="subtitle">Del miércoles 16 al jueves 24 de diciembre · En línea</p>
  </div>
</header>

<section>
  <div class="container">
    <div class="nv-intro">
      <span class="eyebrow">Preparemos el corazón</span>
      <h2>Nueve días para esperar a Jesús</h2>
      <p>Te invitamos a vivir la Novena de Navidad con toda la familia de la Renovación Carismática Católica de la Diócesis de Paterson. Cada día tiene su tema y su villancico: abre la letra y canta con nosotros desde tu casa.</p>
      <p class="nv-live">📺 {live}</p><br>
      <a class="btn btn-primary nv-today-btn" id="nv-today" href="#">Ir al día de hoy →</a>
    </div>
    <div class="nv-grid">{"".join(card(d) for d in DIAS)}
    </div>
    <div class="nv-share">
      <p>Comparte esta guía con tu grupo de oración y tu familia.</p>
      <a class="btn btn-outline" href="{share}" target="_blank" rel="noopener">Compartir por WhatsApp</a>
    </div>
  </div>
</section>
<script>
(function(){{
  var d=new Date(), p=function(n){{return (n<10?"0":"")+n;}};
  var hoy=d.getFullYear()+"-"+p(d.getMonth()+1)+"-"+p(d.getDate());
  var t=null;
  document.querySelectorAll(".nv-day").forEach(function(c){{
    var f=c.getAttribute("data-fecha");
    if(f===hoy){{c.classList.add("is-today");t=c;var det=c.querySelector("details");if(det)det.open=true;}}
    else if(f<hoy){{c.classList.add("is-past");}}
  }});
  if(t){{var b=document.getElementById("nv-today");b.style.display="inline-block";b.href="#"+t.id;}}
}})();
</script>
''' + footer(root=R) + TAIL

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
from build_revista import upsert_sitemap
upsert_sitemap([(URL, "2026-12-15", "weekly", "0.7")])
print(OUT + "/index.html:", len(html.encode("utf-8")), "bytes")
if PENDIENTES:
    print("POR CONFIRMAR antes del push:"); [print("  -", x) for x in PENDIENTES]
