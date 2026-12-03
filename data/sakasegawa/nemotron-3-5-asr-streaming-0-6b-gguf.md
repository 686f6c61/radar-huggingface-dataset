# sakasegawa/nemotron-3.5-asr-streaming-0.6b-GGUF

## Resumen

Esta ficha describe la cuantización GGUF de `nemotron-3.5-asr-streaming-0.6b`, un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA y convertido a formato GGUF por el usuario sakasegawa para su uso exclusivo con speech.cpp, un runtime propio de inferencia de audio. El modelo base es un FastConformer con reconocimiento "cache-aware" en streaming, diseñado para transcribir audio en tiempo real por fragmentos con una latencia controlada. Cuenta con 638.025.264 parámetros totales (aproximadamente 0,6 mil millones) y cubre 28 idiomas con puntuación y mayúsculas automáticas.

La relevancia de esta conversión radica en que permite ejecutar un reconocedor de NVIDIA en hardware de consumo, incluyendo CPU sola, macOS con Metal y Windows/Linux con Vulkan, sin depender de CUDA ni de infraestructura de servidor. El modelo acepta un idioma indicado mediante prompt o lo detecta automáticamente, y el tamaño del fragmento de audio (`chunk_size_ms`) es configurable entre 80 y 1120 ms, lo que permite ajustar el equilibrio entre latencia y precisión.

Es importante señalar que estos archivos GGUF tienen un formato propio de speech.cpp y **no** son compatibles con llama.cpp, LM Studio, Ollama ni otros programas que leen GGUF genérico. Se trata, por tanto, de un artefacto especializado que requiere el runtime específico (speech.cpp 0.11.4 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder Conformer con atención cacheada, red de predicción LSTM, joint y vocabulario; frontend de audio incluido) |
| Parametros totales | 638.025.264 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; cada frame ve los 4,48 s anteriores a su fragmento más el resto del fragmento) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K (en Q6_K, Q5_K y Q4_K las matrices de la red de predicción y del joint se almacenan en Q8_0) |
| Idiomas soportados | ar, bg, cs, da, de, en, es, et, fi, fr, hi, hr, hu, it, ja, ko, nb, nl, pl, pt, ro, ru, sk, sv, tr, uk, vi, zh (28 idiomas) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (formato propio de speech.cpp; no compatible con llama.cpp/Ollama/LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de NVIDIA con streaming "cache-aware": el encoder procesa el audio fragmento a fragmento, y cada frame atiende a una ventana de 4,48 segundos anteriores a su fragmento más el resto del fragmento actual. La decodificación es greedy, replicando el comportamiento del script de streaming de NeMo, de modo que el texto producido coincide con el que NeMo generaría para el mismo fragmento. El paquete GGUF incluye el frontend de audio, el encoder, el prompt de idioma, la red de predicción (LSTM), el joint y el vocabulario en un único archivo.

Los detalles concretos de entrenamiento (número de tokens de audio, composición del dataset, uso de RLHF o ajuste fino) no están disponibles en la información proporcionada. La model card sí indica que el modelo reconoce 28 idiomas correspondientes a 19 locales "transcription-ready" y 13 de "broad-coverage", y que admite indicación explícita de idioma o detección automática. La innovación técnica destacable es la decodificación por fragmentos con caché de atención, que permite transcripción incremental con latencia ajustable mediante `chunk_size_ms` (80, 160, 320, 560 o 1120 ms; 1120 por defecto).

## Capacidades

- Reconocimiento automático del habla en streaming con latencia configurable (fragmentos de 80 a 1120 ms).
- Transcripción con puntuación y mayúsculas automáticas.
- Soporte de 28 idiomas: árabe, búlgaro, checo, danés, alemán, inglés, español, estonio, finés, francés, hindi, croata, húngaro, italiano, japonés, coreano, noruego bokmål, neerlandés, polaco, portugués, rumano, ruso, eslovaco, sueco, turco, ucraniano, vietnamita y chino.
- Selección de idioma mediante prompt o detección automática.
- Integración con detección de actividad de voz (VAD) mediante Silero VAD (opción `--vad silero-vad`).
- Modo servidor HTTP con API (`speech serve ... --open`).
- Ejecución en CPU sola, macOS con Metal y Windows/Linux con Vulkan.
- No es un modelo de texto: no genera lenguaje natural, no hace razonamiento, no soporta tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones en tiempo real: con `--vad silero-vad` y fragmentos de 560 o 1120 ms, el modelo puede procesar un archivo de reunión largo detectando segmentos de voz y transcribiéndolos con puntuación, adecuado por su bajo coste computacional y su soporte multilingüe.
- Subtitulado en directo de vídeo o streaming: fragmentos pequeños (80-160 ms) reducen la latencia a costa de precisión, lo que permite generar subtítulos casi en tiempo real en un servidor modesto o incluso en CPU.
- Asistentes de voz locales en hardware de consumo: al ejecutarse en CPU, Metal o Vulkan y ocupar entre 0,37 GB (Q4_K) y 1,28 GB (F16), puede integrarse en aplicaciones de escritorio sin GPU dedicada.
- Transcripción multilingüe de contenido: con 28 idiomas y detección automática, sirve para archivos de audio de origen diverso (pódcast, entrevistas, material educativo) sin cambiar de modelo por idioma.
- Servicio HTTP de ASR interno: mediante `speech serve`, se puede desplegar un endpoint de transcripción para otras aplicaciones (por ejemplo, un chatbot de voz o un sistema de notas) sin infraestructura de GPU.
- Procesamiento por lotes de llamadas o notas de voz: la cuantización Q4_K (0,37 GB) permite procesar grandes volúmenes en máquinas modestas, priorizando throughput sobre precisión máxima.
- Aplicaciones de accesibilidad: dictado y transcripción en vivo en equipos de usuario final con Metal (macOS) o Vulkan (Windows/Linux), sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: F16 1,28 GB; Q8_0 0,68 GB; Q6_K 0,53 GB; Q5_K 0,45 GB; Q4_K 0,37 GB (tamaños de archivo; el consumo en ejecución puede ser algo superior).
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta Metal (macOS) y Vulkan (Windows/Linux), además de CPU sola.
- Cabe en cualquier GPU de consumo moderna gracias a su tamaño reducido (por debajo de 1,3 GB incluso en F16), así como en equipos sin GPU dedicada.
- Opciones de despliegue: exclusivamente speech.cpp 0.11.4 o superior (CLI `speech asr` y servidor `speech serve`). No compatible con vLLM, llama.cpp, Ollama, TGI ni LM Studio.
- Latencia y throughput: no disponibles como cifras medidas; la latencia depende directamente de `chunk_size_ms` (80-1120 ms) y la precisión aumenta con fragmentos mayores.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Streaming | Formato / runtime | Licencia |
|---|---|---|---|---|---|
| nemotron-3.5-asr-streaming-0.6b (esta conversión GGUF) | 638 M | 28 | Sí (cache-aware, fragmentos 80-1120 ms) | GGUF propio de speech.cpp | OpenMDW 1.1 |
| nvidia/nemotron-3.5-asr-streaming-0.6b (original) | 638 M | 28 | Sí | NeMo / safetensors | OpenMDW 1.1 |
| Whisper (variantes pequeñas/medianas) | no disponible en la información | no disponible en la información | No nativo (por ventanas) | múltiples (incl. GGUF genérico) | no disponible en la información |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los archivos solo funcionan en speech.cpp 0.11.4 o superior; no se pueden cargar en llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF.
- Es un modelo de ASR, no de lenguaje: no genera texto libre, no razona, no soporta tool calling ni agentes.
- La precisión depende del tamaño de fragmento: fragmentos pequeños (80 ms) reducen la latencia pero empeoran la exactitud; fragmentos grandes (1120 ms) son más precisos pero añaden latencia.
- La cobertura de idiomas distingue entre 19 locales "transcription-ready" y 13 de "broad-coverage"; el rendimiento puede ser desigual entre ellos (no se detalla cuáles pertenecen a cada grupo).
- Riesgo de errores de transcripción en audio con ruido, acentos marcados o solapamiento de hablantes; no se han publicado métricas de WER en la información disponible.
- No se documentan sesgos específicos ni datos de entrenamiento, por lo que no es posible evaluar sesgos demográficos o lingüísticos.
- La licencia OpenMDW 1.1 es una licencia "other"; conviene revisar sus términos antes de un uso comercial en producción.
- El repositorio tiene 0 likes y unas 1200 descargas en el momento de la consulta, lo que sugiere una adopción todavía limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakasegawa/nemotron-3.5-asr-streaming-0.6b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- speech.cpp (repositorio): https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación FastConformer en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/fastconformer.md
- Documentación de línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
