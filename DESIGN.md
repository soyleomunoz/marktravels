# DESIGN.md · Mark Travels

Sistema visual de la landing. Sirve para mantener el mismo estilo al agregar secciones o entradas del blog.

## Atmósfera
Oscura, sobria y con textura de grano fino. Transmite empresa de transporte ordenada: rutas, cordillera y carretera.
Nada de degradados morados ni efectos neón.

## Color
- Fondo oscuro `--bg` (`#1b1e21`), gris carbón suave; superficies `--bg2` y `--bg3` un poco más claras.
- Rojo de marca `#e3141f` (acciones principales, acentos); verde de marca `#00602e` y su versión legible `--green-tx`.
- Un solo acento por bloque: rojo para acciones, verde para Sernatur y datos de confianza.
- Modo claro: mismos tokens sobre gris cálido `#e8e7e1` (nunca blanco puro), con el logo blanco.
- Ningún modo usa negro ni blanco puros; el cambio entre modos se funde en 0,45 s.

## Tipografía
- Títulos: Archivo 800/900, interlineado ajustado y tracking negativo. Máximo 2 a 3 líneas en el hero.
- Textos: Figtree 400 a 600, párrafos de máximo 62 a 65 caracteres, `text-wrap: pretty`.
- Números con cifras tabulares.

## Hero
Composición del logo sin la palabra MARK: cordillera imponente con roca verde en las crestas y nieve blanca continua
(sin polígonos ni triángulos), sol con borde rojo e interior blanco, iguales en ambos modos, arriba; texto a la izquierda
en el lugar de MARK, carretera negra con líneas blancas abajo, curvándose hacia la derecha.

## Componentes
- Nav en píldora flotante; menú móvil a pantalla completa.
- Botones en píldora con ícono dentro de un círculo; `scale(.97)` al presionar.
- Tarjetas con borde fino y anillo doble (`box-shadow` en capas) en lugar de sombras duras.
- Bento de servicios sin huecos (`grid-auto-flow: dense`).
- Preguntas frecuentes en líneas, sin cajas.

## Movimiento
- Curvas: `--ease-out: cubic-bezier(.23,1,.32,1)` y `--ease-io: cubic-bezier(.77,0,.175,1)`.
- Solo `transform`, `opacity` y `filter` suave. Entradas de 0,9 s con escalonado de 80 ms.
- Scroll: frase que se ilumina palabra por palabra y afiche que crece al entrar.
- `prefers-reduced-motion: reduce` apaga movimiento y desenfoque.

## Prohibido
- Inventar cifras, testimonios o clientes.
- Guiones largos en textos, emojis, etiquetas tipo "SECCIÓN 01".
