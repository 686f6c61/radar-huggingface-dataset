# viswamaicoe/ace-music-phone-models

## Resumen

ACE Music v1 Flash (phone build) es una adaptación empaquetada para dispositivos Android del modelo de generación musical ACE Music v1 Flash, desarrollado por TimeDomain, Inc. El repositorio, publicado por viswamaicoe, redistribuye los pesos convertidos a formatos ligeros y ejecutables en teléfono (TFLite y GGUF) junto con una APK de prueba llamada "ACE Songs (test)". El pipeline completo encadena un modelo de lenguaje que convierte estilo y letra en representaciones intermedias, un DiT (Diffusion Transformer) de 20 capas que las refina y un decodificador de audio que produce la onda final.

El modelo resuelve la generación de canciones completas (de 30 segundos a 3 minutos) localmente en el teléfono, sin servidor, con soporte de letras en Telugu o Hindi (en escritura nativa o romanizada). Según el autor, se probó en un Pixel 10 Pro con Android 14 o superior y requiere unos 8 GB de espacio libre; una canción de 30 segundos tarda aproximadamente 4,5 minutos en ese dispositivo. Es relevante porque demuestra un caso extremo de compresión y despliegue en el borde (edge) de una cadena multimodal generativa, aunque con licencia comunitaria restrictiva y estatus de demo de investigación no monetizada.

El paquete se construye a partir de los pesos de ACE Music v1 Flash más un modelo de lenguaje derivado de Qwen3.5-2B-Base (Apache 2.0); el repositorio no incluye código ni datos de entrenamiento. Los parámetros declarados en el Hub suman 1.351.650.240, lo que debe interpretarse como la suma de todos los artefactos del repositorio (LM, DiT, decodificador), no como un único transformer. La fecha de publicación en el Hub es el 25 de diciembre de 2026 y el repositorio ocupa 8,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: LM (derivado de Qwen3.5-2B-Base) + DiT de 20 capas + decodificador de audio en LiteRT |
| Parametros totales | 1.351.650.240 (metadatos del Hub, suma de artefactos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LM en GGUF de 8 bits con vocabulario recortado; DiT y decodificador en LiteRT (precision exacta no disponible) |
| Idiomas soportados | no disponibles; la app admite letras en Telugu o Hindi (escritura nativa o romanizada) |
| Licencia | ace-music-v1-flash-community-license (licencia community de TimeDomain; uso gratuito no monetizado, solo investigación) |
| Formato de pesos | GGUF ([lm.gguf](https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/lm.gguf), [dit-head.gguf](https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/dit-head.gguf)) y LiteRT/TFLite (dit-part0.tflite…[dit-part3.tflite](https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/dit-part3.tflite), [decoder-128.tflite](https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/decoder-128.tflite)) |

Desglose de archivos indicado en la model card:

| Archivo | Papel |
|---|---|
| `lm.gguf` | Modelo de lenguaje, GGUF 8-bit, vocabulario recortado |
| `dit-head.gguf` | DiT sin capas: codificadores de texto, capas de entrada y salida |
| `dit-part0.tflite` … `dit-part3.tflite` | 20 capas de DiT reentrenadas, repartidas en cuatro piezas LiteRT para la GPU del teléfono |
| `decoder-128.tflite` | Decodificador de audio en LiteRT, 128 tramas por ejecución |
| `ace-songs-test.apk` | App de prueba Android (firma con clave de test, no es producto de TimeDomain) |

## Arquitectura y entrenamiento

El pipeline combina dos etapas principales y un decodificador. En primer lugar, un modelo de lenguaje derivado de Qwen3.5-2B-Base (licencia Apache 2.0) procesa la etiqueta de estilo y la letra y produce representaciones condicionantes; viene en GGUF de 8 bits con un vocabulario recortado para reducir tamaño en dispositivo. Esas representaciones alimentan una etapa de difusión basada en un Diffusion Transformer (DiT) de 20 capas, que ha sido reentrenado y separado en dos partes: una cabecera en GGUF (`dit-head.gguf`) con los codificadores de texto y las capas de entrada/salida, y el cuerpo en cuatro archivos LiteRT para ejecutar en la GPU del móvil. Finalmente, `decoder-128.tflite` convierte las tramas latentes en audio a razón de 128 tramas por ejecución.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otro refinamiento. Tampoco se especifica la longitud de contexto del LM ni si existe decodificación especulativa u otra optimización más allá de la cuantización a 8 bits, el recorte de vocabulario y la partición del DiT en cuatro bloques LiteRT para memoria de GPU móvil. El repositorio contiene únicamente los pesos y la APK; no incluye código de entrenamiento ni datos.

## Capacidades

- Generación de canciones completas de 30 segundos a 3 minutos a partir de una etiqueta de estilo y letra.
- Conversión de texto a representaciones musicales condicionantes mediante el LM derivado de Qwen3.5-2B-Base.
- Refinado difusivo con un DiT de 20 capas orientado a la fidelidad musical.
- Decodificación de audio local en el dispositivo (128 tramas por ejecución) a través de LiteRT.
- Soporte de letras en Telugu y Hindi, tanto en escritura nativa como romanizadas.
- Inferencia completamente local en Android 14+ arm64, sin servidor.
- Las canciones generadas se guardan en `Music/ACE`.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision o audio input: no disponible (el texto de entrada es estilo y letra).
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- **Generación musical en el móvil sin conexión:** el pipeline corre localmente en Android 14+ arm64, por lo que cualquier persona con un Pixel 10 Pro o dispositivo similar puede crear canciones de 30 s a 3 min sin enviar datos a la nube; adecuado para escenarios privados o de campo sin red.
- **Pruebas de concepto de audio en el borde (edge):** útil para prototipar aplicaciones musicales con inferencia local, medir latencia real (≈4,5 min por 30 s de canción en Pixel 10 Pro) y evaluar qué combinaciones GGUF+LiteRT funcionan en hardware móvil.
- **Generación de canciones en Telugu e Hindi:** la app acepta letras en escritura nativa o romanizada, lo que permite crear canciones para idiomas poco representados en herramientas comerciales occidentales.
- **Creación de fundidos y jingles** de 30 segundos para voces en Hindi/Telugu en proyectos de vídeo o podcast, aprovechando la generación local y la salida en `Music/ACE`.
- **Investigación sobre pipelines de difusión en dispositivos limitados:** el reparto de un DiT de 20 capas en cuatro bloques LiteRT es un caso de estudio reutilizable para trabajos de compresión de modelos generativos de audio.
- **Evaluación de licencias comunitarias y APIs de apps de prueba:** idóneo para revisar el cumplimiento de la ACE Music v1 Flash Community License y la Acceptable Use Policy antes de escalar a un despliegue comercial (que esta build no permite).
- **Prototipado de demos educativas sobre música generativa:** profesores o estudiantes pueden usar la APK para mostrar el proceso texto-canção→audio sin backend, siempre dentro del alcance de investigación no monetizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado es cualitativo medido: en un Pixel 10 Pro, una canción de 30 segundos tarda aproximadamente 4,5 minutos en generarse; no hay comparativas con modelos de audio similares.

## Requisitos de hardware

- **Espacio en disco:** unos 8 GB libres en el teléfono (la descarga de pesos es de aproximadamente 7,2 GB y el repositorio completo pesa 8,1 GB).
- **Sistema operativo:** Android 14 o superior, arquitectura arm64, en un teléfono reciente; probado en Pixel 10 Pro.
- **GPU/VRAM:** se ejecuta en la GPU del teléfono mediante LiteRT; no se especifican requisitos de memoria gráfica disponibles.
- **VRAM estimada para inferencia:** no disponible.
- **GPU de escritorio recomendadas:** no disponible; el paquete está orientado exclusivamente a ejecución en el dispositivo (TFLite/LiteRT para GPU móvil + GGUF 8 bits).
- **¿Cabe en consumer GPU?** No se indica soporte de despliegue en GPU de escritorio; los formatos LiteRT y la partición del DiT están pensados para móvil, no para vLLM o llama.cpp.
- **Opciones de despliegue:** sólo la app Android `ace-songs-test.apk`; no se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** ≈4,5 minutos por 30 segundos de canción en Pixel 10 Pro; no hay datos de throughput por segundo de audio.

## Comparativa con modelos similares

No se dispone de modelos comparables con datos publicados en esta información.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music v1 Flash (phone build) | 1.351.650.240 (suma de artefactos) | no disponible | ≈4,5 min por 30 s en Pixel 10 Pro | ace-music-v1-flash-community-license (gratis, no monetizado, investigación) | Repo Hugging Face + APK Android |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia restrictiva y no comercial:** la licencia `ace-music-v1-flash-community-license` (con Exhibit A de la AUP) permite únicamente uso gratuito no monetizado y de investigación; el autor describe la build y la app como demo, sin venta, anuncios, compras internas ni suscripciones.
- **Alcance del repositorio:** contiene sólo pesos convertidos y la APK; no hay código de entrenamiento ni datos, por lo que no es posible reproducir ni modificar el entrenamiento con lo disponible.
- **Hardware muy específico:** sólo arm64 Android 14+, probado en Pixel 10 Pro; dispositivos con menos memoria o GPUs móviles distintas pueden fallar o ser inutilizables.
- **Requisitos de almacenamiento y descarga:** ≈8 GB libres y descarga inicial de ≈7,2 GB por Wi-Fi; inviable en muchos móviles de gama media.
- **Latencia alta:** ≈4,5 min por 30 s de audio en Pixel 10 Pro; no apto para edición interactiva o producción en tiempo real.
- **Idiomas:** la card sólo menciona Telugu e Hindi (nativos o romanizados); no hay datos de idiomas soportados por el LM ni de cobertura más allá de letras.
- **Instalación con riesgos:** la APK está firmada con clave de test y es no oficial de TimeDomain; Play Protect puede mostrar advertencias y la instalación requiere permisos de fuentes desconocidas.
- **Falta de datos técnicos:** no se publican contexto, cuantizaciones del DiT ni la licencia exacta de cada artefacto por separado (el LM deriva de Apache 2.0, pero el DiT y decodificador se rigen por la licencia ACE).
- **Riesgo de alucinación y sesgos:** no se documentan evaluaciones de alucinación, sesgo lingüístico o de contenido; los modelos de generación musical pueden producir artefactos audibles, letras incoherentes o estilos fuera de distribución.
- **Aviso de contenido:** el uso está condicionado por la Acceptable Use Policy (Exhibit A); conviene revisarla antes de cualquier publicación de canciones generadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/viswamaicoe/ace-music-phone-models
- Licencia: https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/LICENSE
- Aviso legal: https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/NOTICE
- App de prueba (APK): https://huggingface.co/viswamaicoe/ace-music-phone-models/resolve/main/ace-songs-test.apk
- Peso LM (GGUF): https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/lm.gguf
- Cabecera DiT (GGUF): https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/dit-head.gguf
- Particiones DiT (LiteRT): https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/dit-part0.tflite, https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/dit-part1.tflite, https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/dit-part2.tflite, https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/dit-part3.tflite
- Decodificador de audio (LiteRT): https://huggingface.co/viswamaicoe/ace-music-phone-models/blob/main/decoder-128.tflite
- Sitio del modelo original ACE Music: https://acemusic.ai
