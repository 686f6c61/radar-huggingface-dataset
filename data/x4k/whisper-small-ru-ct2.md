# x4k/whisper-small-ru-ct2

## Resumen

Whisper Small RU 100h CT2 es un export del modelo de reconocimiento automático de voz (ASR) `DarlingCat/whisper-small-ru-100h` al formato CTranslate2, empaquetado por el usuario x4k para su uso directo con la librería `faster-whisper`. Se trata, por tanto, de una conversión de inferencia y no de un nuevo entrenamiento: los pesos subyacentes corresponden a un fine-tune de Whisper Small sobre aproximadamente 100 horas de audio en ruso, y este repositorio únicamente aporta los artefactos optimizados (`model.bin`, `config.json`, `vocabulary.json`) junto con el tokenizador y el preprocesador necesarios para cargar el modelo de forma autónoma y offline.

La relevancia del paquete es práctica: elimina el paso de conversión manual con `ct2-transformers-converter` que habitualmente hay que realizar antes de usar Whisper con `faster-whisper`, y agrupa en un único directorio todos los ficheros que la librería necesita para funcionar sin consultar el repositorio original. Esto simplifica el despliegue en entornos sin red o con acceso restringido a Hugging Face, y permite arrancar la transcripción con una sola llamada a `WhisperModel`.

El modelo está especializado en ruso (`language: ru`), tiene un tamaño de repositorio de 0,5 GB y se distribuye bajo licencia Apache 2.0. No se han publicado métricas propias para este export CT2; las métricas que existan corresponden al checkpoint base y deben consultarse en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder para ASR), exportado a CTranslate2 |
| Parametros totales | no disponible (Whisper Small tiene ~244 M de parametros, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de 30 s de audio) |
| Tipos de cuantizacion | el ejemplo de la model card usa `compute_type="int8"` en CPU; no se detallan los tipos incluidos en `model.bin` |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`model.bin`), con `config.json`, `vocabulary.json`, `tokenizer.json` y `preprocessor_config.json` |
| Modelo base | DarlingCat/whisper-small-ru-100h |
| Libreria | ctranslate2 / faster-whisper |
| Tamano del repositorio | 0,5 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Small, un transformer encoder-decoder con atención completa diseñado para transcripción y traducción de voz, que procesa audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. Sobre esa base, el checkpoint `DarlingCat/whisper-small-ru-100h` es un fine-tune orientado a ruso entrenado con aproximadamente 100 horas de audio, según se deduce del nombre del modelo. No se dispone en la información proporcionada de detalles sobre la composición del dataset, el número exacto de pasos de entrenamiento, el uso de RLHF/DPO ni de técnicas de aumento de datos.

Este repositorio concreto no entrena nada: es una conversión a CTranslate2 que reutiliza los pesos del fine-tune y añade los metadatos de tokenizador y preprocesador para que `faster-whisper` pueda cargar el modelo de forma local. La model card indica explícitamente que no se declaran métricas separadas para el export CT2 y remite a la card del checkpoint original para datos de entrenamiento y evaluación. La innovación técnica aquí es de despliegue: formato CTranslate2 con soporte de cuantización en tiempo de carga (`int8`, entre otros) y carga offline autocontenida.

## Capacidades

- Reconocimiento automático de voz en ruso, con salida de segmentos con marcas de tiempo.
- Transcripción de audio en formato de onda (el ejemplo usa `audio.wav`) mediante `faster-whisper`.
- Carga offline: el paquete incluye tokenizador y preprocesador, por lo que no requiere consultar el modelo base.
- Ejecución en CPU con `compute_type="int8"` y, presumiblemente, en GPU con otros `compute_type` soportados por CTranslate2 (no detallado en la card).
- No se documentan capacidades de traducción, diarización, detección de idioma multilingüe, tool calling, agentes ni modos de razonamiento extendido.
- El modelo está restringido a ruso según el campo `language` de la model card; no se declara soporte multilingüe.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso: el modelo genera segmentos con timestamps, lo que permite montar un pipeline de post-procesado que asigne hablantes o genere actas a partir del audio.
- Subtitulado automático de vídeo en ruso: la salida por segmentos con marcas temporales encaja directamente en la generación de ficheros SRT o VTT para plataformas de contenido.
- Indexación y búsqueda de archivos de audio: transcribir grandes volúmenes de grabaciones en ruso para alimentar un motor de búsqueda textual o un sistema RAG sobre documentos hablados.
- Asistentes de voz y atención al cliente en ruso: integración en un servicio que reciba audio del usuario y necesite texto para el siguiente paso del flujo conversacional, ejecutándose en CPU con `int8` para reducir coste.
- Despliegue en entornos air-gapped o edge: al ser un paquete autocontenido que se carga con `local_files_only=True`, es adecuado para servidores sin acceso a Internet o dispositivos con recursos limitados.
- Prototipado rápido de aplicaciones ASR: la conversión ya hecha evita el paso de convertir `model.safetensors` con CTranslate2 y permite validar una idea en minutos con `faster-whisper`.
- Generación de actas y notas de voz en aplicaciones móviles o de escritorio: el tamaño de 0,5 GB y la opción de CPU permiten empaquetarlo en aplicaciones de escritorio con transcripción local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que para este export CT2 no se declaran métricas separadas y remite a la card del checkpoint base `DarlingCat/whisper-small-ru-100h` para cualquier dato de evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un repositorio de 0,5 GB y arquitectura Whisper Small, la inferencia en GPU requiere muy poca memoria (del orden de 1-2 GB en `float16`), aunque no se confirma en la información proporcionada.
- GPU recomendadas: no especificadas en la model card; CTranslate2 soporta GPU NVIDIA, pero el ejemplo oficial del autor usa CPU.
- CPU: el ejemplo de la card funciona en CPU con `compute_type="int8"`, lo que sugiere que cabe en equipos sin GPU.
- GPU de consumo: previsiblemente compatible con tarjetas de gama media por el tamaño del modelo, aunque no se documenta.
- Opciones de despliegue: `faster-whisper` sobre CTranslate2 (único método documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo ASR de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| x4k/whisper-small-ru-ct2 | Whisper Small (~244 M, dato no confirmado) | ventanas de 30 s | ruso | Apache 2.0 | CTranslate2 |
| DarlingCat/whisper-small-ru-100h | Whisper Small | ventanas de 30 s | ruso | no disponible en la informacion | safetensors |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingue | Apache 2.0 | safetensors / CT2 via conversion |

La comparación con `openai/whisper-small` es la más directa: misma arquitectura base, pero el modelo de OpenAI es multilingüe y no está fine-tuneado específicamente para ruso, mientras que este export parte de un fine-tune en ruso y ya viene convertido a CTranslate2. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en ruso; no debe esperarse buen rendimiento en otros idiomas.
- No se han publicado métricas de calidad (WER/CER) para este export ni, en la información disponible, para el checkpoint base; evaluar antes de usar en producción.
- Al ser una conversión de pesos, hereda los sesgos y errores del checkpoint `DarlingCat/whisper-small-ru-100h`, sobre el que no se detalla la composición del dataset de 100 horas.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, ruido o audio musical; conviene aplicar umbrales de confianza y filtros de repetición.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y procedencia del checkpoint base antes de redistribuir o desplegar comercialmente.
- El ejemplo de la model card usa `compute_type="int8"`, que afecta a la precisión numérica en inferencia; para máxima calidad puede requerirse otro tipo de cómputo.
- No se documentan límites de longitud de audio más allá de la ventana nativa de Whisper; para audios largos hay que segmentar.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere poca validación comunitaria; tratar como artefacto experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/x4k/whisper-small-ru-ct2
- Modelo base: https://huggingface.co/DarlingCat/whisper-small-ru-100h
- Librería faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Whisper (OpenAI): https://github.com/openai/whisper
