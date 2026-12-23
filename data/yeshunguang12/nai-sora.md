# yeshunguang12/NAI-SORA

## Resumen
NAI-SORA (distribuido bajo el nombre NAPIS) no es un modelo de lenguaje, sino un paquete de software de escritorio para Windows 10/11 orientado a la generacion de imagenes con NovelAI. El repositorio de Hugging Face, de 7,6 GB, contiene la distribucion NAPIS.zip (unos 360 MB) junto con modelos auxiliares propios: un motor de deteccion de partes para censura e inpainting, un escalador 2x y un diccionario de etiquetas en coreano. El autor es el usuario yeshunguang12.

El problema que resuelve es la gestion del flujo de trabajo de prompts para NovelAI: ensamblado de bloques (personaje, pose, vestuario, cuerpo, estado, expresion), validacion en tiempo real de la sintaxis de etiquetas, limites de tokens y conflictos, generacion con inpainting y outpainting, escalado, censura automatica y borrado de metadatos EXIF. La generacion de imagenes propiamente dicha se delega en la API de NovelAI mediante un token persistente del usuario; el resto de procesos (escalado, censura, inpainting asistido) se ejecuta localmente.

Es relevante para desarrolladores que necesiten automatizar pipelines de generacion de imagenes con NovelAI desde escritorio, con interfaz local, acceso desde movil por Wi-Fi o Tailscale y un diccionario de etiquetas Danbooru traducido al coreano exportable a CSV. La model card esta integramente en coreano y el publico objetivo es la comunidad coreana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (aplicacion de escritorio; los modelos incluidos son de deteccion de partes y escalado) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (limite de prompt de NovelAI: 1470 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (interfaz y diccionario de etiquetas) |
| Licencia | NAPIS (licencia propia, campo `license: other`) |
| Formato de pesos | ONNX (tag del repositorio) |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura de los modelos incluidos en la distribucion. La model card indica que NAPIS ha entrenado directamente los modelos y diccionarios que distribuye: un motor para reconocimiento de partes en censura e inpainting, un escalador 2x y un diccionario de etiquetas en coreano. El modelo de seleccion de partes para inpainting es SAM 2.1, que se descarga aparte desde la ventana de descarga de modelos. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste.

La aplicacion en si es un cliente de escritorio con servidor local en 127.0.0.1, empaquetado con Python embebido y Microsoft Edge WebView2, sin dependencias externas de instalacion. La generacion de imagenes se realiza llamando a la API de NovelAI; el resto de funciones (escalado, censura, borrado de EXIF) corren en local.

## Capacidades
- Ensamblado de prompts por bloques: mas de 200 poses con composicion e iluminacion asociadas, vestuario, cuerpo, estado y expresion, con separacion automatica entre campos principal, personaje y personaje masculino de NovelAI.
- Validacion en tiempo real: formato de comas y pesos (`1.2::etiqueta ::`), orden de bloques, bloques faltantes o duplicados, conflictos entre vestuario y cuerpo, conflictos de fondo y hora del dia, etiquetas inexistentes en Danbooru y aviso al superar el limite de 1470 tokens.
- Autocompletado y tarjetas de informacion de etiquetas en ingles y coreano, busqueda de artistas tras `artist:`.
- Comodines (`<A|B>`, `__lista__`) para variar color o accesorios en cada generacion.
- Generacion con NovelAI: control de tamano, pasos, sampler y semilla, visualizacion de imagenes intermedias, inpainting con seleccion automatica de zona, outpainting, redibujado, modo referencia y generacion automatica por rangos compatibles.
- Diccionario de etiquetas Danbooru con busqueda en coreano y por consonantes iniciales, conversion de frases en coreano a etiquetas, exportacion a CSV.
- Escalado 2x por GPU, censura automatica por partes con mosaico, desenfoque o caja, y generacion de copias sin EXIF.
- Acceso desde movil por la misma red Wi-Fi o por Tailscale, con emparejamiento por QR y aprobacion manual en el PC.
- Actualizacion incremental firmada desde el propio repositorio de Hugging Face.

## Casos de uso
- Automatizacion de generacion de ilustraciones con NovelAI: el usuario define rangos de personaje, estilo, pose, vestuario, expresion y fondo, y la aplicacion encadena combinaciones compatibles sin intervencion manual, aprovechando la validacion previa para evitar prompts invalidos.
- Produccion de contenido para comunidades de arte: el ensamblado por bloques con mas de 200 poses y la separacion automatica entre campos de personaje y personaje masculino reduce errores de sintaxis en prompts largos y acelera la iteracion.
- Pipelines de moderacion y anonimizacion: el motor local de deteccion de partes permite aplicar censura por mosaico, desenfoque o caja a lotes de imagenes, y el borrado de EXIF elimina prompts y ajustes antes de publicar.
- Reescalado por lotes: el escalador 2x local procesa carpetas completas de imagenes sin enviar datos a servicios externos, util para preparar material de impresion o galerias de alta resolucion.
- Creacion de diccionarios de etiquetas para terceros: la exportacion a CSV del diccionario coreano-ingles permite alimentar el autocompletado de ComfyUI u otras herramientas en el mismo equipo.
- Acceso remoto desde movil: con Tailscale, un artista puede lanzar generaciones y consultar el historial desde el telefono usando el PC como backend, sin abrir puertos en el router.
- Integracion en flujos de trabajo de escritorio con multiples cuentas de NovelAI: la gestion de varios tokens persistentes en una sola linea y el cambio automatico de cuenta facilitan el reparto de cuotas de Anlas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El escalado 2x y la censura se ejecutan en GPU local, pero la model card no especifica requisitos minimos de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la model card solo indica que el escalado usa la tarjeta grafica.
- Sistema operativo: Windows 10 y Windows 11 (la model card menciona tambien macOS en el contexto del envio de telemetria, pero la instalacion descrita es para Windows).
- Requisitos de software: Microsoft Edge WebView2 (incluido en Windows 11); Python va embebido en la distribucion.
- Opciones de despliegue: aplicacion de escritorio NAPIS.exe (o `program\NAPIS.bat`), con servidor local en 127.0.0.1 y acceso remoto opcional por Wi-Fi o Tailscale. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La generacion depende de la API de NovelAI y del plan de cuenta (Anlas).

## Comparativa con modelos similares
No disponible. NAI-SORA es un paquete de aplicacion de escritorio para NovelAI, no un modelo de lenguaje ni un modelo de difusion publicable, por lo que no hay alternativas directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Contenido para adultos: la model card advierte explicitamente de que incluye contenido sexual y de que solo deben usarlo personas adultas; el repositorio esta etiquetado como `not-for-all-audiences`.
- Dependencia de NovelAI: la generacion de imagenes requiere un token persistente de NovelAI y consume Anlas segun el plan; sin token solo funcionan el escalado y la censura.
- Licencia NAPIS: es una licencia propia (`license: other`, `license_name: napis`) cuyos terminos completos no aparecen en la informacion proporcionada; antes de un uso comercial o de redistribucion hay que consultar el texto integro de la licencia.
- Idioma: la interfaz, la documentacion y el diccionario estan en coreano; no se indica soporte para otros idiomas de interfaz.
- Privacidad y telemetria: la aplicacion envia un identificador aleatorio, tipo de notificacion, nombre de version y sistema operativo a un servidor de conteo de uso al arrancar y una vez al dia; tambien consulta Danbooru al usar la funcion de relleno de apariencia.
- Modelos de terceros: SAM 2.1 se descarga por separado y tiene su propia licencia, consultable en la ventana de informacion de NAPIS.
- Sin datos de rendimiento: no hay benchmarks ni metricas de calidad publicadas para los modelos propios incluidos.
- Alcance del recuento de parametros sin verificar: el tamano del repositorio (7,6 GB) no debe usarse para inferir el tamano de los pesos ni los requisitos de VRAM.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/yeshunguang12/NAI-SORA
- Descarga de NAPIS.zip: https://huggingface.co/datasets/yeshunguang12/NAI-SORA/resolve/main/NAPIS.zip
