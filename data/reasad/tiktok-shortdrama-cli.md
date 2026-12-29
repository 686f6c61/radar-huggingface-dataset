# REasad/tiktok-shortdrama-cli

## Resumen

TikTok Short Drama CLI es una herramienta de linea de comandos escrita en Python, publicada por el usuario REasad en Hugging Face bajo licencia MIT, que permite escanear y descargar series de TikTok Short Drama a partir de la API interna `/api/drama/episode/item_list/`. No es un modelo de inteligencia artificial ni un conjunto de pesos: es un repositorio de codigo con un extractor, un gestor de cookies y un descargador que se ejecuta de forma independiente con Python 3.10 o superior y `ffmpeg` instalado en el `PATH`.

La utilidad principal es la resolucion de multiples formatos de enlace de TikTok (episodios de short drama, listas paginadas, IDs numericos, videos de usuario, colecciones y enlaces cortos) combinada con un mecanismo de reintento con cookies propias cuando la plataforma exige inicio de sesion. Acepta cookies en formato Netscape `cookies.txt`, exportaciones JSON y cabeceras HTTP `Cookie:` en crudo, ademas de la lectura directa desde navegadores locales.

Su relevancia en el momento de su publicacion (29 de diciembre de 2026) es limitada en terminos de inteligencia artificial, ya que el repositorio no contiene pesos, arquitectura de red neuronal ni datos de entrenamiento; su interes se centra en la automatizacion de descargas de contenido en formato video y audio con fusion sin perdida mediante `ffmpeg`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herramienta CLI en Python; no es un modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene scripts Python, no pesos) |

## Arquitectura y entrenamiento

El repositorio no implementa una arquitectura de red neuronal ni ha sido entrenado con conjuntos de datos. Se compone de cuatro modulos Python: `download_tiktok_drama.py` (punto de entrada de la CLI), `tiktok_shortdrama.py` (extractor, gestor de cookies y descargador), `config.py` (cargador de configuracion minima) y `utils.py` (registro de eventos, saneamiento de nombres de fichero y utilidades de formato). Incluye una suite de pruebas unitarias con `pytest` en `tests/test_tiktok_shortdrama.py`.

El flujo tecnico se basa en consultar el endpoint `/api/drama/episode/item_list/` de TikTok para obtener metadatos y listas paginadas de episodios, resolver distintos patrones de URL (episodios de short drama, listas con `dramaID`, IDs numericos, videos de usuario, colecciones y enlaces cortos `vm.tiktok.com`, `vt.tiktok.com` y `/t/...`) y descargar los ficheros multimedia. Cuando la peticion anonima falla con `No video formats found`, HTTP `401`/`403` o codigos de estado de autenticacion, se reintenta con las cookies del usuario y se mantienen activas durante el resto de la ejecucion. Las cookies JSON se convierten a un fichero temporal con permisos `0600` que se elimina al terminar. No se aplica ninguna tecnica de aprendizaje automatico.

## Capacidades

- Escaneo de metadatos completos de series de short drama y listas de episodios paginadas desde la API interna de TikTok.
- Resolucion de multiples formatos de enlace: `/shortdrama/episode/<id>/<ep>`, `/shortdrama?...dramaID=<id>`, IDs numericos de drama, `/@user/video/<id>`, `/@user/collection/<title>-<id>` y enlaces cortos `vm.tiktok.com`, `vt.tiktok.com` y `/t/...`.
- Reintento automatico con cookies propias cuando TikTok requiere inicio de sesion, con opcion `--always-cookies` para enviarlas desde el primer intento.
- Aceptacion de tres formatos de cookie: `cookies.txt` de Netscape, exportacion JSON de array de cookies y cabecera HTTP `Cookie:` en crudo.
- Lectura directa de cookies desde navegadores locales con `--cookies-from-browser chrome|firefox|edge|brave|chromium`.
- Descubrimiento automatico de cookies mediante la variable de entorno `TIKTOK_COOKIES_FILE`, la clave `tiktok_cookies_file` en `config.json` o ficheros `data/tiktok_cookies.txt`, `tiktok_cookies.txt` y `cookies.txt`.
- Seleccion de episodios por rango (`--episodes 1-10,15,20-25` o `all`), numero maximo (`--limit`), calidad (`best`, `1080`, `720`, `480`, `worst`) y descarga solo de audio (`--audio-only` en MP3).
- Fusion sin perdida de episodios MP4 con `ffmpeg` (`--merge`).
- Omision de episodios ya descargados y generacion de `series_manifest.json`.
- Salida legible por maquina en JSON (`--json`), retardo configurable entre episodios (`--delay`, por defecto 1,0 s) y soporte de proxy HTTP/SOCKS (`--proxy`).
- No implementa evasion de DRM, paywalls ni CAPTCHA o retos de verificacion: los episodios bloqueados o protegidos se informan y se omiten.

## Casos de uso

- Automatizacion de archivo personal de series de short drama: la CLI escanea la lista completa de episodios desde el endpoint `/api/drama/episode/item_list/` y descarga los rangos indicados (`--episodes`), manteniendo un `series_manifest.json` que evita repetir descargas en ejecuciones sucesivas.
- Procesamiento de audio para analisis posterior: con `--audio-only` se extrae unicamente el MP3 de cada episodio, lo que reduce el ancho de banda y el espacio en disco antes de aplicar transcripcion o analisis de sentimiento en un pipeline separado.
- Consolidacion de series en un unico fichero: `--merge` invoca `ffmpeg` para unir los episodios MP4 sin recomprimir, util para revision continua o para subir la serie a un reproductor con un solo archivo.
- Integracion en scripts y flujos de trabajo automatizados: `--json` emite salida legible por maquina y `--info`/`--dry-run` permite listar metadatos sin descargar, lo que facilita encadenar la herramienta con tareas programadas (cron, CI) y comprobar la disponibilidad de nuevos episodios.
- Gestion de sesiones autenticadas en entornos controlados: el descubrimiento automatico de cookies (`TIKTOK_COOKIES_FILE`, `config.json` o ficheros locales) y `--cookies-from-browser` simplifican el uso en maquinas personales sin exponer secretos en la linea de comandos; `--check-cookies` valida el fichero sin imprimir valores sensibles.
- Descarga en entornos con restricciones de red: la opcion `--proxy` permite enrutar las peticiones a traves de un proxy HTTP o SOCKS, y `--delay` (por defecto 1,0 s) espacia las peticiones para reducir la probabilidad de limitacion de tasa.
- Auditoria de colecciones de usuario: el soporte de `/@user/collection/<title>-<id>` y `/@user/video/<id>` permite inventariar colecciones concretas antes de decidir que episodios descargar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es una herramienta CLI en Python sin inferencia de modelos.
- Software necesario: Python 3.10 o superior y `ffmpeg` disponible en el `PATH` para remuxing y fusion de MP4.
- Dependencias Python instaladas con `pip install -r requirements.txt` (el listado de paquetes no se detalla en la informacion disponible).
- Almacenamiento: proporcional al numero y calidad de los episodios descargados; no se publican cifras concretas por episodio.
- Red: conexion HTTPS a TikTok y, opcionalmente, un proxy HTTP/SOCKS configurado con `--proxy`.
- Latencia y throughput: no disponibles; dependen de la red, del retardo configurado con `--delay` (1,0 s por defecto) y de las limitaciones de tasa del servidor.

## Comparativa con modelos similares

No se dispone de comparativas dentro de la informacion proporcionada. La herramienta pertenece a la categoria de descargadores de video de TikTok en linea de comandos; el repositorio no incluye comparaciones con alternativas como `yt-dlp` ni con otros proyectos similares, por lo que no se pueden aportar datos objetivos de parametros, contexto, rendimiento o disponibilidad relativa.

## Limitaciones y advertencias

- No es un modelo de IA: no ofrece generacion de texto, razonamiento, codigo, vision ni ninguna capacidad de inferencia; cualquier evaluacion como modelo de lenguaje carece de sentido.
- La licencia MIT permite uso comercial, modificacion y redistribucion, pero el autor incluye un descargo de responsabilidad que exige usar la herramienta solo con contenido para el que se tenga permiso de descarga.
- Restricciones legales y de terminos de servicio: la descarga automatizada de contenido de TikTok puede entrar en conflicto con los terminos de la plataforma y con derechos de autor; el usuario asume la responsabilidad.
- Riesgo de seguridad con cookies: el aviso del autor indica explicitamente que no se deben compartir ni subir a repositorios los ficheros `cookies.txt`; las cookies JSON se convierten a un temporal con permisos `0600` que se borra al salir, pero las copias del usuario siguen siendo sensibles.
- No evade DRM, paywalls, CAPTCHA ni retos de verificacion: los episodios bloqueados o protegidos se notifican y se omiten, lo que limita el acceso a contenido restringido.
- Dependencia de la API interna de TikTok: los cambios en `/api/drama/episode/item_list/` o en los formatos de URL pueden romper la herramienta sin aviso.
- Ausencia de datos de idiomas, rendimiento y pruebas de carga: no se han publicado metricas de fiabilidad, tasa de exito de descarga ni comportamiento bajo limitacion de tasa.
- Soporte de plataformas no especificado: la informacion disponible no detalla sistemas operativos probados ni el contenido de `requirements.txt`.
- Actividad del repositorio: 0 descargas y 0 likes en el momento de la consulta, con creacion y ultima actualizacion el mismo dia (29 de diciembre de 2026), lo que indica un proyecto sin validacion externa ni mantenimiento observado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/REasad/tiktok-shortdrama-cli
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios adicionales ni demos.
