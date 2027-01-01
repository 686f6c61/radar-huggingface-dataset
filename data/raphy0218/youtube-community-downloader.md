# Raphy0218/YouTube-Community-Downloader

## Resumen

YouTube Community Downloader es una aplicación de escritorio para Windows escrita en Rust (interfaz con egui) que descarga de forma masiva las imágenes de las publicaciones de la comunidad de YouTube (pestaña "Posts") a su tamaño original, canal por canal. No es un modelo de inteligencia artificial ni un conjunto de pesos: el repositorio de Hugging Face actúa únicamente como punto de distribución del ejecutable, junto con la release de GitHub y una página de Ko-fi. Su autor es Raphy0218, con diseño y desarrollo atribuidos a Muse AI.

La herramienta resuelve un problema concreto de archivo y automatización de contenido: enumera automáticamente todas las publicaciones de un canal mediante continuation tokens hasta la primera publicación, sin necesidad de hacer scroll en el navegador, y sustituye la cadena de tamaño de las URL de imagen por `=s0` para obtener la resolución original. Incluye deduplicación en tres niveles (URL de imagen, archivo existente y SHA-256), organización en carpetas por canal y por publicación, y exportación de metadatos a `posts.csv` y `posts.json`.

Es relevante para desarrolladores y archivistas que necesitan conservar colecciones de imágenes de comunidades de YouTube de forma reproducible e incremental, con reanudación tras interrupciones, descarga paralela configurable (1 a 64 hilos, 8 por defecto) y una interfaz en 48 idiomas. La versión referenciada en la documentación es la v1.3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (aplicación de escritorio en Rust con GUI sobre egui; no es un modelo de IA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Interfaz en 48 idiomas (detección automática del idioma del sistema y selección manual; archivos JSON editables en `locales/<locale>.json`) |
| Licencia | GPL-3.0 |
| Formato de pesos | No disponible (distribución en ZIP con ejecutables GUI y CLI para Windows, README, LICENSE y locales) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay datos de entrenamiento, dataset ni proceso de ajuste (RLHF, DPO u otros). La aplicación está implementada en Rust y su interfaz gráfica se construye con egui. El componente de enumeración recorre las publicaciones de un canal mediante continuation tokens, lo que permite listar el histórico completo sin simular scroll en un navegador. La descarga obtiene la imagen a resolución original reemplazando el parámetro de tamaño de la URL por `=s0`, y admite publicaciones con varias imágenes y publicaciones compartidas.

El pipeline de deduplicación aplica tres comprobaciones sucesivas: coincidencia de URL de imagen, existencia del archivo en disco y hash SHA-256, de modo que una nueva ejecución solo descarga las publicaciones nuevas. La descarga de archivos de imagen es paralela y ajustable entre 1 y 64 hilos (valor por defecto 8), mientras que la fase de enumeración de publicaciones permanece secuencial. La conversión de formatos de imagen y vídeo emplea rutinas propias en Rust puro para JPG, PNG y WebP, y delega en ffmpeg (con libjxl para JXL) las conversiones a JXL, MP4, MOV, WebM y la conversión de animaciones a GIF.

## Capacidades

- Descarga masiva de imágenes originales de publicaciones de la comunidad de YouTube por canal, con soporte de `@handle`, URL de canal, `UC...`, `/c/`, `/user/` y enlaces con `/posts` o `/community`.
- Enumeración automática hasta la primera publicación del canal mediante continuation tokens.
- Descarga a tamaño original (`=s0`), con soporte de publicaciones con múltiples imágenes y publicaciones compartidas.
- Deduplicación en tres niveles (URL de imagen, archivo existente y SHA-256) y recuperación incremental en reejecuciones.
- Organización por canal y por publicación: `posts.csv` y `posts.json` con la información de cada publicación.
- Recorrido de canales registrados en lote y reanudación tras una interrupción o un reinicio del equipo.
- Descarga paralela configurable de 1 a 64 hilos (por defecto 8); la enumeración se mantiene secuencial.
- Gestión de canales registrados: al introducir un nombre de usuario se obtiene nombre visible, ID de canal, icono y cabecera, y se muestra en una rejilla adaptable al ancho de ventana.
- Vista previa de miniaturas en la GUI y selección de formato de guardado: imágenes estáticas en JPG, PNG, JXL o WebP; animaciones en GIF, MP4, MOV o WebM, con control de calidad de 1 a 100 (por defecto 92).
- Interfaz en 48 idiomas con detección automática del idioma del sistema, archivos de traducción editables y temas claro y oscuro.
- Acceso a publicaciones públicas sin inicio de sesión; campo opcional de cookies en memoria (no se guardan) para publicaciones exclusivas de miembros.
- Ejecutable de línea de comandos incluido, con opción `--lang` para seleccionar el idioma de la interfaz.

## Casos de uso

- Archivado de contenido de comunidades de YouTube: el uso de continuation tokens permite listar y descargar todo el histórico de imágenes de un canal sin intervención manual, lo que resulta adecuado para proyectos de preservación que necesitan copias a resolución original.
- Sincronización incremental de una colección: la deduplicación por URL, archivo y SHA-256 permite reejecutar la herramienta periódicamente y descargar únicamente las publicaciones nuevas, evitando descargas redundantes.
- Extracción de metadatos para análisis posterior: la exportación a `posts.csv` y `posts.json` facilita indexar publicaciones por fecha, canal e identificadores y cruzarlas con herramientas de análisis de datos.
- Automatización en lote de varios canales: el recorrido de canales registrados y la reanudación tras interrupciones o reinicios encajan en procesos largos que corren de noche o en equipos que pueden reiniciarse.
- Digitalización de material gráfico para edición o diseño: la conversión integrada a JPG, PNG, WebP y JXL, y de animaciones a GIF, MP4, MOV o WebM, permite entregar archivos en el formato que requiera el flujo posterior sin herramientas adicionales para los formatos soportados en Rust puro.
- Uso desde scripts y pipelines: el ejecutable CLI incluido, con selección de idioma mediante `--lang`, permite invocar descargas desde scripts de automatización o tareas programadas.
- Flujos con publicaciones exclusivas para miembros: el campo de cookies en memoria permite autenticar la descarga sin persistir credenciales en disco, lo que reduce la exposición de datos de sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; no es un modelo de IA y no requiere GPU para su función principal.
- GPU recomendadas: ninguna. La aplicación es de escritorio y se ejecuta en un equipo Windows con CPU.
- Ejecución en GPU de consumo: no aplica.
- Sistema operativo: Windows (ejecutables GUI y CLI distribuidos en el ZIP `YouTube-Community-Downloader-v1.3.2.zip`).
- Dependencias opcionales: ffmpeg con libjxl para conversiones a JXL, MP4, MOV, WebM y de animaciones a GIF. No se distribuye ffmpeg; debe obtenerse aparte y añadirse al PATH, indicarse en el campo dedicado de la GUI o colocarse junto al ejecutable como `ffmpeg.exe`.
- Opciones de despliegue: ejecución directa del ejecutable GUI o del ejecutable CLI incluido; no se contemplan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles. La descarga admite entre 1 y 64 hilos paralelos para archivos de imagen, con 8 por defecto; la enumeración de publicaciones es secuencial. El rendimiento real depende del ancho de banda y de los límites del servicio.

## Comparativa con modelos similares

| Herramienta | Tipo | Paralelismo | Deduplicación | Formatos de salida | Interfaz | Licencia |
|---|---|---|---|---|---|---|
| YouTube Community Downloader v1.3.2 | Aplicación de escritorio (Rust/egui) para Windows | 1 a 64 hilos (por defecto 8) | URL, archivo y SHA-256 | Original, JPG, PNG, JXL, WebP; GIF, MP4, MOV, WebM | GUI y CLI, 48 idiomas | GPL-3.0 |
| yt-dlp | Herramienta de línea de comandos multiplataforma | No disponible en la información proporcionada | No disponible en la información proporcionada | Según el descargador y ffmpeg | CLI | No disponible en la información proporcionada |
| gallery-dl | Herramienta de línea de comandos para galerías y sitios de imágenes | No disponible en la información proporcionada | No disponible en la información proporcionada | Según el sitio | CLI | No disponible en la información proporcionada |

No se dispone de datos verificados de rendimiento, cobertura de sitios ni licencias de las alternativas en la información proporcionada; la comparativa se limita a los campos indicados.

## Limitaciones y advertencias

- Solo está disponible para Windows; no se distribuyen binarios para Linux ni macOS.
- La licencia GPL-3.0 impone obligaciones de copyleft: la redistribución de la aplicación o de versiones modificadas debe respetar los términos de la GPL-3.0.
- La descarga depende de la estructura interna de las URL e interfaces de YouTube, por lo que los cambios del servicio pueden romper la enumeración o la obtención a tamaño original.
- En el apartado de formatos de guardado, el texto de la documentación disponible queda truncado, por lo que pueden existir detalles no recogidos sobre la conversión y el comportamiento ante fallos.
- La conversión a JXL y a formatos de vídeo depende de ffmpeg con libjxl; sin él se guarda el formato original, con el riesgo de ocupar más espacio o de no disponer del formato esperado.
- La salida RTL (árabe y hebreo), las ligaduras de lenguas indias y las combinaciones de marcas del tailandés pueden renderizarse de forma incorrecta en la GUI por limitaciones de egui; los textos de los archivos de traducción sí son correctos.
- Los mensajes de registro dinámicos durante la descarga pueden aparecer en japonés aunque se haya seleccionado otro idioma de interfaz.
- Las cookies de acceso a publicaciones de miembros se mantienen solo en memoria, pero su uso puede entrar en conflicto con los términos de servicio de YouTube y con la normativa de derechos de autor del contenido descargado; el usuario es responsable del uso final.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso o validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Raphy0218/YouTube-Community-Downloader
- Release v1.3.2 en GitHub: https://github.com/Raphy0218/YouTube-Community-Downloader/releases/tag/v1.3.2
- Página de Ko-fi con el paquete: https://ko-fi.com/s/5a23b24449
- Descarga de ffmpeg: https://ffmpeg.org/download.html
