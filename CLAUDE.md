# Mark Travels · landing (index.html)

Sitio de una sola página (HTML/CSS/JS puro, sin frameworks), publicado en GitHub Pages:
https://soyleomunoz.github.io/marktravels/ (aún sin dominio propio). Desarrollado por GestixPro (Leonardo Muñoz).
Responder y comentar en español. Cambios puntuales, con la ubicación exacta, sin reescribir archivos completos.

## Empresa (datos reales, no inventar otros)

- Mark Travels: transporte de pasajeros, encomiendas y traspasos entre locales, transporte de personal, turismo y viajes
  especiales dentro y fuera de Chile. Base de operaciones en Santiago. Vans propias. Software propio de gestión de flota
  y conductores (mencionarlo sin precios ni detalles técnicos).
- Cliente principal: Supermercados Líder (transporte de personas y traspasos, que son encomiendas entre locales).
- Registro Sernatur N° 110049 (siempre destacado). Instagram: https://www.instagram.com/marktravels.cl/
- WhatsApp de cotizaciones y de Marco (postulaciones "Únete al equipo"): variables `WHATSAPP_EMPRESA` y
  `WHATSAPP_MARCO` al inicio del script de index.html (hoy ambas +56 9 3745 9478, el número del afiche de Mendoza).
- Último viaje de turismo: Mendoza, sábado 5 de diciembre (desayuno, Termas de Cacheuta, parrilla libre, chocolatería,
  city tour; $89.000 por persona, abono $19.000). Al publicar un viaje nuevo, actualizar la sección `#turismo`.
- Faltan para la política de privacidad: razón social, RUT, domicilio y correo. No inventarlos.
- No inventar cifras de flota, testimonios, clientes ni certificaciones.

## Diseño

- Colores del logo: rojo #e00013 / #e3141f, verde #00602e, blanco y negro. Modo oscuro por defecto (logo oscuro,
  `img/logo-dark-*`) y modo claro (logo sobre fondo blanco, `img/logo-light-*`), con el botón `#tema`
  (se guarda en localStorage `mt-tema`). Las variables de cada modo están en `[data-theme="dark"]` y `[data-theme="light"]`.
- Modos suaves (pedido de Leonardo, 21 dic 2026): ni muy oscuro ni muy claro. Oscuro en gris carbón (`--bg:#1b1e21`),
  claro en gris cálido (`--bg:#e8e7e1`), sin negro ni blanco puros en fondos ni textos. Al cambiar de modo los colores
  se funden en 0,45 s (clase `cambia-tema`, salvo con reduced-motion). Mantener contraste AA (texto ≥ 4,5:1).
  Las páginas del blog usan los colores del modo oscuro desde `tools/blog.config.json` (`tema`).
- Tipografías alojadas: Archivo (títulos) y Figtree (textos), en assets/fonts. Íconos: sprite de Phosphor Icons (MIT)
  al inicio del body (`<symbol id="i-...">`).
- Hero: igual al logo sin la palabra MARK (pedido de Leonardo, 21 dic 2026). Arriba la cordillera verde con vetas de nieve,
  el arco rojo del sol asomando y las aves (`svg.esc-cordillera`); abajo la carretera negra con bordes y líneas blancas
  (`svg.esc-ruta`). El texto y los botones van alineados a la izquierda, donde en el logo está MARK. Alturas en
  `--cord-h` y `--ruta-h`. La geometría se genera con un script (curva de Bézier); no editar los puntos a mano.
- Montañas (pedido de Leonardo, 21 dic 2026, último ajuste, con imagen del logo): exactamente la cordillera, el sol y los
  2 cóndores del logo, trazados con `tools/trazar_logo.py` (verde #0c502b con su nieve blanca, sol con borde rojo e
  interior blanco). viewBox -130.5 138 1840 264 con `meet`: cordillera centrada con el mismo espacio a cada lado; las laderas de los extremos bajan hasta la misma línea base (y=400), sin corte, y la base termina en línea limpia sin degradado (pedido de Leonardo, 21 dic 2026), cóndores movidos a la izquierda (translate) sobre la montaña derecha: se ve el dibujo completo, sin recortes ni deformación. La cima
  queda siempre bajo el menú (el svg empieza en `--nav-h + 28px`). Montañas iguales en ambos modos; los cóndores son
  negros en modo claro y gris claro en oscuro para que se vean.
  Sin guiones largos (—) en ningún texto.
- Dirección visual (revisión de dic 2026): oscura de agencia con el rojo y verde del logo. Detalle en DESIGN.md.
  - Nav: píldora flotante (`.nav__in`); se vuelve de vidrio al hacer scroll (`.nav.fija`). En 1080px o menos el menú
    es una capa a pantalla completa y la hamburguesa (dos `span.bl`) se transforma en X.
  - Botones: ícono dentro de un círculo a la derecha, `scale(.97)` al presionar; los hover solo con mouse
    (`(hover:hover) and (pointer:fine)`).
  - Sección `.frase` bajo Sernatur: el párrafo con `data-scrub` se parte en palabras y se ilumina con el scroll
    (claves `frase_t` y `frase_label`). Solo con `animation-timeline` y sin reduced-motion.
  - Bento de servicios con `grid-auto-flow:dense` y foco de luz que sigue al mouse (`--mx`/`--my`).
  - Preguntas frecuentes en líneas, con control `.mm` (más que gira a X).
  - Blog: la primera tarjeta va a lo ancho; si al final sobra una tarjeta impar, también va a lo ancho (sin huecos).
  - Entradas `.rv` con desenfoque suave; `prefers-reduced-motion` las deja quietas.
  - index.html se edita directamente (ya no hay piezas aparte).

- Botones flotantes (pedido de Leonardo, 23 dic 2026): en pantallas de 760 px o menos, WhatsApp, "Desarrollado por GestixPro"
  y el botón de subir se ocultan mientras se ve la sección principal (clase `en-hero` en <html>, puesta desde el <head>).
  Aparecen cuando la franja Sernatur pasa el 65 % de la pantalla; se calcula con scroll pasivo + requestAnimationFrame
  (también en pageshow y resize), no con IntersectionObserver, para que Safari de iPhone se comporte igual. En celular
  WhatsApp no lleva animación de entrada (su opacidad animada pisaba el ocultado). En escritorio se ven como siempre.
- Modo claro u oscuro en celular (pedido de Leonardo, 23 dic 2026): además del botón redondo del menú superior, el menú
  abierto lleva `#tema-menu` con texto ("Cambiar a modo claro/oscuro", claves js_theme_*), que llama a `#tema`.

- Modo según el sol (pedido de Leonardo, 24 dic 2026): `TEMA_SOL` en el <head> calcula el amanecer y el atardecer reales de
  Santiago en el navegador (sin API ni ubicación del visitante): claro desde el amanecer, oscuro desde el atardecer, revisado
  cada 30 s y al volver a la pestaña. El botón guarda `mt-tema` = "light@<ms>" o "dark@<ms>", que vale hasta el próximo
  amanecer o atardecer. El clima real fue solo una consulta: no está hecho.

## Idiomas (español, inglés y portugués)

- index.html (español) es la única fuente. Cada texto traducible lleva `data-i="clave"` (o `data-ia="atributo:clave"`)
  y sus traducciones van en el objeto `I18N` del script (claves `js_*` = textos que usa el JavaScript; el español de esas
  claves está en `ES`).
- `python3 tools/generar_idiomas.py` genera en/index.html y pt/index.html (también lo hace la acción
  "Generar idiomas" en cada push que cambie index.html). Nunca editar en/ ni pt/ a mano.
- Al agregar un texto nuevo: ponerle `data-i`, agregar la clave en `I18N.en` y `I18N.pt`, y regenerar.
- Las rutas son relativas; el generador antepone `../` en en/ y pt/ (fuera de los `<script>`). En JS se usa `RAIZ`.
- El blog y la política de privacidad se publican solo en español (en/ y pt/ muestran un aviso).

## Blog (entrada nueva cada lunes)

- Artículos en `const ARTICLES = {...}` de index.html (única fuente de verdad) y su tarjeta en `#blog-grid`
  (la primera tarjeta es la destacada). El modal agrega al final el llamado a WhatsApp y la publicidad de GestixPro.
- Artículo nuevo: agregarlo AL INICIO de ARTICLES y su tarjeta como PRIMER `<article class="blog-card">`, crear la portada
  con `python3 tools/portada.py <slug> "<Categoría>" "<Título>"` (img/blog/<slug>.jpg) y ejecutar
  `python3 tools/blog_estatico.py` (genera blog/<slug>.html, og/blog/<slug>.jpg, sitemap.xml, robots.txt y llms.txt).
  Si Playwright no tiene Chromium, ambos scripts usan el navegador de la variable `CHROME`.
- La entrada semanal la publica una tarea programada; su instrucción está en tools/blog-semanal.md.

## Regla fija: publicidad de GestixPro en el blog (sitio de cliente)

Cada artículo termina con la caja de publicidad de GestixPro (bloque estándar de kenpochile, rubensantosclass y
makeupcolorive): en el modal (función `anuncioGx`, CSS `#gx-anuncio-css`) y en cada blog/<slug>.html
(`publicidad_html` y CSS en `fuentes_html` de tools/blog.config.json). Su WhatsApp es el de GestixPro
(`GX_WHATSAPP` = 56975233425), nunca el de Mark Travels, y sus clics no disparan eventos de medición del cliente.

## Publicidad y medición

`TRACKING` al inicio del script: todos vacíos (no se carga nada ni aparece el aviso de cookies). Con IDs, aparece el aviso
y la política muestra la versión correspondiente.

## Dominio pendiente

Hoy todo apunta a https://soyleomunoz.github.io/marktravels/. Al conectar un dominio: crear CNAME, cambiar las URLs absolutas
del `<head>` de index.html, `SITIO` en tools/generar_idiomas.py y `site` en tools/blog.config.json, las rutas absolutas
`/marktravels/` de 404.html, y regenerar idiomas y blog. IndexNow (workflow indexnow.yml y la clave `<32 hex>.txt` de la raíz)
queda en pausa hasta que exista el CNAME; nunca borrar la clave ni tools/indexnow.py.
