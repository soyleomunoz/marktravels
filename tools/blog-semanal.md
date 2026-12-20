# Instrucción de la tarea programada "Blog semanal Mark Travels" (cada lunes)

Texto para la tarea programada que crea la entrada nueva del blog cada lunes. Se ejecuta en una sesión nueva cada vez.

---

Publica la entrada semanal del blog de Mark Travels (empresa chilena de transporte y turismo con base en Santiago; sitio
hecho por GestixPro, de Leonardo Muñoz). Todo en español de Chile, tuteando al lector y con la voz de la empresa en
primera persona plural ("en Mark Travels hacemos...").

## 1. Repositorio
- Agrega el repo con add_repo (owner soyleomunoz, repo marktravels, access "push") y clónalo (git clone --depth 1). Rama main.
- Lee CLAUDE.md del repo y sigue sus reglas. Los artículos están en index.html, en `const ARTICLES = {...}`, y sus tarjetas
  en `#blog-grid`. Revisa títulos, categorías y fechas para no repetir tema ni enfoque.

## 2. Tema
- Rota entre los servicios, eligiendo el que lleve más tiempo sin artículo: turismo y destinos desde Santiago (sin inventar
  salidas ni precios), transporte de pasajeros, encomiendas y traspasos entre locales, transporte de personal para empresas,
  viajes especiales dentro y fuera de Chile (eventos, grupos), y la flota de vans propias con el software propio de gestión.
- Busca en la web información vigente y verifícala en fuentes oficiales (Sernatur, ChileAtiende, Pasos Fronterizos, CONASET,
  SAG, Aduanas) cuando hables de requisitos, documentos, licencias o normas. Nunca inventes estadísticas, testimonios,
  clientes, cifras de flota, precios ni próximas salidas. Datos reales que sí puedes usar: Registro Sernatur N° 110049, base en
  Santiago, vans propias, software propio de gestión de flota y conductores, cliente principal Supermercados Líder, y el viaje
  a Mendoza del sábado 5 de diciembre (desayuno, Termas de Cacheuta, parrilla libre, chocolatería y city tour; $89.000 por
  persona con abono de $19.000).

## 3. Artículo
- Útil y concreto: 700 a 1.000 palabras, subtítulos con <h4>, listas cuando ayuden, párrafos cortos. Sin guiones largos (—).
- Cierra invitando a escribir por WhatsApp (el modal y la página ya agregan el botón y la publicidad de GestixPro: no los
  repitas en el texto).
- El campo html es un template literal: no uses backticks ni ${ } dentro del texto.

## 4. Portada
- `python3 tools/portada.py <slug> "<Categoría>" "<Título>"` genera img/blog/<slug>.jpg (1200x630) con la identidad de la marca.
  Si Playwright no tiene Chromium, instala uno (`pip install --break-system-packages playwright` y `python3 -m playwright install chromium`)
  o indica su ruta en la variable CHROME. Revisa la imagen.

## 5. Insertar
- Agrega al INICIO de ARTICLES una clave corta nueva con: slug (minúsculas con guiones, sin tildes), fecha (hoy, AAAA-MM-DD),
  lectura (minutos, palabras/200), cat, cover ('img/blog/<slug>.jpg'), title, resumen (1 o 2 frases, máx. ~200 caracteres) y html.
- Agrega su tarjeta como PRIMER `<article class="blog-card">` de #blog-grid, copiando la estructura de las existentes
  (data-article, aria-label, thumb, meta con categoría y fecha en palabras, h3, resumen y el enlace
  `<a href="blog/<slug>.html" class="blog-link" data-article="<clave>" aria-hidden="true" tabindex="-1">Leer</a>`).
  Ajusta las clases rv d1/d2 para que sigan la secuencia.
- Ejecuta `python3 tools/blog_estatico.py` y `python3 tools/generar_idiomas.py`.

## 6. Verificar
- Con Playwright: en index.html, clic en la tarjeta nueva abre el modal con el artículo, el botón de WhatsApp y la publicidad
  de GestixPro, sin errores de consola; blog/<slug>.html se ve bien en escritorio y móvil (390 px) sin desborde horizontal.
  `xmllint --noout sitemap.xml`. Relee ortografía y datos.

## 7. Publicar
- Commit en main con mensaje "Blog: <título>" y push (git -c push.negotiate=true push origin main). Espera 2 a 4 minutos y
  comprueba con WebFetch que https://soyleomunoz.github.io/marktravels/blog/<slug>.html responde.
- Si algo falla, no publiques a medias: deja el repo sin cambios publicados y avisa a Leonardo qué pasó.

## 8. Aviso final
- Avisa a Leonardo en una línea con el título y el enlace del artículo nuevo.
