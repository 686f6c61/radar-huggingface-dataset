# Raphy0218/YouTube-Community-Downloader

## Resumen

YouTube Community Downloader es una aplicacion de escritorio para Windows escrita en Rust que descarga en bloque las imagenes a tamano original de las publicaciones de la comunidad (pestana "Posts") de canales de YouTube. No es un modelo de inteligencia artificial: se distribuye a traves de Hugging Face como repositorio de software, con licencia GPL-3.0 y un tamano de repositorio de 0,0 GB (solo artefactos y documentacion, sin pesos).

La herramienta resuelve el problema de archivar imagenes publicadas en la pestana de comunidad de YouTube, donde la descarga manual es inviable en canales con cientos o miles de publicaciones. Para ello enumera las publicaciones mediante continuation tokens (sin necesidad de hacer scroll en el navegador), sustituye el parametro de tamano de la URL por `=s0` para obtener la imagen original, y aplica deduplicacion en tres niveles (URL de imagen, archivo existente y SHA-256) para permitir reejecuciones incrementales.

Es relevante para desarrolladores y archiveros que necesitan un cliente nativo, con interfaz grafica (egui), soporte de CLI, 48 idiomas y gestion de cookies opcional para publicaciones solo accesibles a miembros. La version documentada en la model card es la v1.2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion de escritorio nativa en Rust con GUI sobre egui (no es un modelo de IA) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | 48 idiomas de interfaz, con deteccion automatica del idioma del sistema (System language) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible; artefactos distribuidos como ZIP con ejecutables GUI/CLI, README, LICENSE y carpeta `locales` |

## Arquitectura y entrenamiento

No aplica entrenamiento: el repositorio contiene software, no un modelo entrenado. La aplicacion esta implementada en Rust y usa egui como biblioteca de interfaz grafica. El recorrido de publicaciones se realiza mediante continuation tokens, lo que permite enumerar el historial completo de un canal hasta la primera publicacion sin depender del scroll del navegador. La obtencion de imagenes a resolucion original se hace reescribiendo la URL de imagen con el parametro `=s0`, con soporte para publicaciones con varias imagenes y para publicaciones compartidas.

El motor de conversion integra conversion de imagenes estaticas en Rust puro (JPG, PNG, WebP) y delega en ffmpeg las conversiones a JXL y a formatos de video o animacion (MP4, MOV, WebM, GIF), requiriendo una build de ffmpeg con libjxl para JXL. La deteccion de duplicados combina comparacion por URL, comprobacion de archivos existentes y hash SHA-256, registrando metadatos de cada publicacion en `posts.csv` y `posts.json`. El estado de la aplicacion (incluido el idioma seleccionado) se persiste en `%APPDATA%\YouTubeCommunityDownloader\state.json`.

## Capacidades

- Descarga en bloque de imagenes de publicaciones de comunidad de YouTube por canal.
- Enumeracion automatica de todo el historial del canal mediante continuation tokens, sin scroll manual.
- Descarga a tamano original mediante sustitucion de parametro `=s0` en las URL de imagen.
- Soporte de publicaciones con multiples imagenes y de publicaciones compartidas.
- Deduplicacion en tres niveles (URL de imagen, archivo existente, SHA-256) con reejecucion incremental.
- Organizacion automatica en carpetas por canal; las publicaciones con dos o mas imagenes generan una carpeta propia y las de una sola imagen se guardan en la raiz del canal.
- Exportacion de metadatos de publicacion a `posts.csv` y `posts.json`.
- Recorrido masivo de canales registrados, con reanudacion tras interrupcion o reinicio del equipo.
- Interfaz grafica con listado de miniaturas, temas claro y oscuro y selector de formato de guardado.
- Seleccion independiente de formato para imagenes estaticas (original, JPG, PNG, JXL, WebP) y animaciones (original, GIF, MP4, MOV, WebM), con control de calidad de 1 a 100 (valor por defecto 92).
- Conversion interna de JPG, PNG y WebP sin dependencias externas; JXL y formatos de video requieren ffmpeg.
- Interfaz en 48 idiomas con deteccion automatica del idioma del sistema y archivos `locales/<locale>.json` editables.
- Acceso a publicaciones publicas sin inicio de sesion; campo opcional de cookie (solo en memoria, sin persistencia) para publicaciones solo para miembros.
- Ejecutable de linea de comandos (CLI) incluido, con opcion `--lang system|ja_jp|en_us|...` para seleccionar idioma.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Archivo de contenido de un canal: enumerar todas las publicaciones de comunidad de un canal y descargar las imagenes a tamano original en una sola pasada, evitando el scroll manual y la perdida de resolucion por miniaturas.
- Seguimiento incremental de canales activos: reejecutar la herramienta sobre los mismos canales para descargar solo las publicaciones nuevas, gracias a la deduplicacion por URL, archivo existente y SHA-256.
- Preservacion de material grafico para investigacion: exportar imagenes junto con `posts.csv` y `posts.json` para mantener trazabilidad de fecha estimada, identificador de publicacion e identificador de imagen.
- Automatizacion en lote desde scripting: invocar la version CLI desde tareas programadas para recorrer una lista de canales registrados y reanudar tras cortes o reinicios.
- Archivo de publicaciones con multiples imagenes o compartidas: la aplicacion agrupa cada publicacion en su propia carpeta y conserva el orden de las imagenes mediante numeracion secuencial.
- Acceso a publicaciones restringidas a miembros: introducir una cookie de sesion en el campo opcional (retenida solo en memoria) para descargar contenido no publico sin persistir credenciales en disco.
- Normalizacion de formatos para un repositorio unificado: convertir imagenes estaticas a JPG, PNG o WebP de forma interna y, con ffmpeg instalado, a JXL o a formato de video para animaciones.
- Localizacion de la interfaz para equipos internacionales: seleccionar cualquiera de los 48 idiomas o dejar la deteccion automatica y personalizar los textos editando los JSON de `locales`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows (aplicacion de escritorio GUI y CLI).
- VRAM: no aplica; no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica (no usa GPU).
- Dependencias opcionales: ffmpeg con libjxl para conversion a JXL, MP4, MOV, WebM y animacion a GIF; si no esta disponible, se guarda el formato original y se registra una advertencia en el log. ffmpeg puede estar en el PATH, indicarse en el campo "ffmpeg" de la GUI o colocarse como `ffmpeg.exe` junto al ejecutable.
- Opciones de despliegue: ejecutable de Windows distribuido en ZIP (`YouTube-Community-Downloader-v1.2.0.zip`) con GUI y CLI, README, LICENSE y carpeta `locales`.
- Latencia y throughput: no disponible; dependen del numero de publicaciones, del tamano de las imagenes y de la velocidad de red.
- Espacio en disco: dependiente del volumen de imagenes descargadas; el repositorio de Hugging Face ocupa 0,0 GB.

## Comparativa con modelos similares

| Herramienta | Tipo | Interfaz | Idiomas de interfaz | Licencia | Notas |
|---|---|---|---|---|---|
| YouTube Community Downloader | Descargador de imagenes de publicaciones de comunidad (Rust, egui) | GUI + CLI | 48 | GPL-3.0 | Deduplicacion SHA-256, reanudacion, conversion con ffmpeg |
| yt-dlp | Descargador generico de contenido de YouTube y otras plataformas | CLI | no disponible | no disponible | Soporte amplio de sitios, pero el soporte especifico de imagenes de la pestana de comunidad no esta documentado en la informacion disponible |
| Descarga manual desde el navegador | Flujo manual | Navegador | no disponible | no disponible | Sin automatizacion, sin deduplicacion ni metadatos exportados |

Los datos de las alternativas no estan respaldados por la informacion proporcionada; se indican como referencia general y no como comparativa verificada.

## Limitaciones y advertencias

- Es una aplicacion de escritorio, no un modelo de IA: no ofrece generacion de texto, vision ni inferencia. Cualquier evaluacion como modelo debe descartarse.
- Exclusiva para Windows; no se documenta soporte para Linux ni macOS.
- La licencia GPL-3.0 impone obligaciones de copyleft en caso de redistribucion o modificacion del software; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- La conversion a JXL y a formatos de video o animacion depende de ffmpeg (con libjxl para JXL), que no se incluye en la distribucion; sin el, la herramienta guarda el formato original y avisa en el log.
- La enumeracion de publicaciones depende de los continuation tokens de YouTube y de la reescritura de URL con `=s0`; cambios en la plataforma pueden romper el recorrido o la resolucion original.
- La cookie para publicaciones de miembros se mantiene solo en memoria, pero su uso debe valorarse frente a los terminos de servicio de YouTube y la legislacion aplicable sobre acceso a contenido restringido.
- La interfaz usa fuentes del sistema para escrituras no japonesas y la biblioteca egui no garantiza una conformacion completa: el texto en arabe y hebreo (RTL y conexion de letras) y en escrituras indias y tailandesas (ligaduras y marcas combinadas) puede mostrarse con orden o forma incorrectos, aunque los archivos de traduccion contienen las cadenas correctas.
- Los mensajes de log dinamicos durante la descarga pueden aparecer en japones aunque se haya seleccionado otro idioma.
- Si falta una clave en un archivo de idioma o este esta corrupto, se aplica un respaldo al ingles y luego al nombre de la clave; los marcadores del tipo `{path}` deben conservarse al editar.
- Los archivos con el nombre y formato solicitados no se reencodean; al cambiar de formato y reejecutar se anaden archivos nuevos, lo que puede duplicar el consumo de disco.
- No hay informacion publicada sobre rendimiento, tasas de exito ni incidencias conocidas; el repositorio registra 0 descargas y 0 "likes" en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Raphy0218/YouTube-Community-Downloader
- GitHub Release v1.2.0: https://github.com/Raphy0218/YouTube-Community-Downloader/releases/tag/v1.2.0
- Ko-fi (distribucion): https://ko-fi.com/s/5a23b24449
- Descarga de ffmpeg: https://ffmpeg.org/download.html
