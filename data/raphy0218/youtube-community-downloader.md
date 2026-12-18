# Raphy0218/YouTube-Community-Downloader

## Resumen

Raphy0218/YouTube-Community-Downloader no es un modelo de inteligencia artificial, sino una aplicacion de escritorio para Windows escrita en Rust con la libreria de interfaz grafica egui. Su funcion es descargar de forma masiva las imagenes a tamano original de las publicaciones comunitarias (pestana Posts) de YouTube, canal por canal, recorriendo automaticamente todo el historial mediante los tokens de continuacion de la API interna de YouTube (Innertube).

El proyecto se distribuye a traves de un repositorio de Hugging Face con 0 GB de contenido y sin peso de modelo, lo que confirma que se trata de un artefacto de software y no de pesos entrenados. Incluye interfaz grafica con vista de miniaturas, interfaz de linea de comandos (CLI), soporte para 48 idiomas, deduplicacion en tres niveles (URL, archivo existente y SHA-256) y opciones de conversion de formato mediante ffmpeg.

Su relevancia no proviene de capacidades de IA, sino de la automatizacion de un flujo de extraccion de datos que normalmente requiere desplazamiento manual en el navegador. La ficha se redacta siguiendo la estructura solicitada, indicando explicitamente "no disponible" en todos los campos propios de un modelo de lenguaje que no aplican a este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion de escritorio (Rust / egui), no es un modelo de IA |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 48 idiomas en la interfaz (GUI y CLI), con deteccion automatica del idioma del sistema |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de 0.0 GB; distribucion como ejecutable `youtube-community-downloader.exe` y archivos `locales/*.json`) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El artefacto es una aplicacion nativa de Windows desarrollada en Rust con egui como framework de interfaz. El mecanismo de extraccion se basa en la API interna de YouTube (Innertube): la aplicacion sigue los tokens de continuacion (`continuation token`) que genera la pestana de publicaciones comunitarias, replicando el mismo recorrido que el cargador por desplazamiento del navegador, pero sin necesidad de interaccion manual.

El procesamiento de imagenes sustituye el parametro de tamano de la URL del recurso (por ejemplo `=s640-c-fcrop64=...`) por `=s0` para obtener la resolucion original. La deduplicacion se realiza en tres niveles: URL de imagen, archivo ya existente en disco y hash SHA-256. Las conversiones de formato se reparten entre codigo Rust embebido (JPG, PNG y WebP estatico) y ffmpeg externo con libjxl (JXL, MP4, MOV, WebM y conversion de animaciones a GIF). El estado y las preferencias se persisten en `%APPDATA%\YouTubeCommunityDownloader\state.json`.

## Capacidades

- Descarga masiva de imagenes a tamano original de publicaciones comunitarias de YouTube, canal por canal.
- Enumeracion automatica del historial completo mediante tokens de continuacion, sin desplazamiento del navegador.
- Soporte de publicaciones con varias imagenes y de publicaciones compartidas.
- Deduplicacion en tres niveles (URL, archivo existente, SHA-256) para descargas diferenciales en ejecuciones repetidas.
- Organizacion por carpetas de canal (`Nombre [ChannelID]`) y exportacion de metadatos a `posts.csv` y `posts.json`.
- Recorrido por lotes de canales suscritos y reanudacion tras interrupcion o reinicio del equipo.
- Interfaz grafica con lista de miniaturas, temas claro y oscuro, y selector de formato de guardado.
- Formatos de imagen estatica: original, JPG, PNG, JXL y WebP; formatos de animacion: original, GIF, MP4, MOV y WebM, con control de calidad de 1 a 100.
- Interfaz en 48 idiomas con archivos de traduccion editables (`locales/<locale>.json`) y deteccion automatica del idioma del sistema operativo.
- Campo opcional de cookie de sesion para publicaciones solo visibles con sesion iniciada (miembros); la cookie se mantiene unicamente en memoria.
- Incluye version CLI con el parametro `--lang` para seleccionar idioma.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Archivado de artefactos visuales de creadores: un investigador o periodista puede recopilar todas las imagenes publicadas en la pestana de comunidad de un canal concreto en una sola ejecucion, conservando la resolucion original y los metadatos en CSV/JSON.
- Monitorizacion periodica de canales: gracias a la deduplicacion por SHA-256 y a la comprobacion de archivos existentes, se puede programar una ejecucion semanal que solo descargue las publicaciones nuevas.
- Analisis de campanas de marketing en YouTube: extraer imagenes de anuncios y publicaciones de comunidad de varios canales para su posterior clasificacion o estudio visual.
- Preservacion de contenido efimero: las publicaciones comunitarias pueden eliminarse o editarse; la herramienta permite conservar copias locales de las imagenes antes de que desaparezcan.
- Flujos de trabajo con formatos ligeros: conversion a WebP o JPG con calidad configurable para reducir el espacio en disco en archivos de gran volumen, o a MP4/WebM para animaciones.
- Integracion en pipelines de datos: la CLI permite invocar descargas desde scripts o tareas programadas, generando `posts.csv` y `posts.json` como salida estructurada para su ingesta posterior.
- Uso en entornos con varios idiomas: la interfaz traducida a 48 idiomas y los archivos de traduccion editables facilitan su despliegue en equipos internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de una aplicacion de escritorio y no de un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No requiere GPU ni VRAM: es una aplicacion de escritorio para Windows.
- CPU y memoria: no se especifican requisitos minimos en la informacion disponible.
- Almacenamiento: depende del volumen de imagenes descargadas; el repositorio en Hugging Face ocupa 0.0 GB.
- Dependencia opcional: ffmpeg con libjxl para las conversiones a JXL, MP4, MOV, WebM y GIF; sin el, la aplicacion guarda en el formato original y registra un aviso.
- Despliegue: ejecutable `youtube-community-downloader.exe` con la carpeta `locales/` adjunta; no aplican opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependen de la red y del numero de publicaciones por canal.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye herramientas comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no ejecuta codigo ni procesa lenguaje natural.
- Licencia no disponible en la informacion proporcionada; conviene verificar los terminos antes de un uso comercial o de redistribucion.
- La extraccion depende de la API interna de YouTube (Innertube); cambios en esa API pueden romper la funcionalidad.
- El acceso a publicaciones solo visibles con sesion iniciada requiere pegar manualmente una cookie; la cookie se mantiene en memoria y no se guarda en disco, pero su uso conlleva riesgos de seguridad si se maneja en equipos compartidos.
- Limitaciones de renderizado de texto en la interfaz: por las restricciones de egui, los textos en escrituras de derecha a izquierda (arabe, hebreo), las ligaduras de escrituras indias y las combinaciones del tailandes pueden mostrarse con orden o forma incorrectos.
- Algunos mensajes dinamicos del registro de descarga pueden aparecer en japones aunque la interfaz este en otro idioma.
- La conversion a JXL y a formatos de video requiere ffmpeg con libjxl; sin el, la salida queda en el formato original con un aviso en el registro.
- La vista de miniaturas no previsualiza JXL, MP4, MOV ni WebM; muestra una etiqueta de formato en su lugar.
- El repositorio figura con 0 descargas y 0 likes, sin fecha de validacion adicional ni documentacion de soporte fuera de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Raphy0218/YouTube-Community-Downloader
- Descarga de ffmpeg (dependencia opcional): https://ffmpeg.org/download.html
