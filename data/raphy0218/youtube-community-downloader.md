# Raphy0218/YouTube-Community-Downloader

## Resumen

YouTube Community Downloader es una aplicación de escritorio para Windows, escrita en Rust con la librería egui, que descarga de forma masiva las imágenes publicadas en las pestañas de comunidad y publicaciones de los canales de YouTube, a tamaño original y organizadas por canal. El autor es Raphy0218, con desarrollo y diseño atribuidos a Muse AI, y la distribución se realiza a través de un repositorio de GitHub, Hugging Face y Ko-fi (versión 1.3.1).

Pese a estar alojado en Hugging Face con etiquetas propias de un modelo, el proyecto no es un modelo de inteligencia artificial: no contiene pesos, no tiene arquitectura de red neuronal ni pipeline declarado, y el tamaño del repositorio es de 0.0 GB. Su relevancia es, por tanto, de utilidad práctica para tareas de extracción y archivado de contenido de comunidades de YouTube, no como componente de inferencia.

La aplicación destaca por su motor de enumeración mediante continuation token (sin necesidad de hacer scroll en el navegador), la obtención de imágenes a resolución nativa sustituyendo el parámetro de tamaño por `=s0`, la deduplicación en tres niveles (URL de imagen, archivo existente y SHA-256) y una interfaz traducida a 48 idiomas con detección automática del idioma del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicación de escritorio (Rust / egui), no es un modelo de IA |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 48 idiomas de interfaz (japonés, inglés, chino simplificado y tradicional, hindi, español, árabe, francés, bengalí, portugués, ruso, urdu, indonesio, alemán, maratí, telugu, turco, tamil, vietnamita, coreano, persa, hausa, suajili, italiano, guyaratí, canarés, tailandés, amárico, pastún, birmano, malabar, odia, ucraniano, sundanés, malayo, polaco, neerlandés, rumano, griego, checo, húngaro, sueco, hebreo, danés, finés, noruego bokmål, filipino y javanés) |
| Licencia | GPL-3.0 |
| Formato de pesos | No disponible (el repositorio contiene ejecutables y archivos de distribución, no pesos) |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal. El proyecto es una aplicación de escritorio nativa para Windows implementada en Rust sobre egui, con dos ejecutables en la distribución (GUI y CLI), archivos de traducción en formato JSON por locale (`locales/<locale>.json`) y un archivo de estado persistido en `%APPDATA%\YouTubeCommunityDownloader\state.json`.

Los componente técnicos destacables son: enumeración de publicaciones mediante continuation token, recorriendo desde la primera publicación del canal sin interacción con el navegador; sustitución del parámetro de tamaño de la URL por `=s0` para obtener la imagen a tamaño original, con soporte para publicaciones con varias imágenes y publicaciones compartidas; deduplicación en tres niveles (URL de imagen, archivo ya existente y hash SHA-256) que permite reejecuciones incrementales; descarga paralela configurable de 1 a 64 hilos para archivos de imagen (por defecto 8), manteniendo la enumeración en serie; y conversión de formato con dos vías: JPG, PNG y WebP en Rust puro (sin dependencias externas) y JXL, MP4, MOV, WebM y animaciones a GIF mediante ffmpeg con libjxl.

## Capacidades

- Descarga masiva de imágenes de publicaciones de comunidad de YouTube por canal, con resolución original.
- Enumeración completa de publicaciones mediante continuation token, sin scroll manual.
- Soporte de publicaciones con múltiples imágenes y publicaciones compartidas.
- Deduplicación en tres niveles y recuperación diferencial en reejecuciones.
- Reanudación tras interrupción o reinicio del equipo.
- Recorrido por lotes de canales registrados, con agrupación en carpetas por canal y subcarpetas por publicación cuando hay dos o más imágenes.
- Exportación de metadatos de las publicaciones a `posts.csv` y `posts.json`.
- Interfaz gráfica con listado de miniaturas, cuadrícula adaptable al ancho de ventana y temas claro y oscuro.
- Selección de formato de guardado para imágenes estáticas (original, JPG, PNG, JXL, WebP) y animaciones (original, GIF, MP4, MOV, WebM), con control de calidad de 1 a 100 (por defecto 92).
- Campo opcional de cookies para publicaciones exclusivas de miembros, mantenido solo en memoria y sin persistencia.
- Interfaz y mensajes de CLI en 48 idiomas, con detección automática del idioma del sistema operativo y archivos de traducción editables.
- Versión CLI incluida en la misma distribución.
- No dispone de generación de texto, razonamiento, código, visión por computador como modelo, tool calling, agentes ni razonamiento multi-paso: no es un modelo de IA y no ofrece esas capacidades.

## Casos de uso

- Archivado de comunidades de creadores: enumerar un canal completo y descargar todas las imágenes de sus publicaciones a tamaño original, evitando la pérdida de contenido cuando las publicaciones antiguas dejan de ser accesibles desde la interfaz web.
- Investigación de medios y análisis de contenido: recopilar un corpus de imágenes por canal con metadatos en `posts.csv` y `posts.json` para estudios de difusión, análisis visual o seguimiento de campañas, gracias a la organización por canal y publicación.
- Monitorización incremental de publicaciones: programar ejecuciones periódicas sobre una lista de canales y aprovechar la deduplicación por URL, archivo y SHA-256 para obtener solo el material nuevo.
- Preservación en archivo digital: convertir las imágenes a formatos de almacenamiento eficiente (JXL con ffmpeg, o WebP desde la conversión integrada) y registrar el hash SHA-256 de cada archivo para verificación de integridad.
- Gestión de material para edición de vídeo: descargar las imágenes en resolución nativa y convertirlas a formatos de vídeo (MP4, MOV, WebM) o GIF para su uso en piezas audiovisuales, con control de calidad.
- Extracción de material de publicaciones para miembros: usando el campo de cookies en memoria, acceder a publicaciones restringidas del propio usuario autorizado, sin almacenar credenciales en disco.
- Operación mediante CLI en entornos automatizados: integrar el ejecutable de línea de comandos en scripts o tareas programadas con selección de idioma (`--lang`) para ejecuciones desatendidas.
- Localización de la interfaz para comunidades no anglófonas: personalizar los archivos `locales/<locale>.json` para corregir o adaptar los textos de la interfaz y del CLI a terminología propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplica, ya que no se trata de un modelo de IA con métricas de evaluación asociadas.

## Requisitos de hardware

- Sistema operativo: Windows (la distribución está orientada a Windows, con ejecutables de GUI y CLI).
- GPU: no requiere GPU. No hay dependencia de aceleración por hardware ni requisitos de CUDA o ROCm.
- VRAM: no aplica.
- Almacenamiento: variable en función del número de imágenes y del formato de guardado; el repositorio publicado ocupa 0.0 GB.
- Dependencia externa opcional: ffmpeg con libjxl para las conversiones a JXL, MP4, MOV, WebM y animaciones a GIF. ffmpeg no se incluye en la distribución; el autor recomienda obtenerlo en https://ffmpeg.org/download.html y añadirlo al PATH, indicar su ruta en la interfaz gráfica o colocarlo junto al ejecutable.
- Paralelismo configurable: de 1 a 64 descargas concurrentes de imagen (por defecto 8), lo que permite aprovechar conexiones y discos sin requerimientos de hardware específicos.
- Opciones de despliegue: aplicación de escritorio portable con ejecutables proporcionados en un ZIP, además de la versión CLI. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El rendimiento depende de la red, del límite de hilos configurado y de la velocidad de disco.

## Comparativa con modelos similares

No aplica comparación con modelos de IA. A modo de referencia funcional frente a otras herramientas de descarga de contenido de YouTube:

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| YouTube Community Downloader | Aplicación de escritorio (Rust/egui) | Imágenes de publicaciones de comunidad, enumeración automática y deduplicación | GPL-3.0 | GitHub Releases, Hugging Face, Ko-fi (v1.3.1) |
| yt-dlp | Herramienta de línea de comandos | Descarga general de vídeos, audio, subs de YouTube y otras plataformas; las imágenes de comunidad no son su foco principal | Unlicense | Repositorio público y gestores de paquetes |
| Descargadores de imágenes de navegador | Extensiones de navegador | Captura de imágenes de la página | Variable | Tiendas de extensiones |

No se dispone de datos de rendimiento comparados para el resto de herramientas en la información disponible.

## Limitaciones y advertencias

- No es un modelo de inteligencia artificial: no tiene parámetros, contexto, cuantizaciones ni capacidad de inferencia. La ficha se publica por su aparición en Hugging Face con etiquetas afines a modelos.
- Licencia GPL-3.0: cualquier redistribución o integración derivada debe respetar los términos copyleft de la GPL versión 3, incluida la disponibilidad del código fuente.
- Acceso a contenido: las publicaciones públicas funcionan sin inicio de sesión; las publicaciones exclusivas de miembros requieren aportar cookies propias, que se mantienen solo en memoria y no se guardan en disco.
- Dependencia de una plataforma propietaria: la fiabilidad depende de la estructura interna de YouTube, su comportamiento puede cambiar sin aviso y provocar fallos en la enumeración o en la construcción de URL.
- Enumeración en serie: aunque las descargas de imagen son paralelas, el listado de publicaciones es secuencial, lo que limita la velocidad en canales con muchas publicaciones.
- Conversión con ffmpeg: las conversiones a JXL, MP4, MOV, WebM y la generación de GIF desde animaciones requieren ffmpeg con libjxl; si falta o falla, se guarda el formato original y se registra una advertencia.
- Formato de distribución de la versión descrita: el README menciona un ZIP v1.3.1 con ejecutables GUI y CLI, README, LICENSE y locales; no se especifican requisitos mínimos de versión de Windows.
- Limitaciones de representación de textos en la interfaz: por las restricciones de egui, la disposición de derecha a izquierda (árabe y hebreo), las ligaduras de escrituras índicas y las marcas combinantes del tailandés pueden mostrarse incorrectamente aunque el texto de los archivos de traducción sea correcto. En ausencia de fuentes del sistema, algunos caracteres pueden aparecer como cuadros.
- Algunos mensajes dinámicos del registro de descarga pueden aparecer en japonés aunque la interfaz esté en otro idioma.
- Sesgos: no aplica como modelo de IA.
- Riesgo de alucinación: no aplica.
- El proyecto se encuentra en fase temprana de difusión (0 descargas y 0 me gusta en el momento de la consulta), por lo que la madurez y el soporte de la comunidad no están contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/Raphy0218/YouTube-Community-Downloader
- GitHub Releases v1.3.1: https://github.com/Raphy0218/YouTube-Community-Downloader/releases/tag/v1.3.1
- Ko-fi (distribución): https://ko-fi.com/s/5a23b24449
- Descarga de ffmpeg: https://ffmpeg.org/download.html
