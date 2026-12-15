# thevareoz/astra-browser-core

## Resumen

Astra Browser Core es un motor de navegador de escritorio nativo escrito íntegramente en C++20, desarrollado por el usuario thevareoz y publicado en Hugging Face bajo licencia MPL-2.0. No es un modelo de inteligencia artificial: se trata de un proyecto de software de navegador multiproceso inspirado en la arquitectura de Mozilla Firefox (e10s, WebRender, Necko, RDD, nsPresArena), sin dependencias de Electron ni Chromium, y con un techo estricto de memoria de 2 GB de RAM.

El proyecto implementa módulos propios para gestión de memoria (`SlabArena` con `mmap`/`madvise`), IPC multiproceso con aislamiento de sitio por eTLD+1 y sandbox de kernel Linux mediante `seccomp-BPF`, motor web (parser HTML5, CSS3, layout con Flexbox y Grid), motor JavaScript (`AstraJS v9` con compilador a bytecode y VM de pila), pila de red HTTP/2 con HPACK, soporte de WebSocket RFC 6455 y un conjunto de mecanismos de privacidad (`AstraShield`, CSP nivel 2/3, bloqueo de contenido mixto y CORS).

Su relevancia radica en que propone una alternativa nativa y de bajo consumo de memoria a los navegadores basados en Chromium, con un enfoque explícito en privacidad, aislamiento de procesos y control de recursos. El repositorio de Hugging Face tiene un tamaño de 0.0 GB y no contiene pesos ni artefactos de modelo, por lo que debe interpretarse como un proyecto de código fuente alojado en esa plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de navegador nativo multiproceso en C++20 (no es un modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, en |
| Licencia | MPL-2.0 |
| Formato de pesos | no disponible (repositorio de codigo fuente, 0.0 GB) |

## Arquitectura y entrenamiento

El proyecto no emplea entrenamiento ni pesos de red neuronal. Su arquitectura es la de un navegador web de escritorio con separación de procesos: procesos `Main`, `Content` y `RDD Media` comunicados mediante sockets binarios `AF_UNIX`, aislamiento de sitio por eTLD+1 y sandbox de kernel Linux con `PR_SET_NO_NEW_PRIVS`, `setrlimit` y filtro `seccomp-BPF` que bloquea syscalls como `socket`, `connect`, `ptrace`, `mount` o `execve` según el tipo de proceso.

La pila técnica incluye un gestor de memoria por pestaña (`MemoryGovernor` con lectura de RSS desde `/proc/<pid>/statm` y deshidratación LRU), un motor web con parser HTML5, cascada CSS3 v9 (con `calc()`, pseudo-elementos, Flexbox, Grid, `@media`, variables CSS, `transform` y `z-index`), un motor JavaScript `AstraJS v9` con bytecode, VM de pila, GC mark-and-sweep, prototipos reales, `RegExp`, `Map`/`Set`, `async`/`await`, `Promise` y APIs SPA (`history.pushState`, `sessionStorage`), además de un runtime de extensiones Manifest V3 con DNR combinado.

En red, `AstraNet v7` implementa HTTP/2 multiplexado con HPACK/Huffman sobre TLS 1.3 con ALPN, WebSocket RFC 6455, verificación estricta de certificados vía `dlopen` de `libssl.so.3`, compresión `gzip`/`deflate` y caché acotada en RAM y disco. En gráficos, `AstraImage v3` decodifica GIF, WebP, JPEG, PNG, BMP y PPM; `AstraSVG v1` rasteriza SVG inline con supersampling 2x2; y `AstraFont` usa FreeType vía `dlopen` con caché LRU de 4 MiB. El compositor v9 (`ASD5`) aplica composición alpha, gradientes, sombras y recorte `overflow: hidden`.

## Capacidades

- Navegación web multiproceso con aislamiento de sitio por eTLD+1 y sandbox de kernel Linux (`seccomp-BPF`).
- Motor de políticas de seguridad web: Same-Origin Policy, CSP nivel 2/3 desde cabecera HTTP y ``, bloqueo de contenido mixto y aplicación de CORS.
- Privacidad: `AstraShield` con partición de cookies por `(top_level_site, origin)`, aplicación real de `SameSite`, bloqueador de rastreadores basado en Trie, limpieza de parámetros UTM/FBCLID, modo HTTPS-Only y cabecera `Sec-GPC`.
- Motor JavaScript `AstraJS v9` con clases ES6, módulos de prototipos, `RegExp`, `Date`, `Map`, `Set`, `fetch()`, `WebSocket`, `canvas` 2D y `requestAnimationFrame`.
- Soporte de extensiones Manifest V3 simultáneas con reglas DNR combinadas.
- Renderizado CSS3 avanzado: Flexbox, Grid, `calc()`, pseudo-elementos, `float`/`clear`, `inline-block`, `position` relativo/absoluto/fijo, `z-index`, `opacity`, `box-shadow` y gradientes.
- Decodificación de imágenes GIF87a/GIF89a, WebP, JPEG, PNG, BMP y PPM; rasterización SVG con supersampling 2x2.
- Red: HTTP/2 multiplexado con HPACK, HTTP/1.1 con Keep-Alive acotado, WebSocket `ws://` y `wss://`, métodos REST completos y cabeceras personalizadas.
- Gestor de descargas nativo (`astra://downloads`) con verificación SHA-256 (FIPS 180-4) y registro `ledger.json`.
- Tipografía TrueType UTF-8 anti-aliased mediante FreeType con caché LRU de 4 MiB.
- Soporte de idiomas es y en en la documentación y la interfaz del proyecto.

## Casos de uso

- Navegación de escritorio con bajo consumo de memoria: el techo de 2 GB de RAM y la deshidratación LRU de pestañas permiten usar el navegador en equipos con recursos limitados, donde los navegadores basados en Chromium consumen varios gigabytes con muchas pestañas abiertas.
- Aislamiento de contenido no confiable: el sandbox de kernel con `seccomp-BPF` y el aislamiento de sitio por eTLD+1 son adecuados para entornos donde se visitan sitios de terceros y se quiere contener el impacto de un fallo en el motor de renderizado o en JavaScript.
- Investigación en motores de navegador: al estar escrito en C++20 puro sin Chromium ni Electron, sirve como base para experimentar con técnicas de layout, composición, IPC o gestión de memoria en un código controlable.
- Extensiones de privacidad: el runtime Manifest V3 con DNR combinado y `AstraShield` permiten desarrollar y probar bloqueadores de rastreadores, gestores de cookies o filtros de red sin depender de la API de Chrome.
- Automatización y pruebas de renderizado: el compositor `ASD5`, el motor CSS3 y el rasterizador SVG permiten generar capturas y validar la representación de documentos HTML/CSS en pipelines de pruebas visuales.
- Servicios de descarga con integridad verificada: el gestor de descargas con SHA-256 y `ledger.json` encaja en flujos donde se requiere registrar y verificar la integridad de los archivos descargados.
- Aplicaciones de escritorio con vistas web embebidas: al no usar Electron, el motor puede integrarse como componente nativo en aplicaciones C++ que necesiten mostrar contenido HTML sin arrastrar un runtime de Chromium completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al no ser un modelo de IA, no aplica VRAM para inferencia; el requisito declarado es un techo de memoria de 2 GB de RAM para el navegador.
- Entorno de ejecución: Linux, por el uso de `/proc/<pid>/statm`, `fork()`, sockets `AF_UNIX`, `seccomp-BPF` y `dlopen` de bibliotecas del sistema.
- Bibliotecas del sistema invocadas dinámicamente: `libssl.so.3`, `libz.so.1`, `libwebp.so.7`/`libwebp.so.6` y `libfreetype.so.6`.
- GPU: no se especifica aceleración por GPU; el compositor y el rasterizador son nativos en CPU.
- Opciones de despliegue: compilación desde código fuente en C++20; no se documentan contenedores, paquetes ni binarios precompilados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Proyecto | Lenguaje base | Multiproceso / sandbox | Extensiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astra Browser Core | C++20 puro | Si (`fork`, `seccomp-BPF`, site isolation) | Manifest V3 con DNR | MPL-2.0 | Hugging Face (repo de 0.0 GB) |
| Mozilla Firefox | C++ / Rust | Si (e10s, sandbox) | WebExtensions | MPL-2.0 | Binarios oficiales |
| Chromium | C++ | Si (site isolation) | Chrome Extensions | BSD-3-Clause | Codigo y binarios |
| Electron | C++ / Chromium | Heredado de Chromium | Chrome Extensions | MIT | npm y binarios |

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene un tamaño de 0.0 GB y no contiene pesos ni artefactos de modelo; es un proyecto de código fuente, no un modelo descargable.
- No se han publicado benchmarks ni métricas de rendimiento, por lo que no hay evidencia cuantitativa de velocidad, consumo real de memoria o compatibilidad web.
- La licencia MPL-2.0 es copyleft débil por archivo: permite uso comercial, pero obliga a publicar las modificaciones de los archivos cubiertos.
- El sandbox y la gestión de memoria dependen de interfaces específicas de Linux (`/proc`, `seccomp-BPF`, `madvise`), lo que limita la portabilidad a otros sistemas operativos.
- El soporte de CSS y JavaScript es parcial: la model card enumera un subconjunto de características y no declara conformidad con estándares completos, por lo que sitios web complejos pueden no renderizarse correctamente.
- Las dependencias de TLS, compresión, WebP y tipografía se cargan mediante `dlopen`, de modo que el comportamiento y la seguridad dependen de las versiones instaladas en el sistema.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma en el sentido de un modelo de lenguaje, al no tratarse de uno.
- No hay información sobre mantenimiento, hoja de ruta, pruebas automatizadas ni usuarios del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/thevareoz/astra-browser-core
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
