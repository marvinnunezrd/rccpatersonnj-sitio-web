# -*- coding: utf-8 -*-
"""
NOVENA DE NAVIDAD 2026 — guía para rezar los 9 días (16 al 24 de diciembre), en línea, SIN transmisión en vivo.

Uso:  python build_novena.py
Resultado: novena-navidad-2026/index.html  (+ entrada en sitemap.xml)

Fuentes (verificadas el 15 dic 2026):
- Temas por día: encargo de Marvin (15 dic 2026), = Evangelio de la Misa de cada día.
- Orden de cada día: lámina «Cómo rezarla» del carrusel de 3. Diseño (vela · Evangelio · canto · intenciones)
  + estructura pedida por Marvin (persignarse, Padre Nuestro y Ave María completos); villancico al final del día.
- Oraciones: Compendio del Catecismo de la Iglesia Católica, Apéndice «Oraciones comunes» (vatican.va).
- Evangelio: citas del Leccionario según bible.usccb.org/es (Lecturas diarias, verificadas). TEXTO COMPLETO tomado de
  «La Sagrada Biblia», traducción católica de la Vulgata por Félix Torres Amat (Tomo XIII, 1836), DOMINIO PÚBLICO
  (Torres Amat murió en 1847), transcripción de Wikisource (es.wikisource.org/wiki/La_Sagrada_Biblia_(XIII)).
  Copiado con verificación SHA-256; se conserva la ortografía de 1836 y solo se corrigieron errores evidentes de
  transcripción (engendro→engendró ×12, engcedró/engéndró, Zachàrias→Zachârías, inerédulos→incrédulos,
  pondré→podré, enla/delas, se turbo→turbó, recobro→recobró, divulgaronse, Altisimo, «¿ Quién», Vida/Siglos).
- Villancicos: video «Cantos para Posadas Católicas · 10 Canciones», canal CANTOS DEL CIELO (YouTube,
  oexHW6ZJUMY). Se incrusta el tramo de cada canción (start/end), verificado con los subtítulos del video.
  El canal indica «Todos los derechos reservados»: por eso NO se publican las letras.
"""
import sys, os, json
sys.path.insert(0, ".")
from common import head, footer, TAIL, SITE_URL

R = "../"
OUT = "novena-navidad-2026"
URL = f"{SITE_URL}/{OUT}/"
VIDEO = "oexHW6ZJUMY"

EVANGELIOS = json.loads(r"""{"1": [[19, "Y Juan llamando á dos de ellos, enviólos á Jesus para que le hiciesen esta pregunta: ¿Eres tú aquel que ha de venir á salvar al mundo, ó debemos esperar á otro?"], [20, "Llegados á él los tales, le dijeron: Juan el Bautista nos ha enviado á tí para preguntarte: ¿Eres tú aquel que ha de venir, ó debemos esperar á otro?"], [21, "(En la misma hora curó Jesus á muchos de sus enfermedades y llagas, y de espíritus malignos, y dió vista á muchos ciegos.)"], [22, "Respondióles pues diciendo: Id y contad a Juan las cosas que habeis oido y visto: cómo los ciegos ven, los cojos andan, los leprosos quedan limpios, los sordos oyen, los muertos resucitan, á los pobres se les anuncia el Evangelio:"], [23, "y bienaventurado aquel que no se escandalizáre de mi proceder."]], "2": [[1, "Genealogía de Jesu-Christo, hijo de David, hijo de Abraham."], [2, "Abraham engendró á Isaac. Isaac engendró á Jacob. Jacob engendró á Júdas, y á sus hermanos."], [3, "Júdas engendró de Thamar á Pharés y á Zara. Pharés engendró á Esron. Esron engendró á Aram."], [4, "Aram engendró á Aminadab. Aminadab engendró á Naasson. Naasson engendró á Salmon."], [5, "Salmon engendró de Rahab á Booz. Booz engendró de Ruth á Obed. Obed engendró á Jessé. Jessé engendró al rey David."], [6, "El rey David engendró á Salomon de la que fue muger de Urías."], [7, "Salomon engendró á Roboam. Roboam engendró á Abías. Abías engendró á Asá."], [8, "Asá engendró á Josaphat. Josaphat engendró á Joram. Joram engendró á Ozías."], [9, "Ozías engendró á Joatham. Joatham engendró á Acház. Acház engendró á Ezechîas."], [10, "Ezechîas engendró á Manassés. Manassés engendró á Amon. Amon engendró á Josias."], [11, "Josías engendró á Jechónias y á sus hermanos cerca del tiempo de la trasportacion de los judíos á Babylonia."], [12, "Y despues que fueron trasportados á Babylonia: Jechónias engendró á Salathiel. Salathiel engendró á Zorobabel."], [13, "Zorobabel engendró á Abiud. Abiud engendró á Eliacim. Eliacim engendró á Azor."], [14, "Azor engendró á Sadoc. Sadoc engendró á Achîm. Achîm engendró á Eliud."], [15, "Eliud engendró á Eleazar. Eleazar engendró á Mathan. Mathan engendró á Jacob."], [16, "Y Jacob engendró á Joseph, el esposo de María, de la cual nació Jesus, por sobrenombre Christo."], [17, "Así son catorce todas las generaciones desde Abraham hasta David; y las de David hasta la trasportacion de los judios á Babylonia catorce generaciones; y tambien catorce las generaciones desde la trasportacion á Babylonia hasta Christo."]], "3": [[18, "Pero el nacimiento de Christo fue de esta manera: Estando desposada su madre María con Joseph, sin que antes hubiesen estado juntos, se halló que habia concebido en su seno por obra del Espíritu santo."], [19, "Mas Joseph su esposo, siendo, como era, justo, y no queriendo infamarla, deliberó dejarla secretamente."], [20, "Estando él en este pensamiento, hé aquí que un ángel del Señor le apareció en sueños, diciendo: Joseph hijo de David, no tengas recelo en recibir a María tu esposa en tu casa; porque lo que se ha engendrado en su vientre, es obra del Espíritu santo."], [21, "Así que parirá un hijo, á quien pondrás por nombre Jesus; pues él es el que ha de salvar á su pueblo ó librarle de sus pecados."], [22, "Todo lo cual se hizo en cumplimiento de lo que pronunció el Señor por el Profeta que dice:"], [23, "Sabed que una virgen concebirá y parirá un hijo, á quien pondrán por nombre Emmanuel, que traducido significa Dios con nosotros."], [24, "Con eso Joseph, al despertarse, hizo lo que le mandó el ángel del Señor, y recibió á su esposa."]], "4": [[5, "Siendo Heródes rey de Judea, hubo un sacerdote llamado Zachârías, de la familia sacerdotal de Abia, una de aquellas que servian por turno en el Templo, cuya muger, llamada Elisabeth, era igualmente del linage de Aaron."], [6, "Ambos eran justos á los ojos de Dios, guardando, como guardaban, todos los mandamientos y leyes del Señor irreprensiblemente,"], [7, "y no tenian hijos, porque Elisabeth era estéril, y ambos de avanzada edad."], [8, "Sucedió pues, que sirviendo él las funciones del sacerdocio en órden al culto divino, por su turno, que era el de Abia, le cupo en suerte,"], [9, "segun el estilo que habia entre los sacerdotes, entrar en el Templo del Señor ó lugar llamado Santo,"], [10, "á ofrecer el incienso; y todo el concurso del pueblo estaba orando de parte de á fuera en el átrio durante la oblacion del incienso."], [11, "Entonces se le apareció á Zachârías un ángel del Señor, puesto en pié á la derecha del altar del incienso."], [12, "Con cuya vista se estremeció Zachârías, y quedó sobrecogido de espanto."], [13, "Mas el ángel le dijo: No temas, Zachârías, pues tu oracion ha sido bien despachada: tú verás al Mesías; y tu muger Elisabeth te parirá un hijo, que será su precursor, á quien pondrás por nombre Juan:"], [14, "el cual será para tí objeto de gozo y de júbilo, y muchos se regocijarán en su nacimiento;"], [15, "porque ha de ser grande en la presencia del Señor. No beberá vino ni cosa que pueda embriagar, y será lleno del Espíritu santo ya desde el seno de su madre;"], [16, "y convertirá á muchos de los hijos de Israél al Señor Dios suyo:"], [17, "delante del cual irá él, revestido del espíritu y de la virtud o celo de Elías, para reunir los corazones de los padres ó patriarcas con los de los hijos, y conducir los incrédulos á la prudencia y fé de los antiguos justos, á fin de preparar al Señor un pueblo perfecto."], [18, "Pero Zachârías respondió al ángel: ¿Por dónde podré yo certificarme de eso? porque ya soy yo viejo, y mi muger de edad muy avanzada."], [19, "El ángel replicándole dijo: Yo soy Gabriel, que asisto al trono de Dios, de quien he sido enviado á hablarte, y á traerte esta feliz nueva."], [20, "Y desde ahora quedarás mudo, y no podrás hablar, hasta el dia en que sucedan estas cosas, por cuanto no has creido á mis palabras, las cuales se cumplirán á su tiempo."], [21, "Entre tanto estaba el pueblo esperando á Zachârías, y maravillándose de que se detuviese tanto en el Templo."], [22, "Salido en fin, no podia hablarles palabra: de donde conocieron que habia tenido en el Templo alguna vision. Él procuraba explicarse por señas, y permaneció mudo y sordo."], [23, "Cumplidos los dias de su ministerio, volvió á su casa:"], [24, "poco despues Elisabeth su esposa concibió, y estuvo cinco meses ocultando el preñado, diciendo para consigo:"], [25, "Esto ha hecho el Señor conmigo, ahora que ha tenido á bien borrar mi oprobio de delante de los hombres."]], "5": [[26, "Estando ya Elisabeth en su sexto mes, envió Dios al ángel Gabriel á Nazareth, ciudad de Galilea,"], [27, "á una virgen desposada con cierto varon de la casa de David, llamado Joseph, y el nombre de la virgen era María."], [28, "Y habiendo entrado el ángel á donde ella estaba, le dijo: Dios te salve ¡oh llena de gracia! el Señor es contigo: bendita tú eres entre todas las mugeres."], [29, "Al oir tales palabras la virgen se turbó, y púsose á considerar que significaría una tal salutacion."], [30, "Mas el ángel le dijo: ¡Oh Maria! no temas, porque has hallado gracia en los ojos de Dios."], [31, "Sábete que has de concebir en tu seno, y parirás un hijo, á quien pondrás por nombre Jesus."], [32, "Este será grande, y será llamado Hijo del Altísimo, al cual el Señor Dios dará el trono de su padre David; y reinará en la casa de Jacob eternamente,"], [33, "y su reino no tendrá fin."], [34, "Pero Maria dijo al ángel: ¿Cómo ha de ser eso? pues yo no conozco ni jamás conoceré varon alguno."], [35, "El ángel en respuesta le dijo: El Espíritu santo descenderá sobre ti, y la virtud del Altísimo te cubrirá con su sombra, ó fecundará. Por cuya causa el fruto santo que de tí nacerá, será llamado Hijo de Dios."], [36, "Y ahí tienes á tu parienta Elisabeth, que en su vejez ha concebido tambien un hijo; y la que se llamaba estéril, hoy cuenta ya el sexto mes:"], [37, "porque para Dios nada es imposible."], [38, "Entónces dijo Maria: He aquí la esclava del Señor, hágase en mi segun tu palabra. Y en seguida el ángel desapareciendo se retiró de su presencia."]], "6": [[39, "Por aquellos dias partió María, y se fue apresuradamente a las montañas de Judea á una ciudad de la tribu de Judá;"], [40, "y habiendo entrado en la casa de Zachârías, saludó á Elisabeth."], [41, "Lo mismo fue oir Elisabeth la salutacion de María que la criatura, ó el niño Juan, dió saltos de placer en su vientre; y Elisabeth se sintió llena del Espíritu santo;"], [42, "y exclamando en alta voz, dijo á María: Bendita tú eres entre todas las mugeres, y bendito es el fruto de tu vientre."], [43, "Y ¿de dónde á mi tanto bien que venga la madre de mi Señor á visitarme?"], [44, "Pues lo mismo fue penetrar la voz de tu salutacion en mis oidos, que dar saltos de júbilo la criatura en mi vientre."], [45, "¡Oh bienaventurada tú que has creido! porque se cumplirán sin falta las cosas que se te han dicho de parte del Señor."]], "7": [[46, "Entónces María dijo: Mi alma glorifica al Señor;"], [47, "y mi espíritu está trasportado de gozo en el Dios salvador mio."], [48, "Porque ha puesto los ojos en la bajeza de su esclava: por tanto ya desde ahora me llamarán bienaventurada todas las generaciones."], [49, "Porque ha hecho en mí cosas grandes aquel que es todopoderoso, cuyo nombre es santo;"], [50, "y cuya misericordia se derrama de generacion en generacion sobre los que le temen."], [51, "Hizo alarde del poder de su brazo: deshizo las miras del corazon de los soberbios."], [52, "Derribó del solio á los poderosos, y ensalzó á los humildes."], [53, "Colmó de bienes á los hambrientos, y á los ricos los despidió sin nada."], [54, "Acordándose de su misericordia, acogió á Israél su siervo;"], [55, "segun la promesa que hizo á nuestros padres, á Abraham y á su descendencia por los siglos de los siglos."], [56, "Y detúvose María con Elisabeth cosa de tres meses; y despues se volvió á su casa."]], "8": [[57, "Entre tanto le llegó á Elisabeth el tiempo de su alumbramiento, y dió a luz un hijo."], [58, "Supieron sus vecinos y parientes la gran misericordia que Dios le habia hecho, y se congratulaban con ella."], [59, "El dia octavo vinieron á la circuncision del niño, y llamábanle Zachârías, del nombre de su padre."], [60, "Pero su madre, oponiéndose, dijo: No por cierto, sino que se ha de llamar Juan."], [61, "Dijéronle: ¿No ves que nadie hay en tu familia que tenga ese nombre?"], [62, "Al mismo tiempo preguntaban por señas al padre del niño cómo queria que se le llamase."], [63, "Y él pidiendo la tablilla ó recado de escribir, escribió así: Juan es su nombre. Lo que llenó a todos de admiracion."], [64, "Y al mismo punto recobró el habla y uso de la lengua, y empezó á bendecir á Dios."], [65, "Con lo que un santo temor se apoderó de todas las gentes comarcanas: y divulgáronse todos estos sucesos por todo el pais de las montañas de Judea;"], [66, "y cuantos los oian, los meditaban en su corazon, diciéndose unos á otros: ¿Quién pensais ha de ser este niño? Porque verdaderamente la mano del Señor estaba con él."]], "9": [[67, "Ademas de que Zachârías su padre quedó lleno del Espíritu santo, y profetizó, diciendo:"], [68, "Bendito sea el Señor Dios de Israél, porque ha visitado, y redimido á su pueblo;"], [69, "y nos ha suscitado un poderoso Salvador en la casa de David su siervo:"], [70, "segun lo tenia anunciado por boca de sus santos Profetas, que han florecido en todos los siglos pasados;"], [71, "para librarnos de nuestros enemigos, y de las manos de todos aquellos que nos aborrecen:"], [72, "ejerciendo su misericordia con nuestros padres, y teniendo presente su alianza santa,"], [73, "conforme al juramento con que juró á nuestro padre Abraham que nos otorgaría la gracia"], [74, "de que, libertados de las manos de nuestros enemigos, le sirvamos sin temor,"], [75, "con verdadera santidad y justicia, ante su acatamiento, todos los dias de nuestra vida."], [76, "Y tú ¡oh niño! tú serás llamado el Profeta del Altísimo; porque irás delante del Señor á preparar sus caminos,"], [77, "enseñando la ciencia de la salvacion á su pueblo, para que obtenga el perdon de sus pecados,"], [78, "por las entrañas misericordiosas de nuestro Dios, que ha hecho que ese Sol naciente ha venido á visitarnos de lo alto del cielo,"], [79, "para alumbrar á los que yacen en las tinieblas y en la sombra de la muerte; para enderezar nuestros pasos por el camino de la paz."]]}""")

DIAS = json.loads(r"""[{"n": "1", "fecha": "Miércoles 16 de diciembre", "iso": "2026-12-16", "tema": "Jesús, el que esperamos", "lit": "Miércoles de la III semana de Adviento", "cita": "Lucas 7, 19-23", "usccb": "121626", "vill": "Ya Viene el Emmanuel", "ini": 0, "fin": 281}, {"n": "2", "fecha": "Jueves 17 de diciembre", "iso": "2026-12-17", "tema": "Dios escribe nuestra historia", "lit": "Jueves de la III semana de Adviento", "cita": "Mateo 1, 1-17", "usccb": "121726", "vill": "Peregrinos de Esperanza", "ini": 1288, "fin": 1607}, {"n": "3", "fecha": "Viernes 18 de diciembre", "iso": "2026-12-18", "tema": "José, el hombre justo", "lit": "Viernes de la III semana de Adviento", "cita": "Mateo 1, 18-24", "usccb": "121826", "vill": "Posada del Corazón", "ini": 2095, "fin": 2413}, {"n": "4", "fecha": "Sábado 19 de diciembre", "iso": "2026-12-19", "tema": "Dios escucha nuestra oración", "lit": "Sábado de la III semana de Adviento", "cita": "Lucas 1, 5-25", "usccb": "121926", "vill": "Llamando a tu Puerta", "ini": 516, "fin": 696}, {"n": "5", "fecha": "Domingo 20 de diciembre", "iso": "2026-12-20", "tema": "El sí de María", "lit": "IV Domingo de Adviento", "cita": "Lucas 1, 26-38", "usccb": "122026", "vill": "Caminamos con María", "ini": 1835, "fin": 2095}, {"n": "6", "fecha": "Lunes 21 de diciembre", "iso": "2026-12-21", "tema": "Llenos del Espíritu Santo", "lit": "Lunes de la IV semana de Adviento", "cita": "Lucas 1, 39-45", "usccb": "122126", "vill": "Una Luz en el Camino", "ini": 281, "fin": 516}, {"n": "7", "fecha": "Martes 22 de diciembre", "iso": "2026-12-22", "tema": "Un corazón que alaba", "lit": "Martes de la IV semana de Adviento", "cita": "Lucas 1, 46-56", "usccb": "122226", "vill": "Recibamos al Niño Dios", "ini": 2413, "fin": 2678}, {"n": "8", "fecha": "Miércoles 23 de diciembre", "iso": "2026-12-23", "tema": "Dios es misericordioso", "lit": "Miércoles de la IV semana de Adviento", "cita": "Lucas 1, 57-66", "usccb": "122326", "vill": "Esta Noche Dios Llega", "ini": 1607, "fin": 1835}, {"n": "9", "fecha": "Jueves 24 de diciembre · Nochebuena", "iso": "2026-12-24", "tema": "El Sol que nace de lo alto", "lit": "Jueves de la IV semana de Adviento · Misa de la mañana", "cita": "Lucas 1, 67-79", "usccb": "122426", "vill": "Dios Ha Nacido Entre Nosotros", "ini": 988, "fin": 1288}]""")

SENAL = "En el nombre del Padre y del Hijo y del Espíritu Santo. Amén."
PADRE = ["Padre nuestro que estás en el cielo,", "santificado sea tu Nombre;", "venga a nosotros tu reino;",
         "hágase tu voluntad", "en la tierra como en el cielo.", "Danos hoy nuestro pan de cada día;",
         "perdona nuestras ofensas,", "como también nosotros perdonamos", "a los que nos ofenden;",
         "no nos dejes caer en la tentación,", "y líbranos del mal. Amén."]
AVE = ["Dios te salve, María, llena eres de gracia;", "el Señor es contigo.", "Bendita tú eres entre todas las mujeres,",
       "y bendito es el fruto de tu vientre, Jesús.", "Santa María, Madre de Dios,", "ruega por nosotros, pecadores,",
       "ahora y en la hora de nuestra muerte. Amén."]


# Oraciones sugeridas (propuesta de 4. Webmaster, 15 dic 2026, basada en el Evangelio de cada día).
# POR APROBAR por Marvin (contenido doctrinal). No son citas de ningún autor.
ORACIONES = {
 "1": "Señor Jesús, Tú eres el que esperamos. Abre nuestros ojos para reconocer tus obras en medio de nosotros: los enfermos que sanas y los pobres que reciben tu Buena Noticia. Que nada nos aparte de ti. Ven, Señor Jesús. Amén.",
 "2": "Padre de bondad, Tú escribes nuestra historia con amor fiel, de generación en generación. Te entregamos nuestra familia, con sus luces y sus sombras: haz de ella un camino hacia tu Hijo. Ven, Señor Jesús. Amén.",
 "3": "San José, hombre justo, enséñanos a escuchar a Dios en el silencio y a obedecerle con confianza. Señor, danos un corazón que reciba a Jesús y a María en nuestra casa. Ven, Señor Jesús. Amén.",
 "4": "Dios fiel, Tú escuchas nuestra oración aunque la respuesta tarde. Como a Zacarías e Isabel, renuévanos la esperanza y aleja de nosotros la duda, para que confiemos en tu tiempo y en tu palabra. Ven, Señor Jesús. Amén.",
 "5": "María, Madre nuestra, tu «sí» abrió la puerta al Salvador. Ayúdanos a decir también: «Hágase en mí según tu palabra». Que el Espíritu Santo nos haga dóciles a la voluntad del Padre. Ven, Señor Jesús. Amén.",
 "6": "Espíritu Santo, que llenaste de alegría a Isabel, llénanos de tu presencia. Que, como María, salgamos con prisa y con amor al encuentro de los demás, llevando a Jesús. Ven, Señor Jesús. Amén.",
 "7": "Señor, con María proclamamos tu grandeza, porque has hecho obras grandes en nosotros. Danos un corazón humilde y agradecido que te alabe siempre. Ven, Señor Jesús. Amén.",
 "8": "Dios de misericordia, tu mano estaba con Juan desde su nacimiento. Abre nuestros labios para bendecirte, como a Zacarías, y haz que tu misericordia llegue a cada hogar. Ven, Señor Jesús. Amén.",
 "9": "Bendito seas, Señor, porque has visitado a tu pueblo. Que el Sol que nace de lo alto ilumine esta Nochebuena y guíe nuestros pasos por el camino de la paz. Ven, Señor Jesús. Amén.",
}

STYLE = """<style>
.nv-intro{max-width:760px;margin:0 auto;text-align:center;}
.nv-note{display:inline-block;margin:18px auto 0;padding:10px 20px;border-radius:999px;background:rgba(217,161,46,.16);color:#7a5608;font-weight:700;font-size:.95rem;}
.nv-today-btn{display:none;margin:18px auto 0;}
.nv-list{max-width:860px;margin:34px auto 0;display:flex;flex-direction:column;gap:18px;}
.nv-day{background:#fff;border:1px solid rgba(201,162,77,.45);border-radius:18px;box-shadow:0 10px 26px -18px rgba(10,31,61,.35);scroll-margin-top:90px;overflow:hidden;}
.nv-day.is-today{border:2px solid var(--wine,#7a1420);box-shadow:0 14px 34px -14px rgba(122,20,32,.45);}
.nv-day.is-past{opacity:.75;}
.nv-day > summary{list-style:none;cursor:pointer;display:flex;gap:20px;align-items:center;padding:20px 24px;}
.nv-day > summary::-webkit-details-marker{display:none;}
.nv-badge-n{flex:0 0 64px;height:64px;border-radius:50%;background:var(--navy,#0a1f3d);color:#f2cb69;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1;}
.nv-badge-n small{font-size:.6rem;letter-spacing:.14em;font-weight:800;}
.nv-badge-n b{font-size:1.6rem;}
.nv-head{flex:1;min-width:0;}
.nv-date{font-size:.9rem;color:#6b5f4a;margin:0;}
.nv-tema{font-size:1.25rem;line-height:1.25;margin:4px 0 4px;color:var(--navy,#0a1f3d);}
.nv-cita{font-size:.88rem;color:var(--wine,#7a1420);font-weight:700;margin:0;}
.nv-hoy{display:none;margin-left:8px;padding:2px 10px;border-radius:999px;background:var(--wine,#7a1420);color:#fff;font-size:.66rem;letter-spacing:.1em;vertical-align:middle;}
.nv-day.is-today .nv-hoy{display:inline-block;}
.nv-chev{flex:0 0 auto;font-size:.85rem;font-weight:700;color:var(--wine,#7a1420);}
.nv-chev:after{content:"Rezar ▾";}
.nv-day[open] .nv-chev:after{content:"Cerrar ▴";}
.nv-body{border-top:1px solid rgba(201,162,77,.35);padding:8px 24px 24px;}
.nv-pasos{list-style:none;counter-reset:paso;margin:0;padding:0;}
.nv-pasos > li{counter-increment:paso;position:relative;padding:16px 0 16px 52px;border-bottom:1px dashed rgba(201,162,77,.4);}
.nv-pasos > li:last-child{border-bottom:0;}
.nv-pasos > li:before{content:counter(paso);position:absolute;left:0;top:14px;width:34px;height:34px;border-radius:50%;background:#fbf6ea;border:2px solid #d9a12e;color:var(--navy,#0a1f3d);font-weight:800;display:flex;align-items:center;justify-content:center;}
.nv-pasos h4{margin:0 0 6px;font-size:1.05rem;color:var(--navy,#0a1f3d);}
.nv-pasos p{margin:0 0 6px;font-size:.97rem;line-height:1.6;color:#3c3630;}
.nv-oracion{background:#fbf6ea;border-left:4px solid #d9a12e;border-radius:8px;padding:12px 16px;margin-top:8px;}
.nv-video{position:relative;width:100%;aspect-ratio:16/9;margin-top:10px;border-radius:12px;overflow:hidden;background:#0a1f3d;}
.nv-video iframe{position:absolute;inset:0;width:100%;height:100%;border:0;}
.nv-pasos a{color:var(--wine,#7a1420);font-weight:700;}
.nv-evangelio{background:#fbf6ea;border-left:4px solid #d9a12e;border-radius:8px;padding:14px 18px;margin:10px 0 8px;}
.nv-evangelio .t{font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;font-weight:800;color:#7a5608;margin:0 0 8px;}
.nv-evangelio p{margin:0 0 4px;line-height:1.65;}
.nv-evangelio sup{font-size:.68em;font-weight:800;color:var(--wine,#7a1420);margin-right:3px;}
.nv-version{max-width:860px;margin:26px auto 0;font-size:.82rem;color:#8a7d64;text-align:center;}
.nv-solo{margin:12px 0 0;font-size:.88rem;}
.nv-solo a{color:var(--wine,#7a1420);font-weight:700;}
.nv-nav{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;max-width:860px;margin:26px auto 0;}
.nv-credit{font-size:.8rem;color:#8a7d64;margin-top:6px;}
.nv-share{text-align:center;margin-top:40px;}
@media (max-width:560px){.nv-day > summary{padding:16px;gap:14px}.nv-badge-n{flex-basis:52px;height:52px}.nv-badge-n b{font-size:1.3rem}.nv-body{padding:4px 16px 18px}.nv-pasos > li{padding-left:0}.nv-pasos > li:before{position:static;margin-bottom:8px}.nv-oracion{padding:10px 12px}.nv-chev{display:none}}
</style>"""

def og_alt(t):
    """Texto alternativo de la imagen para compartir (Open Graph y X/Twitter)."""
    t = t.replace('"', "&quot;")
    return f'<meta property="og:image:alt" content="{t}">\n<meta name="twitter:image:alt" content="{t}">\n'

def lineas(xs): return "<br>".join(xs)

def dia(d, abierto=False, enlace=True):
    ev = f"https://bible.usccb.org/es/bible/lecturas/{d['usccb']}.cfm"
    vid = f"https://www.youtube-nocookie.com/embed/{VIDEO}?start={d['ini']}&end={d['fin']}&rel=0"
    return f"""
      <details class="nv-day" id="dia-{d['n']}" data-fecha="{d['iso']}"{" open" if abierto else ""}>
        <summary>
          <span class="nv-badge-n"><small>DÍA</small><b>{d['n']}</b></span>
          <span class="nv-head">
            <p class="nv-date">{d['fecha']}<span class="nv-hoy">HOY</span></p>
            <h3 class="nv-tema">«{d['tema']}»</h3>
            <p class="nv-cita">Evangelio: {d['cita']}</p>
          </span>
          <span class="nv-chev"></span>
        </summary>
        <div class="nv-body">
          {f'<p class="nv-solo"><a href="/{OUT}/dia-{d["n"]}/">Abrir solo este día (enlace para compartir) →</a></p>' if enlace else ""}
          <ol class="nv-pasos">
            <li><h4>Nos reunimos y encendemos una vela</h4><p>En familia o con tu grupo de oración, preparamos el corazón para recibir a Jesús.</p></li>
            <li><h4>Nos persignamos</h4><div class="nv-oracion">{SENAL}</div></li>
            <li><h4>Rezamos el Padre Nuestro</h4><div class="nv-oracion">{lineas(PADRE)}</div></li>
            <li><h4>Rezamos el Ave María</h4><div class="nv-oracion">{lineas(AVE)}</div></li>
            <li><h4>Leemos el Evangelio del día</h4><p><strong>{d['cita']}</strong> · {d['lit']} · Tema de hoy: <strong>«{d['tema']}»</strong></p>
              <div class="nv-evangelio"><p class="t">Evangelio según San {"Mateo" if d['cita'].startswith("Mateo") else "Lucas"}</p><p>{" ".join(f"<sup>{n}</sup>{t}" for n, t in EVANGELIOS[d['n']])}</p></div>
              <p><a href="{ev}" target="_blank" rel="noopener">Ver la lectura del día en el Leccionario (USCCB) →</a></p></li>
            <li><h4>Tiempo para reflexionar el Evangelio</h4><p>Guardamos unos minutos de silencio. ¿Qué nos dice hoy el Señor sobre «{d['tema']}»? Quien lo desee puede compartir lo que el Evangelio le dejó en el corazón.</p></li>
            <li><h4>Ponemos nuestras intenciones</h4><p>Oramos unos por otros, guiados por el Espíritu Santo.</p></li>
            <li><h4>Oración sugerida</h4><div class="nv-oracion">{ORACIONES[d['n']]}</div></li>
            <li><h4>Cerramos cantando: «{d['vill']}»</h4>
              <div class="nv-video"><iframe src="{vid}" title="Villancico «{d['vill']}»" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
              <p class="nv-credit">Villancico: «{d['vill']}» · Cantos del Cielo (YouTube).</p></li>
          </ol>
        </div>
      </details>"""

desc = ("Novena de Navidad 2026 de la Renovación Carismática Católica de la Diócesis de Paterson: del miércoles 16 al jueves 24 "
        "de diciembre. Guía para rezarla en familia cada día: Evangelio, oraciones y villancico.")
share = "https://wa.me/?text=" + "Novena%20de%20Navidad%202026%20%E2%80%94%20RCC%20Paterson%20NJ%3A%20" + URL

html = head("Novena de Navidad 2026 — RCC Paterson NJ", desc, root=R, path=f"{OUT}/index.html",
            og_description="Del 16 al 24 de diciembre: la guía para rezar cada día de la Novena en familia.",
            og_image="assets/img/novena/og/novena-2026-og.jpg",
            extra=og_alt("Novena de Navidad 2026 de la Renovación Carismática Católica de la Diócesis de Paterson, del 16 al 24 de diciembre") + STYLE) + f"""
<header class="hero-sub">
  <div class="container">
    <div class="breadcrumb"><a href="/">Inicio</a> / Novena de Navidad 2026</div>
    <span class="hero-edition">Renovación Carismática Católica — Diócesis de Paterson</span>
    <h1>Novena de Navidad 2026</h1>
    <p class="subtitle">Del miércoles 16 al jueves 24 de diciembre · Guía para rezarla en familia</p>
  </div>
</header>

<section>
  <div class="container">
    <div class="nv-intro">
      <span class="eyebrow">Preparemos el corazón</span>
      <h2>Nueve días para esperar a Jesús</h2>
      <p>Te invitamos a vivir la Novena de Navidad con toda la familia de la Renovación Carismática Católica de la Diócesis de Paterson. Cada día tiene su tema, su Evangelio y su villancico: abre el día, sigue los pasos en orden y recen juntos.</p>
      <a class="btn btn-primary nv-today-btn" id="nv-today" href="#">Ir al día de hoy →</a>
    </div>
    <div class="nv-list">{"".join(dia(d) for d in DIAS)}
    </div>
    <p class="nv-version">Texto del Evangelio: <em>La Sagrada Biblia</em>, traducción de Félix Torres Amat (1836), de dominio público, según la transcripción de Wikisource; se conserva la ortografía original. Oraciones: Compendio del Catecismo de la Iglesia Católica.</p>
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
    if(f===hoy){{c.classList.add("is-today");c.open=true;t=c;}}
    else if(f<hoy){{c.classList.add("is-past");}}
  }});
  if(t){{var b=document.getElementById("nv-today");b.style.display="inline-block";b.href="#"+t.id;}}
  function ancla(){{var h=location.hash.match(/^#dia-([1-9])$/);if(!h)return;var e=document.getElementById("dia-"+h[1]);if(e){{e.open=true;e.scrollIntoView();}}}}
  ancla(); window.addEventListener("hashchange", ancla);
}})();
</script>
""" + footer(root=R) + TAIL

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
# ---------- Una página por día: /novena-navidad-2026/dia-N/ (para QR y enlaces de redes) ----------
for k, d in enumerate(DIAS):
    prev = DIAS[k-1] if k > 0 else None
    nxt = DIAS[k+1] if k < len(DIAS)-1 else None
    nav = ('<div class="nv-nav">'
           + (f'<a class="btn btn-outline" href="/{OUT}/dia-{prev["n"]}/">← Día {prev["n"]}</a>' if prev else '<span></span>')
           + f'<a class="btn btn-outline" href="/{OUT}/">Ver los 9 días</a>'
           + (f'<a class="btn btn-outline" href="/{OUT}/dia-{nxt["n"]}/">Día {nxt["n"]} →</a>' if nxt else '<span></span>')
           + '</div>')
    titulo = f"Novena de Navidad 2026 · Día {d['n']}: «{d['tema']}» — RCC Paterson NJ"
    ddesc = (f"Día {d['n']} de la Novena de Navidad 2026 ({d['fecha']}): «{d['tema']}». Evangelio {d['cita']}, "
             f"oraciones y villancico «{d['vill']}». Renovación Carismática Católica de la Diócesis de Paterson.")
    page = head(titulo, ddesc, root="../../", path=f"{OUT}/dia-{d['n']}/index.html",
                og_description=f"{d['fecha']} · «{d['tema']}» · Evangelio {d['cita']}. Recemos juntos la Novena en familia.",
                og_image=f"assets/img/novena/og/novena-2026-dia-{d['n']}-og.jpg",
                extra=og_alt(f"Novena de Navidad 2026, día {d['n']}: «{d['tema']}». {d['fecha']}, Evangelio {d['cita']}") + STYLE) + f"""
<header class="hero-sub">
  <div class="container">
    <div class="breadcrumb"><a href="/">Inicio</a> / <a href="/{OUT}/">Novena de Navidad 2026</a> / Día {d['n']}</div>
    <span class="hero-edition">Novena de Navidad 2026</span>
    <h1>Día {d['n']}: «{d['tema']}»</h1>
    <p class="subtitle">{d['fecha']} · Evangelio: {d['cita']}</p>
  </div>
</header>
<section>
  <div class="container">
    <div class="nv-list">{dia(d, abierto=True, enlace=False)}
    </div>
    {nav}
    <p class="nv-version">Texto del Evangelio: <em>La Sagrada Biblia</em>, traducción de Félix Torres Amat (1836), de dominio público, según la transcripción de Wikisource; se conserva la ortografía original. Oraciones: Compendio del Catecismo de la Iglesia Católica.</p>
    <div class="nv-share"><a class="btn btn-outline" href="https://wa.me/?text=Novena%20de%20Navidad%202026%20%C2%B7%20D%C3%ADa%20{d['n']}%3A%20{URL}dia-{d['n']}/" target="_blank" rel="noopener">Compartir este día por WhatsApp</a></div>
  </div>
</section>
""" + footer(root="../../") + TAIL
    os.makedirs(f"{OUT}/dia-{d['n']}", exist_ok=True)
    with open(f"{OUT}/dia-{d['n']}/index.html", "w", encoding="utf-8", newline="\n") as f:
        f.write(page)

from build_revista import upsert_sitemap
upsert_sitemap([(URL, "2026-12-15", "weekly", "0.7")] + [(f"{URL}dia-{d['n']}/", "2026-12-15", "weekly", "0.6") for d in DIAS])
print(OUT + "/index.html:", len(html.encode("utf-8")), "bytes")
