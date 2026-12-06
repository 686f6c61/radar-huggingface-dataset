# SakuraAngelbap/cjk-live-translator

## Resumen

CJK Live Translator es un repositorio publicado en Hugging Face por el usuario SakuraAngelbap que no contiene un modelo de lenguaje en el sentido habitual, sino el paquete de distribucion de una aplicacion de traduccion en tiempo real para chino (tradicional y simplificado), japones y coreano. El proyecto se materializa en dos artefactos: una APK para Android 10 o superior (arquitectura arm64-v8a, sin necesidad de root) y un ejecutable unico autocontenido para Windows 10/11 x64, ademas de una variante ligera que requiere .NET 8 instalado en el sistema.

La aplicacion resuelve tres problemas concretos de traduccion multimedia: generar subtitulos en tiempo real a partir del audio reproducido por otros programas (captura de audio del sistema mediante AudioPlaybackCapture en Android y WASAPI Loopback en Windows), extraer y traducir subtitulos incrustados en la imagen mediante OCR (ML Kit en Android, PP-OCRv5 en Windows) y traducir imagenes o capturas de pantalla con superposicion del resultado. El reconocimiento de voz se delega en SenseVoice con deteccion de actividad de voz Silero VAD, mientras que la traduccion combina ML Kit offline, OpenCC para la conversion entre chino simplificado y tradicional con vocabulario especifico de Taiwan, y Gemini como motor opcional de apoyo.

El repositorio ocupa aproximadamente 0,1 GB y no declara pipeline, licencia ni idiomas en sus metadatos de Hugging Face. Se trata, por tanto, de una publicacion de binarios y no de pesos de red neuronal: el valor tecnico esta en la orquestacion de componentes de terceros (SenseVoice, Silero VAD, PP-OCRv5, ML Kit, OpenCC) dentro de una herramienta de escritorio y movil lista para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal unico; aplicacion que integra SenseVoice (reconocimiento de voz), Silero VAD, ML Kit OCR y traduccion (Android) o PP-OCRv5 (Windows), OpenCC y motores de traduccion externos |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino tradicional (con terminologia de Taiwan), chino simplificado, japones y coreano, con deteccion automatica |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio distribuye APK (Android arm64-v8a), EXE autocontenido (Windows x64) y ZIP ligero para .NET 8 |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos propios. Su arquitectura es la de una aplicacion cliente que encadena varios componentes especializados. En la captura de audio, Android emplea `AudioPlaybackCapture` (disponible desde Android 10) para interceptar el audio de reproduccion sin grabar microfono, con filtrado por UID de aplicacion mediante `addMatchingUid`; Windows utiliza WASAPI Loopback sobre las sesiones de audio del sistema. Sobre esa senal se aplica Silero VAD para segmentar el habla y SenseVoice para el reconocimiento automatico, con un modelo descargable de aproximadamente 239 MB que admite reanudacion de descargas.

Para el texto en pantalla, Android usa ML Kit OCR offline con modelos de chino, japones y coreano embebidos en la APK, mientras que Windows emplea PP-OCRv5 con un modelo de unos 24 MB. La traduccion se resuelve con ML Kit Translate offline en Android y con un motor gratuito en linea en Windows, complementados por OpenCC (biblioteca `s2twp`/`tw2sp` en Android y `OpenccNetLib` en Windows) para la conversion entre variantes del chino con lexico de Taiwan. Gemini actua como motor opcional de traduccion asistida, con retroceso automatico ante errores 429. No se documentan datos de entrenamiento, ajuste fino ni tecnicas de alineacion, porque el proyecto no entrena modelos.

## Capacidades

- Generacion de subtitulos en tiempo real a partir del audio del sistema, sin usar el microfono, en Android 10+ y Windows 10/11.
- Captura restringida a una aplicacion concreta mediante seleccion por nombre o busqueda en una lista de programas.
- Reconocimiento de voz offline con SenseVoice y segmentacion por Silero VAD.
- OCR de subtitulos incrustados en video, con seleccion de region rectangular y soporte de texto vertical y horizontal.
- Traduccion de imagenes, capturas de pantalla y contenido compartido desde otras aplicaciones.
- Conversion entre chino simplificado y tradicional con terminologia de Taiwan (por ejemplo, 视频 a 影片, 软件 a 軟體).
- Subtitulos bilingues con tres tipografias, control de tamano, color de fondo y modo de clic a traves (click-through).
- Exportacion de transcripciones a TXT y SRT, en version bilingue o solo traduccion.
- Atajos globales en Windows: `Ctrl+Alt+Z` para activar o desactivar subtitulos y `Ctrl+Alt+X` para seleccionar una region y traducirla.
- Modos de sincronizacion de subtitulos: estable, maxima velocidad y final.
- Historial de las ultimas 30 entradas en la version movil, con posibilidad de compartir directamente.

## Casos de uso

- Visionado de contenido en streaming en chino, japones o coreano: la captura de audio del sistema permite generar subtitulos superpuestos mientras se reproduce el video en otra aplicacion, sin depender de pistas de subtitulos oficiales.
- Traduccion de videojuegos con texto en pantalla: el OCR por region seleccionada y la superposicion del resultado permiten leer dialogos o menus en tiempo real, util en titulos sin localizacion al castellano.
- Lectura de manga y comics digitales: la funcion de seleccion de region en Windows (`Ctrl+Alt+X`) traduce bocadillos directamente sobre la imagen y permite guardar el resultado como PNG.
- Atencion en entornos multilingues: la exportacion a SRT y TXT facilita generar transcripciones bilingues de reuniones o material audiovisual para su revision posterior.
- Accesibilidad para personas sordas o con dificultades auditivas: los subtitulos en directo sobre cualquier aplicacion amplian el acceso a contenido que carece de subtitulacion.
- Estudio de idiomas: el modo bilingue y la conservacion del texto original junto a la traduccion permiten comparar estructuras en chino, japones o coreano.
- Documentacion de soporte tecnico: la captura de pantalla traducida agiliza la interpretacion de interfaces o mensajes de error en sistemas configurados en idiomas CJK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de calidad de traduccion, tasas de error de reconocimiento de voz ni metricas de latencia.

## Requisitos de hardware

- Android: version 10 o superior, arquitectura arm64-v8a. La APK es una compilacion reducida; se requiere espacio adicional para el modelo de voz de unos 239 MB.
- Windows: Windows 10 u 11 en x64. La version completa es un ejecutable autocontenido; la version ligera (ZIP de 14 MB) requiere .NET 8 Desktop Runtime instalado.
- Almacenamiento: aproximadamente 0,1 GB para el repositorio; en Windows, los modelos descargados (unos 239 MB de voz y 24 MB de OCR) se guardan en la carpeta `models/` junto al ejecutable.
- GPU: no se especifica requisito de GPU; el procesamiento descrito es de CPU, con OCR y reconocimiento de voz ejecutados localmente.
- Despliegue: no aplica servidor de inferencia (vLLM, TGI, llama.cpp); la distribucion es mediante APK y EXE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Idiomas | Modo offline | Licencia | Distribucion |
|---|---|---|---|---|---|
| CJK Live Translator | Aplicacion de escritorio y movil con captura de audio, OCR y traduccion | Chino tradicional y simplificado, japones, coreano | Parcial (voz y OCR offline; traduccion segun motor) | No disponible | APK y EXE |
| Herramientas de subtitulado en tiempo real basadas en Whisper | Aplicacion o biblioteca con ASR | Multiples, incluidos CJK | Si, con modelos locales | Variable segun implementacion | Scripts, paquetes o apps |
| Traductores de pantalla con OCR (por ejemplo, utilidades de traduccion de manga) | Aplicacion de escritorio | Segun motor de traduccion | Depende del motor | Variable | Ejecutables o plugins |

La comparacion directa con modelos de lenguaje no resulta aplicable, ya que el repositorio no publica pesos. Frente a soluciones basadas en Whisper, este proyecto apuesta por SenseVoice para el reconocimiento y por la captura de audio del sistema en lugar del microfono, lo que reduce la friccion en el caso de contenido reproducido. La ausencia de licencia declarada impide evaluar su idoneidad frente a alternativas con licencias permisivas.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide determinar si el uso comercial, la redistribucion o la modificacion estan permitidos.
- No se publican pesos de modelos ni codigo fuente completo en la model card; el repositorio contiene binarios y el contenido de la model card se limita a instrucciones de uso y compilacion.
- La captura de audio depende de APIs del sistema (AudioPlaybackCapture en Android 10+ y WASAPI Loopback en Windows); aplicaciones que bloqueen la captura o protejan el contenido pueden no ser compatibles.
- La calidad de la traduccion depende del motor subyacente: ML Kit offline en Android y un servicio en linea en Windows, con Gemini como opcion sujeta a cuotas y a errores 429.
- El OCR y el reconocimiento de voz pueden fallar con tipografias decorativas, texto muy pequeno, ruido de fondo o audio con musica intensa.
- El soporte linguistico se limita a chino, japones y coreano; no se documentan otros idiomas de origen o destino.
- Al tratarse de una aplicacion que captura pantalla y audio del sistema, conviene revisar los permisos concedidos y las implicaciones de privacidad antes de usarla en entornos corporativos.
- No hay datos publicados sobre sesgos, tasas de alucinacion o robustez en dominios especializados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SakuraAngelbap/cjk-live-translator
- No se han encontrado en la busqueda web enlaces adicionales a papers, blogs, repositorios o demos asociados a este proyecto.
