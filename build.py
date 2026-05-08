"""Generador completo de las paginas del sitio Salesianos Deusto.
Toma header/announcement/drawer/footer del index.html y genera el resto.
"""
from pathlib import Path
import re

ROOT = Path(__file__).parent
INDEX = (ROOT / "index.html").read_text(encoding="utf-8")

def between(src, start_marker, end_marker):
    i = src.index(start_marker)
    j = src.index(end_marker, i)
    return src[i:j]

ANNOUNCE_BLOCK = between(INDEX, "<!-- Announcement -->", "<!-- NAV -->")
NAV_BLOCK_TPL  = between(INDEX, "<!-- NAV -->", "<!-- DRAWER -->")
DRAWER_BLOCK   = between(INDEX, "<!-- DRAWER -->", "<!-- HERO -->")
FOOTER_BLOCK   = INDEX[INDEX.index("<!-- FOOTER -->"):INDEX.index("<script src=\"assets/app.js\"></script>")]

HEAD_TPL = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{title} · Salesianos Deusto</title>
<meta name="description" content="{desc}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css" />
</head>
<body>
"""
FOOT_TPL = """<script src="assets/app.js"></script>
</body>
</html>
"""

def build_page(slug, title, desc, body_html):
    html = HEAD_TPL.format(title=title, desc=desc)
    html += ANNOUNCE_BLOCK + NAV_BLOCK_TPL + DRAWER_BLOCK + body_html + FOOTER_BLOCK + FOOT_TPL
    (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")

# ============================================================
# HELPERS DE CONTENIDO
# ============================================================

def page_header(eyebrow, h1_html, lead, crumbs):
    return f"""
<section class="page-header">
  <div class="container">
    <div class="breadcrumb">{crumbs}</div>
    <span class="eyebrow"><span class="dot"></span>{eyebrow}</span>
    <h1>{h1_html}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>"""

def two_col(prose_html, side_title, side_items, cta_label="Pedir informacion"):
    side = "\n".join(f'<div class="item"><strong>{k}</strong> {v}</div>' for k,v in side_items)
    return f"""
<section class="block">
  <div class="container two-col">
    <div class="prose">{prose_html}</div>
    <aside class="side-card">
      <h4>{side_title}</h4>
      {side}
      <div class="item" style="border:none;padding-top:18px;">
        <a href="contacto.html#info" class="btn btn-primary" style="width:100%;justify-content:center;">{cta_label}</a>
      </div>
    </aside>
  </div>
</section>"""

def ficha_ciclo(slug, eyebrow, h1_html, lead, crumbs, meta, modules, salidas, accesos, modalidad):
    """Ficha detallada de un ciclo FP o curso."""
    meta_html = "\n".join(f'<div class="m"><strong>{v}</strong><span>{k}</span></div>' for k,v in meta)
    modules_html = "\n".join(f'<div class="mod"><span>{i:02d}</span><div>{m}</div></div>' for i,m in enumerate(modules,1))
    salidas_html = "\n".join(f'<li>{s}</li>' for s in salidas)
    accesos_html = "\n".join(f'<li>{a}</li>' for a in accesos)
    return page_header(eyebrow, h1_html, lead, crumbs) + f"""
<section class="block">
  <div class="container">
    <div class="ficha-meta">{meta_html}</div>
    <div class="two-col" style="margin-top:20px;">
      <div class="prose">
        <h2>Que vas a aprender</h2>
        <div class="modules">{modules_html}</div>
        <h2>Salidas profesionales</h2>
        <ul>{salidas_html}</ul>
        <h2>Acceso</h2>
        <ul>{accesos_html}</ul>
        <h2>Modalidad</h2>
        <p>{modalidad}</p>
      </div>
      <aside class="side-card">
        <h4>{eyebrow}</h4>
        <div class="item"><strong>Horario</strong> Mañana / Tarde</div>
        <div class="item"><strong>Prácticas (FCT)</strong> En empresa de Bizkaia</div>
        <div class="item"><strong>Erasmus+</strong> Plazas FCT en UE</div>
        <div class="item"><strong>Idiomas</strong> Preparación B2 EN + EGA</div>
        <div class="item" style="border:none;padding-top:18px;">
          <a href="contacto.html#info" class="btn btn-primary" style="width:100%;justify-content:center;">Solicitar información</a>
          <a href="secretaria-informacion.html" class="btn btn-ghost" style="width:100%;justify-content:center;margin-top:10px;">Matricular</a>
        </div>
      </aside>
    </div>
  </div>
</section>"""

def cards_grid(cards, cols=3):
    """cards: lista de (href, icon, title, sub). Devuelve fp-grid."""
    html = f'<div class="fp-grid" style="grid-template-columns:repeat({cols},1fr);">'
    for href, ico, t, sub in cards:
        html += f'<a href="{href}" class="fp-card"><div class="ico">{ico}</div><h4>{t}</h4><p>{sub}</p></a>'
    html += '</div>'
    return html

def landing_section(eyebrow, h1_html, lead, crumbs, intro_html, cards, cards_cols=3):
    return page_header(eyebrow, h1_html, lead, crumbs) + f"""
<section class="block">
  <div class="container">
    <div class="prose" style="max-width:860px;margin:0 auto 40px;text-align:center;">{intro_html}</div>
    {cards_grid(cards, cards_cols)}
  </div>
</section>"""

# ============================================================
# DATASET DE PAGINAS
# ============================================================

PAGES = []

# ---------- NOSOTROS ----------
PAGES.append(("salesianos-deusto", "Salesianos Deusto",
  "Nosotros: historia, direccion, carisma salesiano y comunidad educativa en Bilbao.",
  landing_section(
    "Nosotros", "Una casa, una escuela, una <em>parroquia</em>.",
    "Desde 1938 en el barrio de Deusto. Aqui te presentamos quienes somos, como trabajamos y que nos inspira.",
    '<a href="index.html">Inicio</a> / <span>Nosotros</span>',
    "<p>Somos un colegio concertado y Centro de Formacion Profesional en el corazon de Bilbao. Educamos desde 0 hasta 24 anos en el estilo de Don Bosco: cercania, exigencia y vocacion.</p>",
    [
      ("colegio-direccion.html","🏛","Colegio — Direccion","Equipo directivo y organigrama"),
      ("don-bosco.html","✦","Sobre Don Bosco","Fundador · Sistema Preventivo"),
      ("los-salesianos.html","⛪","Los Salesianos","Familia Salesiana de Don Bosco"),
    ])
))

PAGES.append(("colegio-direccion", "Colegio — Direccion",
  "Equipo directivo, organigrama y gobierno del colegio Salesianos Deusto.",
  page_header("Nosotros — Colegio / Direccion",
    "El equipo que <em>sostiene</em> la casa.",
    "Una direccion colegiada y participativa, con tres areas titulares (Infantil-Primaria, Secundaria-Bachillerato y FP) y una gerencia compartida.",
    '<a href="index.html">Inicio</a> / <a href="salesianos-deusto.html">Nosotros</a> / <span>Colegio — Direccion</span>') +
  two_col(
    """<h2>Historia en breve</h2>
<p>Fundado el <strong>11 de enero de 1938</strong> por Don Tomas Urquijo. Reconocimiento oficial en 1947. Mas de 20 promociones, miles de antiguos alumnos y una red viva de familias.</p>
<h2>Organos de gobierno</h2>
<h3>Equipo Directivo</h3>
<ul><li><strong>Director titular</strong> — representa al colegio ante la Inspectoria Salesiana</li>
<li><strong>Director pedagogico de Infantil y Primaria</strong></li>
<li><strong>Director pedagogico de ESO y Bachillerato</strong></li>
<li><strong>Director pedagogico de FP</strong></li>
<li><strong>Administrador</strong></li>
<li><strong>Coordinador de Pastoral</strong></li></ul>
<h3>Consejo Escolar</h3>
<p>Integrado por direccion, representantes del claustro, familias, alumnado y personal no docente. Se reune 3 veces por curso.</p>
<h3>Claustro</h3>
<p>120 docentes aproximadamente, entre PES, maestros, tecnicos de FP y personal de apoyo.</p>
<h2>Afiliaciones</h2>
<ul><li><strong>Kristau Eskola</strong> · patronal de la escuela cristiana del Pais Vasco</li>
<li><strong>Hetel</strong> · red de centros de FP de iniciativa social</li>
<li><strong>IPC</strong> · International Primary Curriculum</li>
<li><strong>Erasmus+</strong> · movilidad europea</li></ul>""",
    "Ficha",
    [("Fundacion","11 enero 1938"),("Titularidad","Inspectoria Salesiana Santiago el Mayor"),("Modelo","Concertado + FP"),("Lineas","3 por etapa"),("Alumnado","2.100+"),("Profesorado","120+ docentes")])
))

PAGES.append(("don-bosco", "Sobre Don Bosco",
  "San Juan Bosco, fundador de los Salesianos. Sistema Preventivo: razon, religion y amor.",
  page_header("Nosotros — Don Bosco",
    "Don Bosco: <em>el corazon</em> de este colegio.",
    "Su figura, su vida y el metodo educativo que dejo al mundo — el Sistema Preventivo — siguen orientando todo lo que hacemos.",
    '<a href="index.html">Inicio</a> / <a href="salesianos-deusto.html">Nosotros</a> / <span>Sobre Don Bosco</span>') +
  two_col(
    """<h2>Quien fue</h2>
<p>Juan Melchor Bosco Occhiena (1815—1888) fue un sacerdote italiano que dedico su vida a los jovenes pobres de Turin durante la revolucion industrial. Fundador de la Congregacion Salesiana (1859), del Instituto de las Hijas de Maria Auxiliadora (1872) y de la Asociacion de Cooperadores Salesianos.</p>
<h2>El Sistema Preventivo</h2>
<p>El metodo educativo de Don Bosco se resume en <strong>tres palabras</strong>:</p>
<h3>Razon</h3>
<p>Educar explicando el porque, respetando los ritmos y cultivando el pensamiento critico. La libertad se ensena dando razones.</p>
<h3>Religion</h3>
<p>Una mirada trascendente que da sentido al estudio, al trabajo y al servicio. Abierta a todos.</p>
<h3>Amor</h3>
<p>"Que los jovenes no solo sean amados, sino que sepan que son amados." Presencia educativa, cercania y alegria como pedagogia.</p>
<h2>Frases para recordar</h2>
<ul><li>"La educacion es cosa del corazon."</li>
<li>"Basta con que sean jovenes para que yo los ame."</li>
<li>"Sed alegres — la tristeza es para los que no aman."</li>
<li>"El estudio es una forma de oracion cuando se hace con amor."</li></ul>""",
    "Don Bosco",
    [("Nacimiento","16 agosto 1815 · Becchi"),("Muerte","31 enero 1888 · Turin"),("Canonizacion","1934 · Pio XI"),("Obra mayor","Oratorio de Valdocco"),("Fiesta","31 de enero"),("Congregaciones","SDB · FMA · Cooperadores")])
))

PAGES.append(("los-salesianos", "Los Salesianos",
  "La Familia Salesiana: SDB, FMA, Cooperadores y Antiguos Alumnos.",
  page_header("Nosotros — Los Salesianos",
    "Una <em>familia</em> mundial al servicio de la juventud.",
    "La Congregacion Salesiana (SDB) esta hoy presente en 134 paises. En Bilbao formamos parte de la Inspectoria Santiago el Mayor.",
    '<a href="index.html">Inicio</a> / <a href="salesianos-deusto.html">Nosotros</a> / <span>Los Salesianos</span>') +
  two_col(
    """<h2>Quienes somos</h2>
<p>La Sociedad de San Francisco de Sales (SDB), conocidos como Salesianos de Don Bosco, es una congregacion religiosa fundada en 1859. Reunimos a sacerdotes y hermanos coadjutores dedicados a la educacion y evangelizacion de los jovenes, especialmente los mas pobres.</p>
<h2>La Familia Salesiana</h2>
<h3>SDB — Salesianos</h3>
<p>Religiosos que acompanan colegios, parroquias, centros juveniles, oratorios, misiones y obras sociales.</p>
<h3>FMA — Hijas de Maria Auxiliadora</h3>
<p>Fundadas por Don Bosco y Maria Mazzarello en 1872. Rama femenina con la misma mision educativa.</p>
<h3>Cooperadores Salesianos</h3>
<p>Seglares (hombres y mujeres) que viven el carisma salesiano en su vida cotidiana, profesional y familiar.</p>
<h3>ADMAs — Asociacion de Maria Auxiliadora</h3>
<p>Devocion mariana salesiana: oracion, formacion y compromiso apostolico.</p>
<h3>Antiguos Alumnos/as</h3>
<p>Exalumnado organizado que mantiene vivo el espiritu salesiano. Revistas, encuentros y proyectos solidarios.</p>
<h2>En Bilbao</h2>
<p>La Inspectoria Salesiana Santiago el Mayor agrupa 35 obras en Espana. En Bizkaia: Deusto, Barakaldo y Cruces. Casa general en Roma, web <a href="http://www.sdb.org" target="_blank">sdb.org</a>.</p>""",
    "Familia Salesiana",
    [("Fundacion SDB","1859 · Turin"),("Paises","134"),("Presencia","15.300 SDB + 12.800 FMA"),("Inspectoria","Santiago el Mayor"),("Casa general","Roma · SDB"),("Nuestra pag.","<a href='http://salesianos.es' target='_blank'>salesianos.es</a>")])
))

# ---------- PLAN EDUCATIVO ----------
PAGES.append(("plan-educativo", "Plan educativo del colegio",
  "Proyecto educativo integral de Salesianos Deusto: mision, vision, metodologia y evaluacion.",
  page_header("Plan educativo",
    "El <em>plan</em> que articula nuestro colegio.",
    "Un proyecto educativo pastoral vivo, revisado cada trienio, que se concreta en objetivos, metodologias e indicadores para cada etapa.",
    '<a href="index.html">Inicio</a> / <span>Plan educativo</span>') +
  two_col(
    """<h2>Mision</h2>
<p>Educar a ninos, ninas y jovenes en el estilo de Don Bosco, formando <strong>buenos cristianos y honrados ciudadanos</strong>. Ofrecer una educacion integral que combine rigor academico, acompanamiento personal y compromiso social.</p>
<h2>Vision</h2>
<p>Ser un colegio referente en Bizkaia por su calidad educativa, su innovacion pedagogica y su capacidad de acoger a todas las familias — especialmente las mas necesitadas.</p>
<h2>Valores</h2>
<ul><li><strong>Popular, libre y abierta</strong> a todas las clases sociales, con preferencia por los mas necesitados.</li>
<li><strong>Alumno/a en el centro</strong> de la accion educativa.</li>
<li><strong>Familia educadora</strong> — el colegio es "su propia casa".</li>
<li><strong>Personalizacion</strong> de las relaciones educativas.</li>
<li><strong>Solidaridad</strong> con los pobres y los que mas sufren.</li></ul>
<h2>Metodologia transversal</h2>
<h3>Aprendizaje basado en proyectos (ABP)</h3><p>Infantil, Primaria y ESO trabajan por proyectos transversales que integran competencias y areas.</p>
<h3>Aprendizaje cooperativo</h3><p>Estructuras Kagan, roles rotativos, co-evaluacion entre iguales.</p>
<h3>Proyecto digital Aukera</h3><p>Chromebook 1:1 desde 5o de Primaria. Competencia digital como area transversal.</p>
<h3>Rutinas y destrezas de pensamiento</h3><p>Visible Thinking (Harvard Project Zero). Infantil y Primaria.</p>
<h3>Plurilinguismo</h3><p>Euskera — Castellano — Ingles. Certificaciones B2/C1 al finalizar Bachillerato. Oral Assistant nativo en Primaria.</p>
<h2>Evaluacion</h2>
<p>Evaluamos por competencias, con rubricas publicas, autoevaluacion y evaluaciones trimestrales. Incluimos evaluaciones externas ISEI-IVEI y pruebas B2/C1 Oxford, EGA y DELF.</p>
<h2>Plan de accion tutorial (PAT)</h2>
<p>Cada grupo tiene un tutor/a estable que se reune semanalmente con cada alumno/a y trimestralmente con la familia. Coordinacion con psicopedagoga del centro.</p>
<h2>Ambiente seguro</h2>
<p>Protocolo integral de proteccion del menor, formacion obligatoria del personal y canal confidencial 24/7.</p>""",
    "Plan educativo",
    [("Documento","PEC revisado 2024-2027"),("Lineas","3 por etapa"),("Idiomas","EU + ES + EN"),("Modelo","B euskaldun (Infantil-Primaria)"),("TIC","Proyecto Aukera 1:1"),("Tutorias","Semanales")])
))

# ---------- ETAPAS ----------
STAGES = [
  ("escuela-infantil", "Escuela Infantil", "Escuela Infantil <em>(0–2 anos)</em>: los primeros pasos, con amor y ciencia.",
   "Una escuela donde el juego es trabajo serio. Vinculo afectivo seguro, rutinas previsibles, y el bosque como segunda aula.",
   [("Edades","0, 1 y 2 anos"),("Ratio","1:6 (bebes) — 1:12 (2 anos)"),("Horario","7:30 – 17:00"),("Comedor","Cocina propia, menus adaptados"),("Idiomas","Euskera + Ingles vivencial"),("Hall","Aulas Reggio-inspiradas")],
   [("🧸","Juego simbolico","Materiales abiertos"),("🌳","Bosque-granja","Naturaleza semanal"),("🌞","Horario flexible","Adaptacion por edades"),("🇬🇧","Ingles natural","Routines in English"),("🧑‍🏫","Equipo Nor gara","Educadoras tituladas"),("🍼","Lactancia","Sala habilitada")]),
  ("infantil", "Educacion Infantil", "Educacion Infantil <em>(3–5 anos)</em>: aprender <em>haciendo</em>, crecer <em>sintiendo</em>.",
   "Aprendizaje basado en proyectos, matematicas manipulativas, arte, psicomotricidad, mindfulness y rutinas de pensamiento.",
   [("Edades","3, 4 y 5 anos"),("Modelo linguistico","B (Euskera + Ingles)"),("Lineas","3 por nivel"),("Bosque escuela","Semanalmente"),("Huerto escolar","Ciclo completo"),("Ratio","1:20")],
   [("🎨","Arte","Creatividad libre"),("🧘","Mindfulness","Atencion plena"),("🔢","Mates manipulativas","Numicon, regletas"),("📖","Lecto-escritura","Irakurri eta ikasi"),("🎵","Musica","Expresion rimica"),("🧠","Rutinas de pensamiento","Visible Thinking")]),
  ("primaria", "Educacion Primaria", "Educacion Primaria <em>(6–11 anos)</em>: curiosidad estructurada y habitos que duran.",
   "ABP, aprendizaje cooperativo, English club, club de lectura, patio educativo, piscina y patinaje integrados en el horario lectivo.",
   [("Cursos","De 1ro a 6to"),("Lineas","3 por nivel"),("Idiomas","EUS/ES/EN · Oral Assistant nativo"),("Piscina","Instalacion propia"),("Chromebook","Desde 5o"),("Ratio","1:25")],
   [("🏊","Piscina","Horario lectivo"),("🛼","Patinaje","Psicomotricidad"),("🗣","Oral Assistant","Nativo semanal"),("📖","Club de lectura","Biblioteca activa"),("🎭","Antzerkigintza","Teatro en euskera"),("🤝","Ap. cooperativo","Kagan structures")]),
  ("secundaria", "Educacion Secundaria", "ESO / DBH <em>(12–15 anos)</em>: acompanar sin renunciar a <em>la exigencia</em>.",
   "Plan de accion tutorial, proyecto digital Aukera (Chromebook 1:1), orientacion academica real y profesional, pastoral juvenil viva.",
   [("Cursos","De 1 a 4 ESO"),("Chromebook","1:1 — proyecto Aukera"),("Idiomas","B2 Ingles / EGA Euskera"),("Orientacion","Psicopedagoga + tutorias"),("Intercambios","UK y Francia"),("Extraescolares","Edukabilbao")],
   [("💻","Proyecto Aukera","Chromebook 1:1"),("🧭","Orientacion","Tutorias + tests"),("🌍","Intercambios","UK / Francia"),("🧪","Laboratorios","Fisica, Quimica, Bio"),("🏀","Deportes","Baloncesto, futbol"),("✝","Pastoral","Campamentos y retiros")]),
  ("bachillerato", "Bachillerato", "Bachillerato <em>(16–17 anos)</em>: pasion por aprender, preparacion real para la EvAU.",
   "Dos modalidades: Cientifico-Tecnico (Modelo A) y Humanidades-Sociales (Modelos A y B). Preparacion de certificados B2 y C1 en euskera e ingles.",
   [("Modalidades","Cientifico-Tecnico · Humanidades"),("Modelos","A (ES) y B (EU)"),("Idiomas","B2/C1 EN · C1 EU"),("EvAU","Preparacion intensiva"),("Olimpiadas","Mat, Fis, Bio"),("Orient. univ.","UPV, Deusto, privadas")],
   [("🔬","Cientifico-Tecnico","Biol-Geol, Tec-Industrial"),("📚","Humanidades","Literatura, Historia"),("🗣","Ingles","First & Advanced"),("🌐","Intercambios","Erasmus+"),("🎓","Orient. univ.","Charlas, tests"),("🏅","Olimpiadas","Cientificas")]),
]

for slug, eyebrow, h1, lead, side_items, pillars in STAGES:
    pillars_html = "".join(f'<a href="#" class="fp-card"><div class="ico">{i}</div><h4>{t}</h4><p>{d}</p></a>' for i,t,d in pillars)
    body = page_header(eyebrow, h1, lead,
        f'<a href="index.html">Inicio</a> / <span>{eyebrow}</span>') + f"""
<section class="block">
  <div class="container two-col">
    <div class="prose">
      <h2>Metodologia</h2>
      <p>{lead}</p>
      <div class="fp-grid" style="grid-template-columns:repeat(3,1fr);margin:30px 0 10px;">{pillars_html}</div>
      <h2>Como acompanamos</h2>
      <p>Tutorias semanales, comunicacion directa con familias via plataforma Educamos, orientacion personalizada y vinculo estrecho entre etapas para que ningun alumno o alumna se pierda en el transito.</p>
    </div>
    <aside class="side-card">
      <h4>{eyebrow}</h4>
      {chr(10).join(f'<div class="item"><strong>{k}</strong> {v}</div>' for k,v in side_items)}
      <div class="item" style="border:none;padding-top:18px;">
        <a href="contacto.html#info" class="btn btn-primary" style="width:100%;justify-content:center;">Pedir informacion</a>
      </div>
    </aside>
  </div>
</section>"""
    PAGES.append((slug, eyebrow, lead, body))

# ---------- FP — LANDINGS + FICHAS ----------

# FP BASICA landing
PAGES.append(("fp-basica", "FP Basica",
  "FP Basica en Salesianos Deusto: itinerarios de Fabricacion de elementos metalicos y Servicios comerciales.",
  landing_section(
    "FP Basica", "FP Basica: una <em>segunda oportunidad</em> que abre futuro.",
    "Ciclos profesionales de 2 cursos para alumnado de 15-17 anos. Titulo profesional basico y acceso directo a Grado Medio.",
    '<a href="index.html">Inicio</a> / <span>FP Basica</span>',
    "<p>Diseñados para alumnado con perfil practico, acompañamos de forma muy personalizada para que cada joven descubra su vocacion y alcance la titulacion.</p>",
    [
      ("fb-metalicos.html","🔩","Fab. elementos metalicos","2 cursos · Titulo profesional basico"),
      ("servicios-comerciales.html","🛒","Servicios comerciales","2 cursos · Titulo profesional basico"),
    ], cards_cols=2)
))

# FP BASICA fichas
PAGES.append(("fb-metalicos", "Fabricacion de elementos metalicos",
  "FP Basica en Fabricacion de elementos metalicos en Salesianos Deusto.",
  ficha_ciclo("fb-metalicos", "FP Basica — Fab. elementos metalicos",
    "Fabricacion de elementos <em>metalicos</em>.",
    "Forma a profesionales capaces de realizar operaciones basicas de mecanizado y soldadura en taller.",
    '<a href="index.html">Inicio</a> / <a href="fp-basica.html">FP Basica</a> / <span>Fab. elementos metalicos</span>',
    [("Duracion","2.000 h"),("Cursos","2"),("Titulacion","Profesional basico"),("Nivel","Basico")],
    ["Operaciones basicas de fabricacion","Soldadura y corte","Mecanizado por arranque de viruta","Montaje","Comunicacion y sociedad","Ciencias aplicadas","Formacion en centros de trabajo (FCT)"],
    ["Ayudante de fresador, tornero","Operario en lineas de montaje","Auxiliar de soldadura","Ayudante de mantenimiento industrial"],
    ["15-17 anos, con la ESO no finalizada","Propuesta del equipo docente","Con consentimiento de la familia"],
    "Presencial · 30 horas semanales · FCT en empresa al final del 2o curso.")
))

PAGES.append(("servicios-comerciales", "Servicios comerciales",
  "FP Basica en Servicios comerciales en Salesianos Deusto.",
  ficha_ciclo("servicios-comerciales", "FP Basica — Servicios comerciales",
    "Servicios <em>comerciales</em>.",
    "Forma a profesionales capaces de atender al cliente, gestionar el almacen y realizar tareas administrativas basicas.",
    '<a href="index.html">Inicio</a> / <a href="fp-basica.html">FP Basica</a> / <span>Servicios comerciales</span>',
    [("Duracion","2.000 h"),("Cursos","2"),("Titulacion","Profesional basico"),("Nivel","Basico")],
    ["Atencion al cliente","Tecnicas basicas de merchandising","Preparacion de pedidos y venta","Tratamiento informatico de datos","Aplicaciones basicas de ofimatica","Comunicacion y sociedad","FCT en comercios"],
    ["Dependiente/a","Reponedor/a","Auxiliar de almacen","Cajero/a","Auxiliar administrativo"],
    ["15-17 anos, ESO no finalizada","Propuesta equipo docente","Consentimiento familiar"],
    "Presencial · horario de mañana · 3 meses de FCT en empresa.")
))

# GRADO MEDIO landing
PAGES.append(("grado-medio", "Grado Medio",
  "Grado Medio en Salesianos Deusto: Mecanizado e Instalaciones electricas y automaticas.",
  landing_section(
    "Grado Medio", "Grado Medio: <em>la puerta</em> a la profesion.",
    "Ciclos de 2.000 horas. Titulo de Tecnico. Acceso a Grado Superior o al mercado laboral de inmediato.",
    '<a href="index.html">Inicio</a> / <span>Grado Medio</span>',
    "<p>Ambos ciclos incluyen 400 horas de prácticas (FCT) en empresa y la opcion de realizar parte en UE via Erasmus+.</p>",
    [
      ("mecanizado.html","⚙","Mecanizado","Tecnico · 2 cursos · 2.000 h"),
      ("instalaciones-electricas.html","⚡","Instalaciones electricas y automaticas","Tecnico · 2 cursos · 2.000 h"),
    ], cards_cols=2)
))

PAGES.append(("mecanizado", "Mecanizado",
  "Grado Medio en Mecanizado en Salesianos Deusto.",
  ficha_ciclo("mecanizado", "Grado Medio — Mecanizado",
    "<em>Mecanizado</em>.",
    "Forma tecnicos capaces de ejecutar procesos de mecanizado por arranque de viruta, conformado y corte en maquinas convencionales y CNC.",
    '<a href="index.html">Inicio</a> / <a href="grado-medio.html">Grado Medio</a> / <span>Mecanizado</span>',
    [("Duracion","2.000 h"),("Cursos","2"),("Nivel","Grado Medio"),("Titulacion","Tecnico")],
    ["Procesos de mecanizado","Mecanizado por arranque de viruta","Mecanizado por control numerico","Sistemas automatizados","Interpretacion grafica","Metrologia y ensayos","Fabricacion por abrasion, electroerosion, corte y conformado","FCT"],
    ["Ajustador operario de maquinas herramientas","Operador de maquinas CNC","Pulidor, afilador, rectificador","Preparador/programador de maquinas CNC"],
    ["Titulo de ESO","Prueba de acceso (19 anos)","FP Basica relacionada"],
    "Presencial · taller propio con 8 CNC + fresadoras y tornos convencionales. FCT 400h.")
))

PAGES.append(("instalaciones-electricas", "Instalaciones electricas y automaticas",
  "Grado Medio en Instalaciones electricas y automaticas en Salesianos Deusto.",
  ficha_ciclo("instalaciones-electricas", "Grado Medio — Instalaciones electricas y automaticas",
    "Instalaciones electricas y <em>automaticas</em>.",
    "Forma tecnicos capaces de montar y mantener infraestructuras de telecomunicacion, instalaciones electricas y sistemas automatizados.",
    '<a href="index.html">Inicio</a> / <a href="grado-medio.html">Grado Medio</a> / <span>Instalaciones electricas y automaticas</span>',
    [("Duracion","2.000 h"),("Cursos","2"),("Nivel","Grado Medio"),("Titulacion","Tecnico")],
    ["Automatismos industriales","Electronica","Electrotecnia","Instalaciones electricas interiores","Instalaciones de distribucion","Infraestructuras comunes de telecomunicacion","Maquinas electricas","Instalaciones domoticas","FCT"],
    ["Instalador-mantenedor electricista","Electricista de construccion","Montador de instalaciones electricas","Instalador de antenas y domotica"],
    ["Titulo de ESO","Prueba de acceso (19 anos)","FP Basica relacionada"],
    "Presencial · laboratorios de domotica y PLC. FCT 400h, posibilidad Erasmus+.")
))

# GRADO SUPERIOR landing
PAGES.append(("grado-superior", "Grado Superior",
  "Grado Superior en Salesianos Deusto: 6 ciclos de Fabricacion Mecanica, Electronica y Robotica.",
  landing_section(
    "Grado Superior", "Grado Superior: <em>especialistas</em> para la industria 4.0.",
    "Seis ciclos superiores de 2.000 horas. Titulo de Tecnico Superior. Acceso directo a la Universidad y al empleo cualificado.",
    '<a href="index.html">Inicio</a> / <span>Grado Superior</span>',
    "<p>Programas en contacto directo con empresas del cluster industrial vasco — ingenieria, automocion, energia, aeronautica. 92% de insercion laboral.</p>",
    [
      ("diseno-fm.html","📐","Diseno en Fabricacion Mecanica","Tecnico Superior · 2.000 h"),
      ("programacion-produccion-fm.html","🏭","Programacion Produccion F.M.","Tecnico Superior · 2.000 h"),
      ("sistemas-electronicos.html","💡","Sistemas Electronicos y Automaticos","Tecnico Superior · 2.000 h"),
      ("automatizacion-robotica.html","🤖","Automatizacion y Robotica Industrial","Tecnico Superior · 2.000 h"),
      ("mantenimiento-electronico.html","🛠","Mantenimiento Electronico","Tecnico Superior · 2.000 h"),
      ("mecatronica.html","⚡","Mecatronica Industrial","Tecnico Superior · 2.000 h"),
    ], cards_cols=3)
))

# GRADO SUPERIOR fichas (6)
gs_ciclos = [
  ("diseno-fm", "Diseno en Fabricacion Mecanica", "Diseno en <em>Fabricacion Mecanica</em>.",
    "Forma tecnicos superiores capaces de disenar productos y utiles mecanicos con CAD 3D y generar la documentacion tecnica para su fabricacion.",
    ["Representacion grafica en F.M.","Diseno de productos mecanicos","Diseno de utiles de procesado","Automatizacion de la fabricacion","Tecnicas de fabricacion mecanica","Materiales","Proyecto de diseno","Gestion de la calidad","FCT"],
    ["Delineante proyectista mecanico","Disenador de productos mecanicos","Tecnico CAD/CAM","Tecnico en desarrollo de utiles"]),
  ("programacion-produccion-fm", "Programacion de la Produccion en F.M.", "Programacion de la <em>Produccion</em> en F.M.",
    "Forma tecnicos capaces de programar maquinaria CNC y gestionar la produccion en empresas industriales.",
    ["Interpretacion grafica","Definicion de procesos de mecanizado","Ejecucion de procesos de fabricacion","Fabricacion asistida por ordenador (CAM)","Gestion de la calidad","Programacion de sistemas automaticos","Proyecto en F.M.","FCT"],
    ["Programador CNC","Tecnico en organizacion de taller","Encargado de linea de produccion","Tecnico de control de calidad"]),
  ("sistemas-electronicos", "Sistemas Electronicos y Automaticos", "Sistemas <em>Electronicos</em> y Automaticos.",
    "Forma tecnicos capaces de desarrollar proyectos de equipos y sistemas electronicos, telecomunicaciones y automatica.",
    ["Sistemas electronicos de potencia","Sistemas digitales","Circuitos electronicos analogicos","Sistemas de radiocomunicaciones","Redes electricas","Tecnicas y procesos en instalaciones","Proyecto","FCT"],
    ["Tecnico en instalaciones de telecomunicaciones","Tecnico en sistemas electronicos industriales","Proyectista electronico","Tecnico de mantenimiento"]),
  ("automatizacion-robotica", "Automatizacion y Robotica Industrial", "Automatizacion y <em>Robotica</em> Industrial.",
    "El ciclo mas demandado por la industria vasca. Forma tecnicos en sistemas automatizados y robotizados de produccion.",
    ["Sistemas electricos, neumaticos e hidraulicos","Sistemas secuenciales programables","Sistemas de medida y regulacion","Sistemas de potencia","Documentacion tecnica","Robotica industrial","Comunicaciones industriales","Integracion de sistemas","Proyecto","FCT"],
    ["Tecnico en diseno de sistemas de automatizacion","Programador-controlador de robots industriales","Jefe de equipo de montaje electrico","Tecnico en mantenimiento de sistemas de automatizacion"]),
  ("mantenimiento-electronico", "Mantenimiento Electronico", "<em>Mantenimiento</em> Electronico.",
    "Forma tecnicos capaces de diagnosticar y reparar equipamiento electronico industrial, profesional y de consumo.",
    ["Circuitos electronicos analogicos","Mantenimiento de equipos de radiocomunicaciones","Mantenimiento de equipos de voz y datos","Equipos de audio y video","Mantenimiento de electronica industrial","Infraestructuras de telecomunicaciones","Gestion del mantenimiento","Proyecto","FCT"],
    ["Tecnico de reparacion y mantenimiento","Jefe de equipo","Tecnico en laboratorio electronico","Representante tecnico comercial"]),
  ("mecatronica", "Mecatronica Industrial", "<em>Mecatronica</em> Industrial.",
    "Forma tecnicos en la interseccion entre mecanica, electronica, automatica e informatica. Perfil muy demandado.",
    ["Sistemas mecanicos","Sistemas hidraulicos y neumaticos","Sistemas electricos y electronicos","Configuracion de sistemas mecatronicos","Procesos de fabricacion","Representacion grafica","Procesos y gestion de mantenimiento","Integracion de sistemas","Simulacion","Proyecto","FCT"],
    ["Jefe de equipo de mantenimiento","Tecnico electromecanico","Tecnico en automatizacion","Tecnico de puesta en marcha de lineas"]),
]

for slug, eb, h1, lead, mods, sal in gs_ciclos:
    PAGES.append((slug, f"Grado Superior — {eb}",
      f"Grado Superior en {eb} en Salesianos Deusto.",
      ficha_ciclo(slug, f"Grado Superior — {eb}", h1, lead,
        f'<a href="index.html">Inicio</a> / <a href="grado-superior.html">Grado Superior</a> / <span>{eb}</span>',
        [("Duracion","2.000 h"),("Cursos","2"),("Nivel","Grado Superior"),("Titulacion","Tecnico Superior")],
        mods, sal,
        ["Titulo de Bachillerato","Titulo Tecnico (Grado Medio)","Prueba de acceso (20 anos)"],
        "Presencial · laboratorios y talleres equipados con tecnologia industrial real. FCT 400h, posibilidad Erasmus+.")
    ))

# GRADO C landing + fichas
PAGES.append(("grado-c", "Grado C",
  "Grado C en Salesianos Deusto: Mantenimiento de Sistemas Mecanicos y de Automatismos Electrico-Electronicos.",
  landing_section(
    "Grado C", "Grado C: <em>mantenimiento</em> industrial avanzado.",
    "Formacion profesional especializada en mantenimiento. Perfil clave en industria 4.0, automocion y plantas de proceso.",
    '<a href="index.html">Inicio</a> / <span>Grado C</span>',
    "<p>El Grado C es una titulacion de especializacion profesional tras un Grado Superior. Duracion aproximada de un curso.</p>",
    [
      ("mantenimiento-sistemas-mecanicos.html","🔧","Mantenimiento Sistemas Mecanicos","Especialista · 1 curso"),
      ("mantenimiento-automatismos.html","⚙","Mant. Automatismos Electrico-Electronicos","Especialista · 1 curso"),
    ], cards_cols=2)
))

PAGES.append(("mantenimiento-sistemas-mecanicos", "Mantenimiento de Sistemas Mecanicos",
  "Grado C en Mantenimiento de Sistemas Mecanicos en Salesianos Deusto.",
  ficha_ciclo("mantenimiento-sistemas-mecanicos", "Grado C — Mantenimiento de Sistemas Mecanicos",
    "Mantenimiento de <em>Sistemas Mecanicos</em>.",
    "Especialista en planificacion y ejecucion del mantenimiento predictivo, preventivo y correctivo de maquinaria industrial.",
    '<a href="index.html">Inicio</a> / <a href="grado-c.html">Grado C</a> / <span>Mant. Sistemas Mecanicos</span>',
    [("Duracion","600 h"),("Cursos","1"),("Nivel","Especialista"),("Titulacion","Certificado de Especializacion")],
    ["Tecnicas predictivas","Diagnostico vibracional","Termografia","Tribologia y lubricacion","Analisis de fallos","Planificacion de mantenimiento","FCT en planta industrial"],
    ["Tecnico de mantenimiento predictivo","Responsable de rutas de lubricacion","Inspector mecanico","Jefe de mantenimiento"],
    ["Tecnico Superior en rama mecanica","Experiencia profesional acreditada"],
    "Presencial · intensivo. Laboratorio de vibraciones y termografia.")
))

PAGES.append(("mantenimiento-automatismos", "Mantenimiento de Automatismos Electrico-Electronicos",
  "Grado C en Mantenimiento de Automatismos Electrico-Electronicos en Salesianos Deusto.",
  ficha_ciclo("mantenimiento-automatismos", "Grado C — Mant. de Automatismos E-E",
    "Mantenimiento de <em>Automatismos</em> Electrico-Electronicos.",
    "Especialista en diagnostico y reparacion de sistemas electricos y electronicos industriales de alta complejidad.",
    '<a href="index.html">Inicio</a> / <a href="grado-c.html">Grado C</a> / <span>Mant. Automatismos E-E</span>',
    [("Duracion","600 h"),("Cursos","1"),("Nivel","Especialista"),("Titulacion","Certificado de Especializacion")],
    ["Sistemas de control industrial","Redes de comunicacion industrial (Profinet, EtherCAT)","Instrumentacion de proceso","Electronica de potencia","Variadores y servos","Planificacion de mantenimiento","FCT"],
    ["Tecnico de mantenimiento electronico industrial","Responsable de automatizaciones","Jefe de equipo de mantenimiento","Integrador de sistemas"],
    ["Tecnico Superior en rama electronica/electrica","Experiencia profesional acreditada"],
    "Presencial · aulas con PLCs Siemens, Allen-Bradley y Beckhoff.")
))

# GRADO DUAL ROBOTICA
PAGES.append(("grado-dual-robotica", "Grado Dual en Ingenieria Robotica",
  "Grado Dual en Ingenieria Robotica: titulo universitario + FP en alternancia dual remunerada.",
  page_header("Grado Dual Robotica",
    "Grado Dual en <em>Ingenieria Robotica</em>.",
    "Programa pionero en Euskadi que combina el Grado Superior en Automatizacion y Robotica Industrial con un titulo universitario, alternando aula y empresa en regimen dual remunerado.",
    '<a href="index.html">Inicio</a> / <span>Grado Dual Robotica</span>') + """
<section class="block">
  <div class="container">
    <div class="ficha-meta" style="grid-template-columns:repeat(4,1fr);">
      <div class="m"><strong>4</strong><span>Años</span></div>
      <div class="m"><strong>50%</strong><span>Tiempo en empresa</span></div>
      <div class="m"><strong>€€</strong><span>Remuneracion dual</span></div>
      <div class="m"><strong>2</strong><span>Titulaciones</span></div>
    </div>
    <div class="two-col" style="margin-top:20px;">
      <div class="prose">
        <h2>Que conseguiras</h2>
        <ul>
          <li><strong>Titulo universitario</strong> en Ingenieria en colaboracion con la universidad.</li>
          <li><strong>Titulo de Tecnico Superior</strong> en Automatizacion y Robotica Industrial.</li>
          <li><strong>Experiencia profesional real</strong> de 2 anos en empresa.</li>
          <li><strong>Remuneracion</strong> durante toda la etapa dual.</li>
          <li>Certificaciones industriales (Siemens, Fanuc, ABB).</li>
        </ul>
        <h2>Plan de estudios</h2>
        <p>Los dos primeros anos se combina el Grado Superior con asignaturas universitarias de fundamentos (matematicas, fisica, programacion, mecanica). Los dos ultimos anos, en alternancia dual, se profundiza en robotica, control, vision artificial, IA industrial y proyecto fin de grado.</p>
        <h2>Empresas colaboradoras</h2>
        <p>Ingeteam, Grupo ULMA, Sener, Fagor Automation, Gestamp, Mondragon Corporation, CAF, Tecnalia. Mas de 40 ingenierias y empresas robotizadoras vascas participan en el programa.</p>
        <h2>Salidas profesionales</h2>
        <ul>
          <li>Ingeniero/a de automatizacion y robotica</li>
          <li>Integrador/a de sistemas roboticos</li>
          <li>Project manager industrial</li>
          <li>Consultor/a en transformacion digital</li>
          <li>Investigador/a en tecnologia industrial</li>
        </ul>
      </div>
      <aside class="side-card">
        <h4>Grado Dual Robotica</h4>
        <div class="item"><strong>Duracion</strong> 4 anos</div>
        <div class="item"><strong>Regimen</strong> Dual (aula + empresa)</div>
        <div class="item"><strong>Remuneracion</strong> Si, desde ano 3</div>
        <div class="item"><strong>Acceso</strong> Bachillerato + prueba</div>
        <div class="item"><strong>Plazas</strong> Limitadas · 25/curso</div>
        <div class="item"><strong>Convenio</strong> SDB + UPV/Deusto</div>
        <div class="item" style="border:none;padding-top:18px;">
          <a href="contacto.html#info" class="btn btn-primary" style="width:100%;justify-content:center;">Solicitar informacion</a>
          <a href="secretaria-informacion.html" class="btn btn-ghost" style="width:100%;justify-content:center;margin-top:10px;">Como matricularme</a>
        </div>
      </aside>
    </div>
  </div>
</section>"""
))

# ---------- CURSOS ----------
CURSOS = [
  ("curso-diseno","🎨","Diseno","Herramientas profesionales de diseno grafico y digital.",
    ["Adobe Illustrator, Photoshop e InDesign","Diseno para redes sociales","Identidad visual","Branding","Packaging","Portfolio profesional"]),
  ("curso-fm","⚙","Fabricacion Mecanica","Tecnologias de fabricacion mecanica y CNC.",
    ["Interpretacion de planos","Programacion CNC (Fanuc, Siemens, Heidenhain)","Metrologia","Mecanizado de precision","Procesos de soldadura","CAD/CAM"]),
  ("curso-electricidad","⚡","Electricidad","Instalaciones, domotica y automatismos.",
    ["Instalaciones electricas de baja tension","Certificado instalador REBT","Domotica KNX","Cuadros electricos","Proteccion contra el rayo","Autoconsumo fotovoltaico"]),
  ("curso-renovables","🌱","Energias Renovables","Instalaciones solares, eolica y aerotermia.",
    ["Fotovoltaica conectada a red","Fotovoltaica aislada","Aerotermia y geotermia","Sistemas de almacenamiento","Normativa y subvenciones","Diseno y dimensionamiento"]),
  ("curso-automatizacion","🤖","Automatizacion y montaje","PLC, HMI, variadores y robotica.",
    ["PLC Siemens TIA Portal","PLC Allen-Bradley","HMI y SCADA","Servomotores y variadores","Neumatica e hidraulica","Robotica colaborativa"]),
  ("curso-telecom","📡","Telecomunicaciones","Redes, fibra optica y telefonia IP.",
    ["Redes LAN y WiFi","Fibra optica FTTH","Sistemas de telefonia IP","Cableado estructurado","Seguridad en redes","Certificacion ICT"]),
  ("curso-electronica","💡","Electronica","Diseno y mantenimiento electronico.",
    ["Electronica analogica y digital","Microcontroladores Arduino / STM32","Diseno PCB","Electronica de potencia","Reparacion SMD","IoT industrial"]),
  ("curso-imagen-sonido","🎬","Imagen y Sonido","Produccion audiovisual y streaming.",
    ["Camara y realizacion","Sonido directo","Edicion Premiere / DaVinci","Iluminacion","Streaming multicamara","Postproduccion"]),
  ("curso-idiomas","🌐","Idiomas","Ingles y euskera. Centro examinador Oxford Test.",
    ["Ingles A2, B1, B2, C1","First and Advanced","Oxford Test of English","Euskera EGA y C1","Frances A2-B1","Ingles para empresa"]),
  ("curso-comercio","🛍","Comercio y Marketing","Retail, digital y e-commerce.",
    ["Marketing digital","Gestion de e-commerce","Merchandising","Escaparatismo","Community management","Atencion al cliente"]),
]

PAGES.append(("cursos", "Cursos de formacion",
  "Cursos profesionales abiertos a la comunidad en Salesianos Deusto.",
  landing_section(
    "Cursos", "Cursos de <em>formacion</em> continua.",
    "10 familias profesionales con cursos abiertos — para reciclarte, especializarte o adquirir una titulacion reconocida.",
    '<a href="index.html">Inicio</a> / <span>Cursos</span>',
    "<p>Cursos de formacion profesional para el empleo, bonificables por Fundae, en horario compatible con la vida laboral. Inicio de convocatorias cada trimestre.</p>",
    [(f"{slug}.html",ico,t,sub.split('.')[0]) for slug,ico,t,sub,_ in CURSOS], cards_cols=4)
))

for slug, ico, title, lead, contenidos in CURSOS:
    mods_html = "\n".join(f'<li>{m}</li>' for m in contenidos)
    body = page_header(f"Cursos — {title}",
      f"{title}.",
      lead,
      f'<a href="index.html">Inicio</a> / <a href="cursos.html">Cursos</a> / <span>{title}</span>') + f"""
<section class="block">
  <div class="container two-col">
    <div class="prose">
      <h2>Contenidos</h2>
      <ul>{mods_html}</ul>
      <h2>Metodologia</h2>
      <p>Aprendizaje practico con profesorado experto en activo. Ratios reducidas, evaluacion continua y, cuando aplica, examen de certificacion oficial.</p>
      <h2>Bonificacion</h2>
      <p>La mayoria de nuestros cursos son <strong>bonificables por Fundae</strong> para empresas. Nos encargamos de toda la tramitacion.</p>
    </div>
    <aside class="side-card">
      <h4>{title}</h4>
      <div class="item"><strong>Duracion</strong> 40-200 horas segun curso</div>
      <div class="item"><strong>Horario</strong> Tardes y fines de semana</div>
      <div class="item"><strong>Modalidad</strong> Presencial · semipresencial</div>
      <div class="item"><strong>Titulacion</strong> Certificado del centro u oficial</div>
      <div class="item"><strong>Bonificable</strong> Si · Fundae</div>
      <div class="item" style="border:none;padding-top:18px;">
        <a href="contacto.html#info" class="btn btn-primary" style="width:100%;justify-content:center;">Pedir informacion</a>
      </div>
    </aside>
  </div>
</section>"""
    PAGES.append((slug, f"Cursos — {title}", lead, body))

# ---------- FAMILIAS ----------
PAGES.append(("familias", "Familias",
  "Familias en Salesianos Deusto: AMPA, Escuela de Padres, boletines y talleres culturales gratuitos.",
  landing_section(
    "Familias", "Familias: la <em>primera</em> comunidad educativa.",
    "Sin vosotros no hay colegio. Aqui encontras todo lo que os concierne como familias.",
    '<a href="index.html">Inicio</a> / <span>Familias</span>',
    "<p>La AMPA, la Escuela de Padres, los boletines mensuales y los talleres culturales gratuitos nos mantienen como una unica casa educativa.</p>",
    [
      ("ampa.html","👪","AMPA","Ma Auxiliadora + San Juan Bosco"),
      ("informacion-talleres.html","📰","Informacion / Talleres","Boletines, Escuela de Padres y mas"),
    ], cards_cols=2)
))

PAGES.append(("ampa", "AMPA",
  "AMPA Ma Auxiliadora y San Juan Bosco en Salesianos Deusto.",
  page_header("Familias — AMPA",
    "<em>AMPA</em>: padres y madres haciendo colegio.",
    "Dos asociaciones hermanas — Maria Auxiliadora y San Juan Bosco — que dinamizan la vida de las familias y representan al colectivo ante la direccion.",
    '<a href="index.html">Inicio</a> / <a href="familias.html">Familias</a> / <span>AMPA</span>') +
  two_col(
    """<h2>Que hacemos</h2>
<ul>
<li><strong>Representacion</strong> de las familias ante la direccion y el Consejo Escolar.</li>
<li><strong>Actividades extraescolares</strong> y campamentos urbanos en periodos no lectivos.</li>
<li><strong>Apoyo economico</strong> a familias en situacion vulnerable mediante un fondo de becas.</li>
<li><strong>Fiestas y celebraciones</strong> (Maria Auxiliadora, Don Bosco, San Juan, fin de curso).</li>
<li><strong>Banco de libros</strong> y de ropa deportiva.</li>
<li><strong>Txoko familiar</strong> donde compartir reuniones informales.</li>
</ul>
<h2>Como asociarte</h2>
<p>La cuota anual es simbolica (15 € por familia) y da derecho a participar en todas las actividades de la AMPA y sus servicios.</p>
<h2>Txoko Salesianos Deusto</h2>
<p>Espacio de encuentro para familias del colegio con agenda mensual de charlas, cine, gastronomia vasca y excursiones.</p>""",
    "AMPA",
    [("Ma Auxiliadora","Infantil + Primaria"),("San Juan Bosco","ESO + Bachillerato + FP"),("Cuota anual","15 €"),("Reuniones","1er jueves de mes"),("Email","ampa@salesianosdeusto.com")])
))

PAGES.append(("informacion-talleres", "Informacion / Talleres",
  "Boletines informativos, Escuela de padres y talleres formativos para familias.",
  page_header("Familias — Informacion / Talleres",
    "<em>Informacion</em> y formacion para familias.",
    "Cada mes: boletines, Escuela de Padres, talleres gratuitos y charlas de especialistas.",
    '<a href="index.html">Inicio</a> / <a href="familias.html">Familias</a> / <span>Informacion / Talleres</span>') + """
<section class="block">
  <div class="container">
    <div class="fp-grid" style="grid-template-columns:repeat(3,1fr);">
      <a href="#" class="fp-card"><div class="ico">📰</div><h4>Boletin Informativo</h4><p>Berri-aldizkaria mensual</p></a>
      <a href="#" class="fp-card"><div class="ico">🎓</div><h4>Escuela de Padres</h4><p>Formacion para familias</p></a>
      <a href="#" class="fp-card"><div class="ico">🎨</div><h4>Talleres culturales</h4><p>Gratuitos para adultos</p></a>
      <a href="#" class="fp-card"><div class="ico">💻</div><h4>Educamos (SM)</h4><p>Plataforma familias</p></a>
      <a href="#" class="fp-card"><div class="ico">🪑</div><h4>Txoko Salesianos</h4><p>Encuentros de familias</p></a>
      <a href="#" class="fp-card"><div class="ico">📆</div><h4>Calendario 25–26</h4><p>Fechas clave</p></a>
      <a href="#" class="fp-card"><div class="ico">🏥</div><h4>Ambiente seguro</h4><p>Proteccion del menor</p></a>
      <a href="#" class="fp-card"><div class="ico">📧</div><h4>Atencion a familias</h4><p>Email y citas</p></a>
      <a href="#" class="fp-card"><div class="ico">👥</div><h4>Escuela abierta</h4><p>Charlas con expertos</p></a>
    </div>
  </div>
</section>"""
))

# ---------- SERVICIOS ----------
PAGES.append(("servicios", "Servicios",
  "Comedor, teatro, biblioteca, deportes y extraescolares en Salesianos Deusto.",
  page_header("Servicios",
    "Una casa con <em>todo lo necesario</em>.",
    "Comedor propio, teatro con 420 localidades, biblioteca con 18.000 volumenes, iglesia parroquial, instalaciones deportivas, extraescolares Edukabilbao y mucho mas.",
    '<a href="index.html">Inicio</a> / <span>Servicios</span>') + """
<section class="block">
  <div class="container">
    <div class="servicios">
      <a href="#" class="servicio"><div class="ico">🍽</div><h4>Comedor</h4><p>Cocina propia · menu adaptado</p></a>
      <a href="#" class="servicio"><div class="ico">🎭</div><h4>Teatro</h4><p>420 localidades</p></a>
      <a href="#" class="servicio"><div class="ico">📚</div><h4>Biblioteca</h4><p>18.000 volumenes</p></a>
      <a href="#" class="servicio"><div class="ico">⛪</div><h4>Iglesia Ma Auxiliadora</h4><p>Parroquia</p></a>
      <a href="#" class="servicio"><div class="ico">🎵</div><h4>Sala audiovision</h4><p>Eventos y cine</p></a>
      <a href="#" class="servicio"><div class="ico">🏃</div><h4>Extraescolares</h4><p>Edukabilbao 25–26</p></a>
      <a href="#" class="servicio"><div class="ico">⚽</div><h4>Futbol</h4><p>CD Salesianos Deusto</p></a>
      <a href="#" class="servicio"><div class="ico">🏀</div><h4>Baloncesto</h4><p>Escuela deportiva</p></a>
      <a href="#" class="servicio"><div class="ico">🏫</div><h4>Club Oldarra</h4><p>Centro juvenil</p></a>
      <a href="#" class="servicio"><div class="ico">🛠</div><h4>TKgune</h4><p>Innovacion FP</p></a>
      <a href="#" class="servicio"><div class="ico">🇬🇧</div><h4>Oxford Test 2026</h4><p>Centro examinador</p></a>
      <a href="#" class="servicio"><div class="ico">🗣</div><h4>Extraesc. Euskera</h4><p>Bachillerato</p></a>
    </div>
  </div>
</section>"""
))

# ---------- SECRETARIA ----------
PAGES.append(("secretaria", "Secretaria",
  "Secretaria de Salesianos Deusto: informacion academica y compra de material escolar.",
  landing_section(
    "Secretaria", "Secretaria: lo <em>practico</em>, sin perder tiempo.",
    "Todo lo que necesitas para matriculacion, certificados, ropa deportiva, licencias digitales y la plataforma Educamos.",
    '<a href="index.html">Inicio</a> / <span>Secretaria</span>',
    "<p>Abierta de lunes a viernes. Tambien puedes gestionar muchos tramites online via Educamos.</p>",
    [
      ("secretaria-informacion.html","ℹ","Informacion","Matriculas, certificados, calendarios"),
      ("secretaria-compra.html","🛒","Compra","Ropa deportiva, Chromebook, licencias"),
    ], cards_cols=2)
))

PAGES.append(("secretaria-informacion", "Secretaria — Informacion",
  "Informacion academica: matriculacion, certificados, calendarios y tramites.",
  page_header("Secretaria — Informacion",
    "<em>Informacion</em> academica y tramites.",
    "Todo lo que necesitas saber para matricular, solicitar certificados o consultar calendarios oficiales.",
    '<a href="index.html">Inicio</a> / <a href="secretaria.html">Secretaria</a> / <span>Informacion</span>') +
  two_col(
    """<h2>Matriculacion</h2>
<p>Los periodos de matricula se abren entre enero y mayo cada curso. Para <strong>alumnado nuevo</strong> conviene contactar con nosotros lo antes posible — las plazas son limitadas.</p>
<h3>Documentacion necesaria</h3>
<ul><li>Fotocopia del DNI del alumno/a y de las familias</li>
<li>Libro de familia</li>
<li>Certificado academico del centro anterior</li>
<li>3 fotografias tamano carnet</li>
<li>Formulario de matriculacion cumplimentado</li></ul>
<h2>Certificados</h2>
<p>Podemos emitir <strong>certificados de escolaridad, de notas, de calificaciones oficiales</strong> y titulos. Plazo de entrega: 5 dias laborables. Tramite gratuito para familias del centro.</p>
<h2>Calendarios</h2>
<p>Consulta el calendario oficial del curso 25-26 por etapa:</p>
<ul><li>Haur Eskola · Infantil · Primaria</li>
<li>Secundaria · Bachillerato</li>
<li>FP (Basica, Medio, Superior, Dual)</li></ul>
<h2>Plataforma Educamos</h2>
<p>Todas las familias tienen acceso a la plataforma <strong>SM Educamos</strong>: boletines, comunicaciones, justificacion de faltas, agenda y biblioteca digital. Apps iOS y Android.</p>
<h2>Inicio de curso 25-26</h2>
<p>Calendario detallado, listas de material y orientacion general para familias del curso entrante.</p>""",
    "Secretaria",
    [("Horario","L-V 8:30-13:00 · 15:00-17:30"),("Telefono","944 47 26 50"),("Email","secretaria@salesianosdeusto.com"),("Tiempo respuesta","24-48 h"),("Certificados","5 dias laborables"),("App","SM Educamos Familias")])
))

PAGES.append(("secretaria-compra", "Secretaria — Compra",
  "Compra online: ropa deportiva, Chromebook, licencias digitales y material del colegio.",
  page_header("Secretaria — Compra",
    "<em>Compras</em> del colegio, online.",
    "Ropa deportiva oficial, Chromebook, licencias de libros digitales y material complementario. Todo centralizado para evitar colas.",
    '<a href="index.html">Inicio</a> / <a href="secretaria.html">Secretaria</a> / <span>Compra</span>') + """
<section class="block">
  <div class="container">
    <div class="fp-grid" style="grid-template-columns:repeat(3,1fr);">
      <a href="#" class="fp-card"><div class="ico">🎽</div><h4>Ropa deportiva</h4><p>Chandal, polo, bolsa</p></a>
      <a href="#" class="fp-card"><div class="ico">💻</div><h4>Chromebook</h4><p>Proyecto Aukera</p></a>
      <a href="#" class="fp-card"><div class="ico">📚</div><h4>Licencias digitales</h4><p>25-26</p></a>
      <a href="#" class="fp-card"><div class="ico">🛍</div><h4>Tienda general</h4><p>Material de aula</p></a>
      <a href="#" class="fp-card"><div class="ico">🎒</div><h4>Kit de inicio</h4><p>Infantil y Primaria</p></a>
      <a href="#" class="fp-card"><div class="ico">📖</div><h4>Banco de libros</h4><p>Via AMPA</p></a>
    </div>
    <div class="prose" style="margin:40px auto 0;max-width:720px;">
      <h2>Como comprar</h2>
      <p>Todas las compras se gestionan a traves de la plataforma del colegio. Cada familia recibe sus credenciales en septiembre y puede hacer pedidos en cualquier momento. Las compras realizadas antes del 31 de julio tienen entrega garantizada antes del inicio de curso.</p>
      <h2>Formas de pago</h2>
      <p>Tarjeta, transferencia o domiciliacion. Posibilidad de fraccionar en hasta 3 plazos sin recargo.</p>
    </div>
  </div>
</section>"""
))

# ---------- CONTACTO ----------
PAGES.append(("contacto", "Contacto",
  "Solicita informacion, contacta con el colegio o reserva una visita.",
  page_header("Contacto",
    "Hablamos <em>cuando quieras</em>.",
    "Resolvemos tus dudas, concertamos una visita o te enviamos informacion personalizada. Estamos en Avda. Lehendakari Agirre 75 (Bilbao).",
    '<a href="index.html">Inicio</a> / <span>Contacto</span>') + """
<section class="block" id="info">
  <div class="container two-col">
    <div>
      <h2 class="h-section" style="font-size:40px;">Solicitar <em>informacion</em></h2>
      <p class="lead" style="margin-top:14px;">Cuentanos que etapa te interesa y te respondemos en menos de 24 h laborables.</p>
      <form class="form" style="margin-top:30px;">
        <div class="row">
          <div class="field"><label>Nombre</label><input type="text" placeholder="Nombre y apellidos"></div>
          <div class="field"><label>Telefono</label><input type="tel" placeholder="+34 ___"></div>
        </div>
        <div class="field"><label>Email</label><input type="email" placeholder="tu@email.com"></div>
        <div class="row">
          <div class="field"><label>Etapa de interes</label>
            <select>
              <option>Escuela Infantil (0-2)</option>
              <option>Educacion Infantil</option>
              <option>Educacion Primaria</option>
              <option>Educacion Secundaria</option>
              <option>Bachillerato</option>
              <option>FP Basica</option>
              <option>Grado Medio</option>
              <option>Grado Superior</option>
              <option>Grado C</option>
              <option>Grado Dual Robotica</option>
              <option>Cursos</option>
            </select>
          </div>
          <div class="field"><label>Curso previsto</label>
            <select><option>2025-2026</option><option>2026-2027</option></select>
          </div>
        </div>
        <div class="field"><label>Mensaje</label><textarea placeholder="Cualquier detalle que quieras contarnos..."></textarea></div>
        <div><button class="btn btn-primary" type="button">Enviar solicitud  →</button></div>
      </form>
    </div>
    <aside class="side-card">
      <h4>Visitanos</h4>
      <div class="item"><strong>Direccion</strong> Avda. Lehendakari Agirre, 75<br>48015 Bilbao</div>
      <div class="item"><strong>Telefono</strong> 944 47 26 50<br>663 00 70 72</div>
      <div class="item"><strong>Email</strong> informacion@salesianosdeusto.com</div>
      <div class="item"><strong>Secretaria</strong> L a V · 8:30 – 13:00 · 15:00 – 17:30</div>
      <div class="item"><strong>Metro</strong> Deusto (L1) · 300 m</div>
      <div class="item" style="border:none;"><strong>Ambiente seguro</strong> Canal confidencial 24/7</div>
    </aside>
  </div>
</section>"""
))

# ============================================================
# BUILD
# ============================================================
count = 0
for slug, title, desc, body in PAGES:
    build_page(slug, title, desc, body)
    count += 1
print(f"OK: generadas {count} paginas.")
