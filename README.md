# Python

Ejercicios de programación en Python.

| Carpeta | Tema |
|---------|------|
| [Ejercicio_calculadora](./Ejercicio_calculadora) | Calculadoras y validaciones |   





# Informe de accesibilidad

## 1) Datos y alcance

- **Objetivo:** revisión de accesibilidad de la página original de Viajes Sol según WCAG 2.2 AA.
- **Documento analizado:** `original/index.html`.
- **Alcance:** contenido, estructura, navegación por teclado, formulario, imágenes, tabla, vídeo, cookies, contraste, zoom y reflow.
- **Entorno:** Windows, navegador Chrome/Chromium con DevTools (pruebas manuales de teclado, zoom y emulación móvil del autor); pruebas automatizadas con Chromium. Lector de pantalla: [PENDIENTE: indica si usaste NVDA y su versión].
- **Fuera de alcance:** existencia de las páginas enlazadas (`excursiones.html`, `contacto.html`, `toledo.html`, `quijote.html`, `cuenca.html` no existen en el proyecto) y análisis de servicios externos. La reauditoría de `corregido/index.html` se recoge en el apartado 8. El original no se ha modificado.

**Nota sobre asistencia de IA:** se usó IA (Claude y GitHub Copilot) para analizar el código, ejecutar pruebas automatizadas (Chromium con Playwright, axe-core 4.14.1 y Lighthouse 13.8.0, simulación de Tab y cálculo de contraste con la fórmula WCAG), proponer correcciones y redactar el informe. Las observaciones de teclado, zoom, móvil y vídeo proceden de mis propias pruebas en el navegador. Los resultados de la IA se contrastaron con ellas y con el código. Los resultados del lector de pantalla indicados en L1–L9 proceden del árbol de accesibilidad de Chromium; [PENDIENTE: confirmar con NVDA y ajustar si difiere].

## 2) Resumen ejecutivo

La página original presenta barreras que impiden una navegación fiable por teclado y lectura estructurada. El control «Reservar» no funciona con teclado y el recorrido comienza en un elemento que no sigue el orden visual. Los campos carecen de etiquetas persistentes y el formulario no identifica ni anuncia los errores correctamente. Además, el banner de cookies tapa parte de la pantalla y no puede cerrarse con Tab. El desplazamiento horizontal aparece al reducir la ventana o aumentar el zoom, y los objetivos táctiles son demasiado pequeños. La cabecera usa niveles de encabezado incorrectos y la tabla no tiene encabezados semánticos. Estas condiciones afectan especialmente a personas usuarias de teclado, lectores de pantalla y baja visión. Las 18 incidencias se han corregido en `corregido/index.html`: Lighthouse pasa de 37 a 100, axe de 12 reglas falladas a 0 y las tareas de teclado de 1 de 7 a 7 de 7 (apartado 8).

## 3) Metodología y herramientas

La revisión incluye comprobaciones de teclado, lector de pantalla (árbol de accesibilidad), zoom y reflow. Herramientas usadas: DevTools de Chrome (inspección, emulación móvil y zoom), Lighthouse 13.8.0, axe-core 4.14.1, árbol de accesibilidad de Chromium, simulación de teclado con Playwright y cálculo de contraste con la fórmula de luminancia relativa de WCAG.

**Fase 1 — Observación a 320 px (equivale a 400 % de zoom):** en el original aparece desplazamiento horizontal (la página mide 420 px) causado por el `<video width="400">`; la cabecera se parte en varias líneas y el contenido queda apretado. A 200 % (640 px) no hay desplazamiento. En el corregido no hay desplazamiento horizontal a 320, 640 ni 1280 px.

### Registro de tareas de teclado

| ID | Tarea | Original | Corregido |
|---|---|---|---|
| T1 | Llegar a «Contacto» y activarlo | **No.** Inicio, Excursiones y Contacto son `<span onclick>`: no reciben foco. | **Sí.** Son enlaces dentro de `<nav>`; se alcanzan con Tab y se activan con Enter. |
| T2 | Usar el buscador (lupa) | **No.** La lupa es un `<img onclick>` y no recibe foco. | **Sí.** Es un `<button aria-label="Buscar">` alcanzable y operable con Enter/Espacio. |
| T3 | Abrir «Ruta del Quijote» | **Sí.** El enlace «Leer más» se alcanza y se activa con Enter (la página enlazada no existe en el proyecto: no es un fallo de accesibilidad). | **Sí.** El enlace «Leer más sobre Ruta del Quijote» se alcanza y se activa con Enter. |
| T4 | Rellenar el formulario | **Con dificultad.** Se escribe y se elige excursión con flechas, pero sin etiquetas visibles persistentes y con orden de foco alterado. | **Sí.** Orden lógico nombre, email, fecha, excursión; etiquetas visibles y foco visible. |
| T5 | Enviar la reserva | **No.** «Reservar» es un `<div>`: Enter y Espacio no hacen nada. Solo funciona con ratón. | **Sí.** `<button type="submit">`: Enter y Espacio validan y muestran «Reserva enviada». |
| T6 | Aceptar o cerrar cookies | **No.** «Aceptar» es un `<span onclick>` y no recibe foco; el banner sigue visible. | **Sí.** Botón alcanzable; Enter cierra el banner y mueve el foco al contenido principal. |
| T7 | Llegar al enlace del pie | **Con dificultad.** «Aviso legal» y los iconos se alcanzan, pero quedan bajo el banner y sin foco visible. | **Sí.** Se alcanzan con foco visible y nada los tapa. |

Tareas conseguidas sin dificultad: **1 de 7** en el original; **7 de 7** en el corregido. En el original el foco no es visible en ninguna de las 11 paradas de Tab y no hay forma de saltar el menú.

### Registro de tareas con lector de pantalla

Lo que se expone al lector según el árbol de accesibilidad de Chromium. [PENDIENTE: contrastar con lo que dice NVDA y ajustar si difiere.]

| ID | Tarea | Original | Corregido |
|---|---|---|---|
| L1 | Idioma y título | `lang` vacío; título «Document». | `lang="es"`; título «Viajes Sol: excursiones por Castilla-La Mancha». |
| L2 | Encabezados | h4, h3, h5, h5, h5, h3, h3; sin h1 y con niveles saltados. | Un h1, h2 por sección y h3 en las tarjetas, sin saltos. |
| L3 | Regiones | Ninguna (sin banner, navegación, main ni contentinfo). | banner, navegación «Menú principal», main, contentinfo y región «Aviso de cookies»; enlace «Saltar al contenido». |
| L4 | Enlaces | «Haz clic aquí», «Leer más» ×2 y 2 enlaces sin nombre (iconos); el menú no son enlaces. | Todos con nombre descriptivo: «Leer más sobre Toledo monumental», «Instagram (se abre en una pestaña nueva)», etc. |
| L5 | Imágenes y vídeo | Banner sin alt (contiene texto de oferta), alt «imagen1.jpg» y «foto», Quijote sin alt, lupa e iconos sin nombre; vídeo sin alternativa. | Alt descriptivos; iconos decorativos con `alt=""` dentro de controles con nombre; vídeo con controles y descripción textual. |
| L6 | Tabla | 0 `<th>`, sin `<caption>`; estado como «●» sin texto. | `<caption>`, `<th scope>` y texto «Hay plazas» / «Completo». |
| L7 | Campos del formulario | Nombre tomado del placeholder; el `select` sin nombre; ninguno obligatorio. | Etiquetas «Nombre (obligatorio)», «Email (obligatorio)», etc.; `required`; `select` con nombre. |
| L8 | Errores | Solo borde rojo; sin texto, sin `aria-invalid`, sin `role=alert`. | Texto de error por campo enlazado con `aria-describedby`, `aria-invalid`, resumen «Hay N errores» con `role=alert` y foco al primer error. |
| L9 | Resultado del envío | Se escribe en `#msg` sin `role` ni `aria-live`; además aparece «Reserva enviada» con email inválido y campos vacíos. | `#msg` con `role=status` y solo se envía si los campos son válidos. |

Con teclado no se puede enviar la reserva en el original (T5), así que con lector tampoco.

## 4) Tabla resumen

| ID | Problema | Criterio WCAG | Gravedad | Detectado con | Estado final |
|---|---|---|---|---|---|
| INC-01 | «Reservar» es un `<div>` con `onclick` y no se puede activar con teclado | 2.1.1 Keyboard — A; 4.1.2 Name, Role, Value — A | Crítica | Manual y DOM | Corregida: botón nativo, Enter y Espacio |
| INC-02 | El formulario no tiene etiquetas asociadas ni indica correctamente los obligatorios | 1.3.1 Info and Relationships — A; 3.3.2 Labels or Instructions — A; 4.1.2 Name, Role, Value — A | Alta | Automática y manual | Corregida: etiquetas, `required`, `autocomplete` |
| INC-03 | El foco comienza en «Reservar» y el orden positivo rompe la secuencia visual | 2.4.3 Focus Order — A | Alta | Manual (teclado) | Corregida: sin `tabindex`, orden lógico |
| INC-04 | `*:focus { outline: none }` elimina el indicador visible | 2.4.7 Focus Visible — AA | Alta | Manual (teclado) | Corregida: contorno de 3 px en todas las paradas |
| INC-05 | Los elementos del menú son `<span>` y no reciben foco | 2.1.1 Keyboard — A; 4.1.2 Name, Role, Value — A | Alta | Manual y DOM | Corregida: enlaces en `<nav>` |
| INC-06 | «Aceptar» es un `<span>` y no se alcanza con Tab | 2.1.1 Keyboard — A; 4.1.2 Name, Role, Value — A | Alta | Manual y DOM | Corregida: botón alcanzable con Tab |
| INC-07 | El banner fijo de cookies tapa el contenido y el foco puede quedar oculto | 2.4.11 Focus Not Obscured (Minimum) — AA | Alta | Manual (teclado) | Corregida: banner no fijo, no tapa el foco |
| INC-08 | Hay desbordamiento horizontal a 400/500 % y en móvil | 1.4.10 Reflow — AA | Alta | Manual | Corregida: sin scroll horizontal a 320/640/1280 px |
| INC-09 | El vídeo visual no tiene alternativa textual equivalente | 1.2.1 Audio-only and Video-only (Prerecorded) — A | Alta | Manual | Corregida: descripción textual del vídeo |
| INC-10 | Contrastes insuficientes en texto, enlaces, botones, placeholders y pie | 1.4.3 Contrast (Minimum) — AA; 1.4.11 Non-text Contrast — AA | Alta | Automática y cálculo manual | Corregida: 8 pares ≥ AA |
| INC-11 | Sin `lang`, título genérico y viewport que impide escala | 3.1.1 Language of Page — A; 2.4.2 Page Titled — A; 1.4.4 Resize Text — AA | Media | Automática y manual | Corregida: `lang`, título y zoom permitido |
| INC-12 | Jerarquía sin h1 y sin landmarks ni enlace de salto | 2.4.1 Bypass Blocks — A; 1.3.1 Info and Relationships — A | Media | Automática y manual | Corregida: h1, landmarks y enlace de salto |
| INC-13 | Tabla sin caption ni th y estado dependiente del color | 1.3.1 Info and Relationships — A; 1.4.1 Use of Color — A | Media | Automática y manual | Corregida: caption, `th` y texto de estado |
| INC-14 | Imágenes con alt ausente o alternativos incorrectos y iconos sin nombre | 1.1.1 Non-text Content — A | Media | Automática y manual | Corregida: alt útiles y botones con nombre |
| INC-15 | Objetivos táctiles de 16 × 16 px | 2.5.8 Target Size (Minimum) — AA | Media | Manual (medición DOM) | Corregida: controles ≥ 24 px (44 px en botones) |
| INC-16 | Validación incompleta, error solo visual y éxito sin estado anunciado | 1.4.1 Use of Color — A; 3.3.1 Error Identification — A; 4.1.3 Status Messages — AA | Alta | Manual y DOM | Corregida: errores en texto y `role=status` |
| INC-17 | Enlaces con propósito poco claro o sin nombre | 2.4.4 Link Purpose (In Context) — A | Media | Automática y manual | Corregida: enlaces descriptivos |
| INC-18 | El vídeo se reproduce automáticamente y no se puede detener | 2.2.2 Pause, Stop, Hide — A | Alta | Manual | Corregida: sin autoplay y con controles |

**Nota de recomendación (fuera del recuento de incidencias):** avisar en el nombre accesible cuando un enlace abre una pestaña nueva mejora la previsibilidad. No se registra como incumplimiento de 3.2.5, que es un criterio de nivel AAA.

## 5) Fichas

### INC-01 — Reserva inaccesible por teclado

| Campo | Detalle |
|---|---|
| Ubicación | `.boton` «Reservar», líneas 212-213 y función `reservar()` |
| Principio y criterio WCAG | Operable — 2.1.1 Keyboard (A); Robusto — 4.1.2 Name, Role, Value (A) |
| Detectado con | Prueba manual con teclado y inspección DOM |
| Pasos para reproducirlo | Pulsar Tab hasta el documento. Intentar activar «Reservar» con Enter/Espacio. |
| Resultado esperado | «Reservar» debe recibir foco y activarse con Enter/Espacio, enviando o validando el formulario. |
| Resultado obtenido | Con el foco en el `<div>` (primera parada de Tab por `tabindex="5"`), Enter y Espacio no hacen nada y `#msg` queda vacío. Con ratón sí funciona (observado por mí). En el corregido, Enter y Espacio envían el formulario. |
| A quién afecta | Usuarios de teclado y tecnología de asistencia |
| Gravedad y justificación | **Crítica:** impide reservar a quienes no pueden usar el ratón. |
| Propuesta de solución | Antes: `<div class="boton" tabindex="5" onclick="reservar()">Reservar</div>`<br>Después: `<button type="submit" class="boton">Reservar</button>` y asociar la función al evento `submit`. |
| Evidencia | `evidencias/inc-01.png` |

### INC-02 — Campos sin etiquetas persistentes

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 202-205: nombre, email, fecha y excursión |
| Principio y criterio WCAG | Perceptible, Comprensible y Robusto — 1.3.1 Info and Relationships (A); 3.3.2 Labels or Instructions (A); 4.1.2 Name, Role, Value (A) |
| Detectado con | Inspección automática del DOM y prueba manual |
| Pasos para reproducirlo | Entrar en el formulario y recorrer los controles con lector o Tab. Escribir y comprobar si sigue visible el propósito del campo. |
| Resultado esperado | Cada control anuncia una etiqueta visible persistente y el tipo o formato esperado. |
| Resultado obtenido | Chrome usa el placeholder como nombre («Nombre *», «Email *», «Fecha (dd/mm/aaaa)»), que desaparece al escribir; el `select` no tiene nombre y ningún campo es `required`. Email y fecha son `type="text"`. axe acepta el placeholder como etiqueta, por lo que no marca los `input` (sí el `select`). En el corregido cada campo tiene `<label>` visible, `required` y `autocomplete` (nombre y email). |
| A quién afecta | Personas que usan lectores de pantalla, ampliación o memoria cognitiva limitada |
| Gravedad y justificación | **Alta:** dificulta identificar y completar los datos necesarios para reservar. |
| Propuesta de solución | Antes: `<input type="text" placeholder="Nombre *" />`<br>Después: `<label for="nombre">Nombre (obligatorio)</label><input id="nombre" name="nombre" type="text" required autocomplete="name" />` |
| Evidencia | `evidencias/inc-02.png` |

### INC-03 — Orden de foco anómalo

| Campo | Detalle |
|---|---|
| Ubicación | Línea 212, `tabindex="5"` |
| Principio y criterio WCAG | Operable — 2.4.3 Focus Order (A) |
| Detectado con | Manual (teclado) |
| Pasos para reproducirlo | Cargar la página y pulsar Tab desde el inicio. Observar qué elemento recibe foco primero y su relación con el orden visual. |
| Resultado esperado | El foco sigue el orden visual y semántico del DOM. |
| Resultado obtenido | El primer Tab va a «Reservar»; después tarjetas, campos, y desde el `select` salta al pie sin pasar por «Reservar». Observado también por mí: el foco salta desde «Nuestras excursiones» hasta abajo. Lighthouse y axe marcan `tabindex`. En el corregido el orden es: enlace de salto, menú, buscar, vídeo, tarjetas, formulario, pie y «Aceptar». |
| A quién afecta | Usuarios de teclado y tecnología de asistencia |
| Gravedad y justificación | **Alta:** el foco salta fuera del orden natural y obliga a recorrer la página de forma confusa. |
| Propuesta de solución | Antes: `tabindex="5"` en el botón.<br>Después: eliminar `tabindex` positivos y usar `<button type="submit">Reservar</button>`. |
| Evidencia | `evidencias/inc-03.png` |

### INC-04 — Sin indicador de foco

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 18-20, `*:focus { outline: none; }` |
| Principio y criterio WCAG | Operable — 2.4.7 Focus Visible (AA) |
| Detectado con | Manual (teclado) |
| Pasos para reproducirlo | Pulsar Tab por enlaces y campos. Observar si cambia un contorno o cualquier indicador visible. |
| Resultado esperado | El elemento activo queda claramente identificado con un contorno visible. |
| Resultado obtenido | En las 11 paradas de Tab no aparece ningún indicador (comparación píxel a píxel con y sin foco y `outline-style: none`). Lo confirmé a mano: no se ve dónde está el foco. En el corregido todas las paradas muestran un contorno azul de 3 px. |
| A quién afecta | Usuarios de teclado y con baja visión |
| Gravedad y justificación | **Alta:** dificulta saber qué elemento se va a activar. |
| Propuesta de solución | Antes: `*:focus { outline: none; }`<br>Después: `:focus-visible { outline: 3px solid var(--foco); outline-offset: 3px; }` con `--foco: #005fcc` |
| Evidencia | `evidencias/inc-04.png` |

### INC-05 — Menú no accesible por teclado

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 134-136, elementos `<span>` |
| Principio y criterio WCAG | Operable y Robusto — 2.1.1 Keyboard (A); 4.1.2 Name, Role, Value (A) |
| Detectado con | Prueba manual y DOM |
| Pasos para reproducirlo | Intentar alcanzar Inicio, Excursiones y Contacto con Tab y activarlos con Enter. |
| Resultado esperado | El menú usa enlaces o botones alcanzables y operables por teclado. |
| Resultado obtenido | Inicio, Excursiones y Contacto no reciben foco con Tab ni se activan con Enter. En el corregido son `<a>` dentro de una lista en `<nav>` y funcionan con Tab y Enter. |
| A quién afecta | Usuarios de teclado y tecnología de asistencia |
| Gravedad y justificación | **Alta:** impide usar tres opciones principales de navegación sin ratón. |
| Propuesta de solución | Antes: `<span onclick="location.href='excursiones.html'">Excursiones</span>`<br>Después: `<a href="excursiones.html">Excursiones</a>` |
| Evidencia | `evidencias/inc-05.png` |

### INC-06 — Botón de cookies no disponible con Tab

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 224-228, `<span class="boton">` |
| Principio y criterio WCAG | Operable y Robusto — 2.1.1 Keyboard (A); 4.1.2 Name, Role, Value (A) |
| Detectado con | Prueba manual con Tab y Enter |
| Pasos para reproducirlo | Cargar la página y recorrer con Tab. Intentar alcanzar y activar «Aceptar». |
| Resultado esperado | «Aceptar» aparece en el orden de Tab y se activa con Enter/Espacio. |
| Resultado obtenido | «Aceptar» no recibe foco: tras recorrer la página con Tab el banner sigue visible y no se puede cerrar con teclado (confirmado por mí). En el corregido recibe foco, Enter cierra el banner y el foco pasa al contenido principal. |
| A quién afecta | Usuarios de teclado y lectores de pantalla |
| Gravedad y justificación | **Alta:** impide cerrar el banner con teclado y puede ocultar contenido. |
| Propuesta de solución | Antes: `<span class="boton" onclick="...">Aceptar</span>`<br>Después: `<button type="button" class="boton" id="aceptar-cookies">Aceptar</button>` |
| Evidencia | `evidencias/inc-06.png` |

### INC-07 — Banner fijo tapa el contenido

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 118-123 y 224-228 |
| Principio y criterio WCAG | Operable — 2.4.11 Focus Not Obscured (Minimum) (AA) |
| Detectado con | Manual (teclado) |
| Pasos para reproducirlo | Navegar con Tab y observar controles inferiores. Repetir con zoom y móvil. |
| Resultado esperado | Ningún foco queda oculto por el banner y el usuario puede cerrar o apartar el aviso. |
| Resultado obtenido | El banner tapa mucha pantalla (lo confirmé al navegar). Mide 122 px reales y cubre por completo el pie (80 de 80 px) al llegar al final; «Aviso legal» y los iconos quedan debajo (`elementFromPoint` devuelve `.cookies`). En el corregido el banner está en el flujo y ningún elemento enfocado queda tapado. |
| A quién afecta | Usuarios de teclado, baja visión y móviles |
| Gravedad y justificación | **Alta:** puede ocultar opciones e impedir continuar en zonas inferiores. |
| Propuesta de solución | Antes: `<div class="cookies">Usamos cookies para mejorar tu experiencia.<span class="boton" onclick="this.parentNode.style.display = 'none'">Aceptar</span></div>` y `.cookies { position: fixed; bottom: 0; left: 0; right: 0; height: 90px; background: #222222; color: #cccccc; padding: 16px 20px; }`.<br>Después: `<div class="cookies" role="region" aria-label="Aviso de cookies">Usamos cookies para mejorar tu experiencia.<button type="button" id="aceptar-cookies">Aceptar</button></div>` y `.cookies { position: relative; min-height: 120px; background: #222222; color: #cccccc; padding: 16px 20px; }`, con espacio inferior reservado en el documento. |
| Evidencia | `evidencias/inc-07.png` |

### INC-08 — Desbordamiento al zoom y móvil

| Campo | Detalle |
|---|---|
| Ubicación | Global: `.top`, `.contenido`, `.tarjetas`, `.tarjeta`, `hero img` y viewport |
| Principio y criterio WCAG | Perceptible — 1.4.10 Reflow (AA); 1.4.4 Resize Text (AA) |
| Detectado con | Prueba manual en escritorio y móvil |
| Pasos para reproducirlo | Probar con zoom del navegador al 200 %, 400 % y 500 %. Comprimir el ancho a móvil. |
| Resultado esperado | El contenido se adapta sin cortes ni desplazamiento bidimensional innecesario. |
| Resultado obtenido | A 400 % y 500 % el contenido queda apretado o cortado y en móvil se ve cortado (observado por mí); el vídeo se recorta según el ancho. A 320 px la página mide 420 px por el `<video width="400">`. En el corregido no hay desplazamiento horizontal a 320, 640 ni 1280 px. |
| A quién afecta | Personas con baja visión y usuarios de móviles |
| Gravedad y justificación | **Alta:** partes esenciales de la página dejan de ser utilizables al aumentar el zoom o reducir el ancho. |
| Propuesta de solución | Antes: `<video autoplay muted loop width="400"><source src="video/promo.mp4" type="video/mp4" /></video>` sin límite de ancho y `.tarjeta { width: 250px; border: 1px solid #dddddd; padding: 10px; }`.<br>Después: `<video controls width="400" preload="metadata"><source src="video/promo.mp4" type="video/mp4" />Tu navegador no puede reproducir el vídeo.</video>`, `video { max-width: 100%; height: auto; }` y `.tarjeta { width: min(250px, 100%); border: 1px solid var(--borde); padding: 10px; }`; el desbordamiento no se oculta con `overflow-x: hidden`. |
| Evidencia | `evidencias/inc-08.png` |

### INC-09 — Vídeo visual sin alternativa textual equivalente

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 147-149 |
| Principio y criterio WCAG | Perceptible — 1.2.1 Audio-only and Video-only (Prerecorded) (A) |
| Detectado con | Nota manual del usuario e inspección del DOM |
| Pasos para reproducirlo | Reproducir el vídeo y comprobar si la información visual relevante también está disponible en una alternativa textual equivalente. |
| Resultado esperado | La información visual relevante del vídeo solo visual está disponible en una alternativa textual equivalente. |
| Resultado obtenido | El vídeo no tiene sonido ni transcripción (comprobado: sin pista de audio, 17,16 s). Contiene información visual: una mano con un cartón «TRAVEL» sobre un globo y un pasaporte. En el corregido hay descripción textual enlazada bajo el vídeo. |
| A quién afecta | Personas ciegas o con baja visión que no pueden acceder a la información visual |
| Gravedad y justificación | **Alta:** sin una alternativa equivalente, parte de la información del vídeo no está disponible para usuarios que no perciben la imagen. |
| Propuesta de solución | Antes: `<video autoplay muted loop width="400"><source src="video/promo.mp4" type="video/mp4" /></video>`.<br>Después: `<video controls width="400" preload="metadata"><source src="video/promo.mp4" type="video/mp4" />Tu navegador no puede reproducir el vídeo.</video><p id="transcripcion-video">Una mano sostiene un cartón con la palabra TRAVEL sobre un globo terráqueo y un pasaporte colocados encima de una maleta negra. Al final, el cartón sale de plano. El vídeo no tiene audio.</p>`. |
| Evidencia | `evidencias/inc-09.png` |

### INC-10 — Contraste insuficiente

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 11-16, 21-23, 32-40, 82-109 y 112-123 |
| Principio y criterio WCAG | Perceptible — 1.4.3 Contrast (Minimum) (AA); 1.4.11 Non-text Contrast (AA) |
| Detectado con | Cálculo automático de contraste y DevTools |
| Pasos para reproducirlo | Inspeccionar texto y controles con una herramienta de contraste. Comprobar las combinaciones principales. |
| Resultado esperado | Texto normal 4,5:1; texto grande 3:1; componentes visuales necesarios 3:1. |
| Resultado obtenido | Texto general 2,85:1; enlaces 2,49:1; botones 2,06:1; pie 3,56:1; placeholder 1,92:1; bordes 1,36:1–1,61:1. Lighthouse marca 32 elementos con contraste insuficiente. En el corregido los 8 pares cumplen (apartado 7). |
| A quién afecta | Personas con baja visión o percepción reducida del contraste |
| Gravedad y justificación | **Alta:** impide leer texto y distinguir controles en varias zonas. |
| Propuesta de solución | Antes: `#999999/#ffffff`, `#7aa7e0`, `#f4a261` con texto blanco.<br>Después: variables CSS `--texto: #595959`, `--enlace: #0b5cad`, `--cabecera: #a8470a`, `--placeholder: #6b6b6b`, `--borde: #767676`, `--hay-plazas: #006400`, `--pie-texto: #c8c8c8` y `--obligatorio: #b00000` (valores en el apartado 7). |
| Evidencia | `evidencias/inc-10.png` |

### INC-11 — Idioma, título y restricción de zoom

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 2, 7 y 9 |
| Principio y criterio WCAG | Comprensible — 3.1.1 Language of Page (A); Operable — 2.4.2 Page Titled (A); Perceptible — 1.4.4 Resize Text (AA) |
| Detectado con | Inspección automática y prueba manual de zoom |
| Pasos para reproducirlo | Inspeccionar el `<html>`, el título y el meta viewport. Intentar ampliar desde navegador o móvil. |
| Resultado esperado | Idioma declarado, título descriptivo y zoom permitido. |
| Resultado obtenido | `<html>` sin `lang`, título «Document» (axe lo da por válido porque existe) y `user-scalable=no` (Lighthouse `meta-viewport`). En escritorio el zoom del navegador funciona; en móvil bloquea el pellizco. En el corregido: `lang="es"`, título descriptivo y viewport sin restricción. |
| A quién afecta | Personas que usan lectores de pantalla, zoom o navegadores multilingües |
| Gravedad y justificación | **Media:** reduce la comprensión y puede impedir ampliar el contenido. |
| Propuesta de solución | Antes: `<html>` y `<meta name="viewport" content="... user-scalable=no">`<br>Después: `<html lang="es">` y `<meta name="viewport" content="width=device-width, initial-scale=1">`. Título: «Viajes Sol: excursiones por Castilla-La Mancha». |
| Evidencia | `evidencias/inc-11.png` |

### INC-12 — Jerarquía y regiones sin semántica

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 131-152 y encabezados h4/h3/h5 |
| Principio y criterio WCAG | Operable y Perceptible — 2.4.1 Bypass Blocks (A); 1.3.1 Info and Relationships (A) |
| Detectado con | Inspección automática del DOM |
| Pasos para reproducirlo | Abrir el esquema de encabezados y landmarks. Buscar un enlace de salto al contenido. |
| Resultado esperado | h1 único, jerarquía coherente, landmarks nativos y enlace de salto. |
| Resultado obtenido | Sin `<h1>`, encabezados h4, h3, h5 con saltos y ninguna región (axe `region`, `page-has-heading-one`). axe `bypass` pasa porque hay encabezados, pero no hay enlace de salto. En el corregido hay un h1, `<header>`, `<nav>`, `<main>`, `<footer>` y el enlace «Saltar al contenido» mueve el foco a `main`. |
| A quién afecta | Usuarios de lectores de pantalla y navegación por encabezados |
| Gravedad y justificación | **Media:** dificulta orientarse y omitir bloques repetidos. |
| Propuesta de solución | Antes: `<div class="top">` y encabezados h4, h3 y h5.<br>Después: `<header>`, `<nav>`, `<main>`, `<h1>Viajes Sol</h1>` y un enlace «Saltar al contenido». |
| Evidencia | `evidencias/inc-12.png` |

### INC-13 — Tabla y estado solo por color

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 175-196 |
| Principio y criterio WCAG | Perceptible — 1.3.1 Info and Relationships (A); 1.4.1 Use of Color (A) |
| Detectado con | Inspección automática y prueba manual en escala de grises |
| Pasos para reproducirlo | Recorrer la tabla con lector o quitar el color de la pantalla. |
| Resultado esperado | Caption, `<th>` asociados y texto «Hay plazas»/«Completo». |
| Resultado obtenido | La tabla tiene 0 `<th>` y 12 `<td>`, sin `<caption>`; el estado es «●» en verde o rojo, sin texto (Lighthouse `td-has-header`). En el corregido hay `<caption>`, `<th scope>` y texto «Hay plazas» / «Completo». |
| A quién afecta | Usuarios de lector de pantalla, daltonismo y baja visión |
| Gravedad y justificación | **Media:** impide interpretar disponibilidad sin diferenciar los colores. |
| Propuesta de solución | Antes: tabla con celdas `td` y símbolos coloreados.<br>Después: `<caption>Disponibilidad de las excursiones</caption><th scope="col">Estado</th>` y texto «Hay plazas» o «Completo». |
| Evidencia | `evidencias/inc-13.png` |

### INC-14 — Alternativas de imágenes deficientes

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 144, 156, 162, 168, 220-221 y 139 |
| Principio y criterio WCAG | Perceptible y Robusto — 1.1.1 Non-text Content (A); 4.1.2 Name, Role, Value (A) |
| Detectado con | Inspección automática y revisión visual |
| Pasos para reproducirlo | Desactivar imágenes o abrir el nombre accesible de cada imagen y control. |
| Resultado esperado | Alternativas útiles para imágenes informativas y nombres claros para lupa y redes sociales. |
| Resultado obtenido | Las imágenes se ven bien, pero el banner no tiene alt (y contiene el texto de la oferta), Toledo tiene «imagen1.jpg», Cuenca «foto», Quijote ninguno y la lupa y los iconos sociales no tienen nombre. En el corregido todas tienen alternativa útil o `alt=""` si son decorativas. |
| A quién afecta | Personas con lectores de pantalla o imágenes desactivadas |
| Gravedad y justificación | **Media:** la información visual no queda identificada de forma útil. |
| Propuesta de solución | Antes: `<img src="img/quijote.jpg" />` y `<img src="img/lupa.svg" />`.<br>Después: `<img src="img/quijote.jpg" alt="Molinos de viento blancos y un castillo en lo alto de una colina" />` y `<button aria-label="Buscar"><img alt="" ... /></button>`. En Toledo se usa `img/toledo.jpg` con alternativa que describe la ilustración de torres visible. |
| Evidencia | `evidencias/inc-14.png` |

### INC-15 — Objetivos táctiles pequeños

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 42-46, lupa y redes sociales |
| Principio y criterio WCAG | Operable — 2.5.8 Target Size (Minimum) (AA) |
| Detectado con | Medición DOM y prueba manual táctil |
| Pasos para reproducirlo | Medir las áreas interactivas o tocar la lupa y los iconos sociales en móvil. |
| Resultado esperado | Objetivos de al menos 24 × 24 px o suficiente espacio compensatorio. |
| Resultado obtenido | Lupa e iconos sociales miden 16 × 16 px. axe `target-size` no los marca por la excepción de espaciado, así que es la incidencia más discutible; se corrige por seguridad en uso táctil. En el corregido los botones e iconos miden 44 × 44 px y los enlaces de `main` al menos 24 px de alto. |
| A quién afecta | Usuarios con temblor, baja motricidad o pantalla táctil |
| Gravedad y justificación | **Media:** los objetivos de 16 × 16 px son difíciles de seleccionar sin error. |
| Propuesta de solución | Antes: `.icono { width: 16px; height: 16px; cursor: pointer; margin-left: 6px; }` y `<a href="#"><img class="icono" src="img/instagram.svg" /></a>`.<br>Después: `.icono { width: 24px; height: 24px; }`, `.buscar button, .redes a { min-width: 44px; min-height: 44px; }` y `main a { display: inline-block; min-height: 24px; padding: 4px 2px; }`, con botones y enlaces sociales de 44 × 44 px. |
| Evidencia | `evidencias/inc-15.png` |

### INC-16 — Validación incompleta y estados no anunciados

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 202-213 y función `reservar()` |
| Principio y criterio WCAG | Perceptible, Comprensible y Robusto — 1.4.1 Use of Color (A); 3.3.1 Error Identification (A); 4.1.3 Status Messages (AA) |
| Detectado con | Prueba manual del formulario y inspección DOM |
| Pasos para reproducirlo | Dejar cada campo vacío o inválido y activar Reservar. Comprobar si aparece texto o anuncio de éxito/error. |
| Resultado esperado | Mensajes identifican el campo, explican el error y se anuncian sin exigir encontrar el cambio de color. |
| Resultado obtenido | Solo se valida el nombre (borde rojo de 2 px, sin texto). Con nombre y un email inválido y el resto vacío la web responde «Reserva enviada»; el borde rojo persiste tras corregir el nombre. «Reserva enviada» aparece bajo el botón (observado por mí) en `#msg`, sin `role` ni `aria-live`. En el corregido: formulario vacío da 4 errores de texto y foco al primer campo; email inválido da error y no se envía; con datos válidos se muestra «Reserva enviada» con `role=status`. |
| A quién afecta | Usuarios con daltonismo, lector de pantalla y discapacidad cognitiva |
| Gravedad y justificación | **Alta:** la validación no informa claramente qué corregir ni garantiza el anuncio del resultado. |
| Propuesta de solución | Antes: borde rojo y `<div id="msg">` sin estado.<br>Después: texto asociado con `aria-describedby`, `role="alert"` para errores y `role="status"` para el éxito, sin `aria-live` redundante. |
| Evidencia | `evidencias/inc-16.png` |

### INC-17 — Propósito de enlaces poco claro

| Campo | Detalle |
|---|---|
| Ubicación | Líneas 159, 165, 171, 219-221 |
| Principio y criterio WCAG | Operable — 2.4.4 Link Purpose (In Context) (A) |
| Detectado con | Prueba manual y inspección de enlaces |
| Pasos para reproducirlo | Abrir la lista de enlaces o navegar fuera de cada tarjeta y comprobar el texto y nombre accesible de cada enlace. |
| Resultado esperado | El texto o nombre accesible explica el destino y las redes sociales tienen un nombre accesible. |
| Resultado obtenido | Textos «Haz clic aquí» y «Leer más» ×2 sin contexto, y 2 enlaces de iconos sin nombre (Lighthouse y axe `link-name`). En el corregido todos tienen un nombre que indica el destino. |
| A quién afecta | Usuarios de lector de pantalla y navegación por listas |
| Gravedad y justificación | **Media:** textos como «Leer más» y enlaces sin nombre dificultan anticipar el destino. |
| Propuesta de solución | Antes: `<a href="toledo.html">Haz clic aquí</a>`, `<a href="quijote.html">Leer más</a>`, `<a href="cuenca.html">Leer más</a>`, `<a href="#"><img class="icono" src="img/instagram.svg" /></a>` y `<a href="#"><img class="icono" src="img/facebook.svg" /></a>`.<br>Después: `<a href="toledo.html">Leer más sobre Toledo monumental</a>`, `<a href="quijote.html">Leer más sobre Ruta del Quijote</a>`, `<a href="cuenca.html">Leer más sobre Cuenca y sus hoces</a>`, `<a href="https://www.instagram.com/" aria-label="Instagram (se abre en una pestaña nueva)" target="_blank" rel="noopener"><img src="img/instagram.svg" alt="" /></a>` y `<a href="https://www.facebook.com/" aria-label="Facebook (se abre en una pestaña nueva)" target="_blank" rel="noopener"><img src="img/facebook.svg" alt="" /></a>`. |
| Evidencia | `evidencias/inc-17.png` |

### INC-18 — Reproducción automática sin control de pausa

| Campo | Detalle |
|---|---|
| Ubicación | `original/index.html`, elemento `<video>`; `corregido/index.html`, elemento `<video>` |
| Principio y criterio WCAG | Operable — 2.2.2 Pause, Stop, Hide (A) |
| Detectado con | Nota manual de reproducción en navegador e inspección del DOM |
| Pasos para reproducirlo | Cargar la página, observar si el vídeo comienza sin interacción e intentar pausarlo o detenerlo. Confirmar si el movimiento automático dura más de cinco segundos. |
| Resultado esperado | Si el movimiento automático dura más de cinco segundos y aparece junto a otro contenido, existe un mecanismo para pausarlo, detenerlo u ocultarlo. |
| Resultado obtenido | El vídeo se reproduce al cargar, dura 17 s, está en bucle y no puede detenerse (observado por mí). En el corregido no hay `autoplay` ni `loop` y tiene controles. |
| A quién afecta | Personas con dificultades de atención, sensibilidad al movimiento o que navegan con teclado |
| Gravedad y justificación | **Alta:** el vídeo se reproduce automáticamente en bucle durante 17 s y no se puede detener, lo que puede distraer e impedir concentrarse en el contenido. |
| Propuesta de solución | Antes: `<video autoplay muted loop width="400"><source src="video/promo.mp4" type="video/mp4" /></video>`.<br>Después: `<video controls width="400" preload="metadata"><source src="video/promo.mp4" type="video/mp4" />Tu navegador no puede reproducir el vídeo.</video>` y mantener una descripción textual equivalente. |
| Evidencia | `evidencias/inc-18.png` |

## 6) Herramientas automáticas vs manuales

| Herramienta | Puntuación o n.º de problemas (original) | Problemas más relevantes |
|---|---|---|
| Lighthouse 13.8.0 | 37 / 100 | `color-contrast` (32 elementos), `image-alt` (5), `link-name` (2), `select-name`, `html-has-lang`, `meta-viewport`, `tabindex`, `heading-order`, `landmark-one-main`, `td-has-header` |
| WAVE | [PENDIENTE: ejecutar y anotar errores, alertas y contraste] | [PENDIENTE] |
| axe-core 4.14.1 | 12 reglas falladas, 52 nodos (6 críticos, 37 graves, 9 moderados) | las mismas que Lighthouse, más `region` y `page-has-heading-one` |

### Solo manual

Solo con la prueba manual aparecieron el foco invisible, el orden de Tab alterado, los `<span>` y el `<div>` que no se pueden operar con teclado (T1, T2, T5, T6) y el pie tapado por el banner de cookies.  
Tampoco las herramientas detectaron la validación parcial («Reserva enviada» con email inválido y campos vacíos), el vídeo en bucle sin control, el desplazamiento horizontal a 320 px, el estado de la tabla solo por color ni la falta de enlace de salto.

### Solo herramienta

Solo las herramientas dieron el recuento exacto de 32 elementos con contraste insuficiente, algo que a ojo no se puede medir.  
También señalaron el `select` sin nombre (`select-name`), que a simple vista parecía correcto.

### Falsos positivos

El aviso de subtítulos de axe sería un falso positivo para este vídeo, que no tiene audio; no se añadirá una pista vacía. La alternativa textual del contenido visual se documenta en INC-09.  
Más peligrosos son los falsos negativos: axe da por buenas las etiquetas de los `input` (acepta el placeholder), los objetivos de 16 px (excepción de espaciado) y el título «Document».

### ¿Por qué Lighthouse puede dar buena nota?

Lighthouse y axe solo comprueban las reglas que se pueden evaluar automáticamente, una parte pequeña de WCAG.  
No valoran si el foco se ve, si el orden de Tab es lógico, si un `alt` describe algo útil («foto» pasa) ni si «Leer más» tiene sentido fuera de contexto.  
Por eso el corregido tiene 100/100, pero eso no garantiza que sea accesible: hay que confirmarlo con teclado y lector de pantalla.

## 7) Tabla de contraste

Se verificaron los pares con la fórmula WCAG de luminancia relativa y se compararon con los resultados facilitados. Los resultados coinciden en los ocho pares.

| Elemento | Color original / fondo | Contraste original | Mínimo | Sustitución propuesta | Nuevo contraste | Criterio | ¿Cumple? |
|---|---|---:|---:|---|---:|---|---|
| Texto del cuerpo | `#999999 / #ffffff` | 2,85:1 | 4,5:1 | `#595959 / #ffffff` | 7,00:1 | 1.4.3 Contraste (mínimo) | No original; sí sustitución |
| Enlaces | `#7aa7e0 / #ffffff` | 2,49:1 | 4,5:1 | `#0b5cad / #ffffff`, con subrayado | 6,67:1 | 1.4.3 Contraste (mínimo); 1.4.1 Uso del color | No original; sí sustitución |
| Logo, menú y botón | `#ffffff / #f4a261` | 2,06:1 | 4,5:1 | `#ffffff / #a8470a` | 5,88:1 | 1.4.3 Contraste (mínimo) | No original; sí sustitución |
| Placeholder | `#bbbbbb / #ffffff` | 1,92:1 | 4,5:1 | `#6b6b6b / #ffffff` | 5,33:1 | 1.4.3 Contraste (mínimo) | No original; sí sustitución |
| Borde de campos | `#cccccc / #ffffff` | 1,61:1 | 3:1 | `#767676 / #ffffff` | 4,54:1 | 1.4.11 Contraste no textual | No original; sí sustitución |
| Texto «hay plazas» | `#00aa00 / #ffffff` | 3,11:1 | 4,5:1 | `#006400 / #ffffff` | 7,44:1 | 1.4.3 Contraste (mínimo) | No original; sí sustitución |
| Pie de página | `#888888 / #333333` | 3,56:1 | 4,5:1 | `#c8c8c8 / #333333` | 7,55:1 | 1.4.3 Contraste (mínimo) | No original; sí sustitución |
| «* campos obligatorios» | `#ff0000 / #ffffff` | 4,00:1 | 4,5:1 | `#b00000 / #ffffff` | 7,38:1 | 1.4.3 Contraste (mínimo) | No original; sí sustitución |

Comprobación del cálculo: se obtuvo 2,85:1 para el texto del cuerpo, 2,49:1 para enlaces, 2,06:1 para blanco sobre naranja, 1,92:1 para placeholder, 1,61:1 para el borde, 3,11:1 para «hay plazas», 3,56:1 para el pie y 4,00:1 para el asterisco. Todos los valores originales coinciden con los facilitados. Las sustituciones también coinciden: 7,00:1, 6,67:1, 5,88:1, 5,33:1, 4,54:1, 7,44:1, 7,55:1 y 7,38:1 respectivamente.

## 8) Correcciones y reauditoría

La reauditoría se hizo sobre `corregido/index.html` con las mismas pruebas que sobre el original: axe, Lighthouse, Tab completo, formulario, reflow a 320/640/1280 px y contraste. El original no se ha modificado.

### Comparativa antes/después

| Indicador | Antes | Después |
|---|---|---|
| Lighthouse (accesibilidad) | 37 | 100 |
| WAVE | [PENDIENTE] | [PENDIENTE] |
| axe (reglas y nodos) | 12 reglas, 52 nodos | 0 reglas, 0 nodos (1 aviso «por revisar» de subtítulos, no aplicable: el vídeo no tiene audio) |
| Tareas de teclado | 1 de 7 sin dificultad | 7 de 7 |
| Tareas con lector de pantalla | 0 de 9 correctas (según árbol de accesibilidad) | 9 de 9 (según árbol de accesibilidad; [PENDIENTE: confirmar con NVDA]) |
| Incidencias documentadas corregidas | 0 de 18 | 18 de 18 |

Correcciones incluidas en `corregido/index.html`:

- Reserva con botón nativo, etiquetas, tipos y mensajes de validación.
- Navegación semántica, enlace de salto y orden de foco natural, con indicador visible.
- Cierre de cookies mediante botón y banner dentro del flujo.
- Reflow (sin desplazamiento horizontal) y objetivos táctiles de al menos 24 px.
- Controles de vídeo sin reproducción automática y descripción textual.
- Contrastes y semántica de imágenes y tabla.

Limitaciones: los enlaces de menú y tarjetas apuntan a páginas que no existen en el proyecto, y el lector de pantalla está pendiente de confirmar con NVDA.

Evidencias (capturas a añadir en `evidencias/`):

- `inc-01.png` a `inc-18.png`.
- Tab antes y después.
- Zoom 200 %, 400 % (320 px) y móvil.
- Tabla y formulario corregidos.

## 9) Conclusiones y reflexión

**1. ¿Qué barrera te sorprendió más al navegar solo con teclado o con lector de pantalla?**

Lo que más me sorprendió fue que podía rellenar el formulario con Tab y las flechas, pero «Reservar» no respondía a Enter ni Espacio y solo funcionaba con ratón.  
Visualmente parecía un botón real, aunque era un `div` sin comportamiento de botón.  
Además, el foco acababa en la zona negra del pie, tapada por el aviso, y «Aceptar» nunca recibía foco.  
Esto puede impedir completar la reserva a quienes dependen del teclado o de tecnología de asistencia.

**2. ¿Qué cambiarás en tu forma de diseñar y programar interfaces a partir de ahora?**

Desde el diseño planificaré un foco visible y un orden lógico, mensajes de error textuales y contraste suficiente.  
En el código priorizaré elementos nativos (`button`, `a`, `label`, `nav`, `main`) y reservaré ARIA para cuando no haya alternativa.  
Probaré cada componente con teclado, zoom al 400 % y lector de pantalla durante el desarrollo.  
Usaré Lighthouse o axe como apoyo, sin depender solo de su puntuación.

**3. Si el director dijera que «arreglar la accesibilidad es caro», ¿qué le responderías?**

Corregir desde el inicio suele costar menos que rehacer código ya entregado, y el HTML nativo evita muchas barreras.  
Una web accesible llega a más personas y los formularios claros reducen errores y reservas perdidas.  
Revisaría si la Ley 11/2023 y la EAA se aplican a este servicio y empresa; no asumiría su alcance sin comprobarlo.  
En cualquier caso, la accesibilidad es calidad del producto, no un gasto añadido.
