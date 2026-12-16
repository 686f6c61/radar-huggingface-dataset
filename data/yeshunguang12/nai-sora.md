# yeshunguang12/NAI-SORA

## Resumen

NAI-SORA (publicado bajo el nombre NAPIS) no es un modelo de lenguaje, sino un paquete de software de escritorio para Windows orientado a la generacion de imagenes con NovelAI. Lo desarrolla el usuario yeshunguang12 y se distribuye a traves de Hugging Face como un archivo comprimido (NAPIS.zip, unos 360 MB) que contiene una aplicacion con interfaz grafica, plantillas de prompts, un diccionario de etiquetas de Danbooru en coreano y varios modelos locales auxiliares (motor de censura, escalador 2x y diccionario de etiquetas).

El repositorio pesa 7,2 GB e incluye etiquetas ONNX, lo que sugiere que los modelos auxiliares se distribuyen en formato ONNX. La aplicacion permite ensamblar prompts por bloques (personaje, pose, vestuario, cuerpo, estado, expresion), validarlos en tiempo real contra limites de tokens de NovelAI (1470 tokens en el prompt positivo) y lanzar la generacion a traves de la API de NovelAI con un token de usuario. Las tareas de escalado, censura y borrado de metadatos EXIF se ejecutan localmente en el PC.

Es relevante para quienes trabajan con flujos de generacion de imagenes asistida por prompts estructurados y quieran una herramienta de escritorio que combine validacion de etiquetas, diccionario multilingue (coreano-ingles) y postprocesado local, aunque su ambito es acotado y no constituye un modelo fundacional reutilizable como libreria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (aplicacion de escritorio; modelos auxiliares en ONNX) |
| Parametros totales | no disponible (el recuento del repo no es verificable y no debe inferirse) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (limite operativo de NovelAI: 1470 tokens en prompt positivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (etiquetas y UI); prompts en ingles para Danbooru/NovelAI |
| Licencia | NAPIS (license_name: napis, license: other) |
| Formato de pesos | ONNX (etiqueta del repositorio); distribucion principal en ZIP para Windows |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura de los modelos auxiliares incluidos (motor de censura, escalador 2x y diccionario de etiquetas). La model card indica que son modelos y diccionarios entrenados por el propio autor de NAPIS y que se ejecutan localmente, pero no detalla tipo de red, numero de parametros, datos de entrenamiento ni proceso de ajuste. El modelo de segmentacion SAM 2.1 para la seleccion de zonas de inpainting se descarga por separado desde la propia aplicacion y su licencia se muestra en la ventana de informacion de NAPIS.

La generacion de imagenes propiamente dicha no la realiza ningun modelo incluido en el repositorio: se delega en la API de NovelAI mediante el token persistente del usuario. Por tanto, no hay pesos de difusion en el paquete y las capacidades de generacion dependen integramente del servicio externo.

## Capacidades

- Ensamblado de prompts por bloques: personaje, pose (mas de 200 poses con variantes de composicion e iluminacion), vestuario, cuerpo, estado y expresion.
- Validacion en tiempo real de prompts: formato de comas y pesos (`1.2::etiqueta ::`), etiquetas duplicadas, conflictos entre bloques (por ejemplo, descalzo frente a calzado), etiquetas inexistentes en Danbooru y aviso al superar el limite de 1470 tokens del prompt positivo.
- Autocompletado y tarjetas de informacion de etiquetas en ingles y coreano, incluida busqueda por consonantes iniciales coreanas.
- Wildcards (`<A|B>`, `__lista__`) para variar color o accesorios entre generaciones.
- Generacion via API de NovelAI: control de tamano, pasos, sampler y semilla; vista previa intermedia; inpainting, outpainting y redibujado; modo referencia; generacion automatica por rangos; generacion libre.
- Postprocesado local: escalado 2x con GPU, censura automatica por regiones (mosaico, desenfoque o caja) y copia sin metadatos EXIF.
- Diccionario de etiquetas Danbooru con exportacion a CSV para usar en otras herramientas (por ejemplo, autocompletado en ComfyUI).
- Acceso desde movil en la misma red local o mediante Tailscale, con emparejamiento por QR y aprobacion manual en el PC.
- Actualizacion diferencial con verificacion de firma y conservacion de personalizaciones del usuario.

## Casos de uso

- Creacion asistida de prompts para NovelAI: el usuario ensambla escenas eligiendo bloques y la herramienta valida conflictos y limites de tokens antes de enviar, lo que reduce iteraciones fallidas contra la API.
- Estandarizacion de personajes recurrentes: los presets de personaje (color de pelo, ojos, vestuario base) permiten mantener coherencia visual entre generaciones sin reescribir el prompt completo.
- Flujos de inpainting y outpainting: la seleccion automatica de regiones con SAM 2.1 acelera correcciones localizadas sobre imagenes ya generadas.
- Postprocesado por lotes: escalado 2x y censura de carpetas completas en local, util para preparar material antes de publicarlo o compartirlo.
- Traduccion y normalizacion de etiquetas coreano-ingles: el diccionario convierte descripciones en coreano a etiquetas Danbooru y exporta CSV para uso en ComfyUI u otros entornos.
- Generacion remota desde el movil: con Tailscale o red local, el usuario lanza generaciones y consulta el historial desde el telefono sin exponer puertos del router.
- Automatizacion de variaciones: el modo de generacion automatica combina rangos de personaje, estilo, pose y fondo para producir series coherentes sin intervencion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows 10 o Windows 11 (la aplicacion es un ejecutable de escritorio; no se mencionan builds para Linux o macOS).
- Dependencia adicional: Microsoft Edge WebView2 (incluido en Windows 11; en Windows 10 se indica donde descargarlo).
- VRAM: no disponible. El escalado 2x y la censura se ejecutan en GPU local, pero la model card no especifica minimos ni recomendaciones.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se detalla).
- Despliegue: aplicacion de escritorio empaquetada en ZIP (NAPIS.exe o `program\NAPIS.bat`), con Python embebido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje servible.
- Latencia y throughput: no disponible. La generacion depende de la latencia de la API de NovelAI; el escalado y la censura son locales pero sin cifras publicadas.
- Espacio en disco: el repositorio ocupa 7,2 GB; el ZIP de distribucion ronda los 360 MB y los modelos adicionales (SAM 2.1) se descargan aparte.

## Comparativa con modelos similares

| Herramienta | Tipo | Ejecucion local | Licencia | Notas |
|---|---|---|---|---|
| NAI-SORA / NAPIS | Suite de escritorio para NovelAI | Parcial (censura, escalado y diccionario en local; generacion en la nube) | NAPIS (other) | Solo Windows; interfaz en coreano; requiere token de NovelAI |
| Interfaz web oficial de NovelAI | Cliente web | No | Terminos de NovelAI | No ofrece validacion de etiquetas ni postprocesado local |
| ComfyUI | Motor de nodos para difusion | Si | GPL-3.0 (proyecto ComfyUI) | Ecosistema mucho mayor, pero requiere configuracion manual y modelos propios |
| Automatic1111 / Forge | Interfaz web para Stable Diffusion | Si | AGPL-3.0 (proyecto) | Enfoque en modelos locales, no en la API de NovelAI |

La comparativa es aproximada: NAI-SORA no es un modelo sino una aplicacion, por lo que la comparacion con motores de difusion se hace a nivel de herramienta y flujo de trabajo.

## Limitaciones y advertencias

- Contenido para adultos: el propio autor advierte que la aplicacion incluye prompts de contenido sexual y que es solo para mayores de edad. La etiqueta `not-for-all-audiences` del repositorio lo confirma.
- Dependencia de un servicio externo: la generacion de imagenes requiere un token persistente de NovelAI y consume la cuota o Anlas de la cuenta; sin token solo funcionan escalado y censura.
- Plataforma unica: distribuible solo para Windows 10/11; no hay builds para Linux ni macOS.
- Binario sin firma: el ejecutable no esta firmado, por lo que Windows mostrara el aviso de SmartScreen; el autor indica que se debe pulsar "Mas informacion" y "Ejecutar".
- Telemetria: la aplicacion envia un identificador aleatorio, tipo de notificacion y nombre de version a un servidor de conteo de uso al arrancar y una vez al dia. No es opcional segun la descripcion.
- Conexiones externas documentadas: NovelAI (generacion), Hugging Face (actualizaciones y modelos), servidor de conteo de uso y Danbooru (relleno de apariencia de personajes).
- Licencia NAPIS: es una licencia propia con texto completo dentro del ZIP; no se especifican en la model card los terminos de redistribucion ni de uso comercial, por lo que deben revisarse antes de cualquier uso profesional.
- Idiomas: la interfaz y el diccionario estan en coreano; no se documenta soporte de interfaz en castellano ni en otros idiomas.
- Ambito de benchmarks: no hay datos de rendimiento publicados para los modelos auxiliares (motor de censura, escalador), lo que impide evaluar su calidad frente a alternativas.
- El recuento de parametros del repositorio no es verificable y no debe usarse para estimar VRAM ni tamano de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yeshunguang12/NAI-SORA
- Descarga del paquete (ZIP): https://huggingface.co/datasets/yeshunguang12/NAI-SORA/resolve/main/NAPIS.zip
- NovelAI (servicio de generacion): https://novelai.net
- Danbooru (origen de las etiquetas): https://danbooru.donmai.us
- Tailscale (acceso remoto desde el movil): https://tailscale.com
- Microsoft Edge WebView2: https://developer.microsoft.com/microsoft-edge/webview2/
