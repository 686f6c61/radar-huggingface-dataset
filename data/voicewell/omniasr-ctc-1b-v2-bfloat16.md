# voicewell/omniasr-ctc-1b-v2-bfloat16

## Resumen

`voicewell/omniasr-ctc-1b-v2-bfloat16` es una versión en precisión bfloat16 del modelo de reconocimiento automático del habla (ASR) `hf-audio/omniasr-ctc-1b-v2`, desarrollado en el marco del proyecto OmniASR / Omnilingual ASR y publicado en el Hub bajo la cuenta `voicewell`. El modelo resuelve la transcripción de voz a texto en un número muy elevado de lenguas, con especial orientación a idiomas de bajos recursos: la etiqueta de idiomas del repositorio enumera más de un millar de códigos ISO 639-3.

La arquitectura declarada en el repositorio es `omniasr_ctc`, es decir, un modelo de reconocimiento con función de pérdida CTC (Connectionist Temporal Classification) integrada en la librería `transformers`, con 975.674.928 parámetros según los metadatos del Hub. No es un modelo de lenguaje generativo, sino un modelo acústico-ASR que emite transcripciones directamente sin mecanismo de atención autoregresiva, lo que simplifica el despliegue y reduce la latencia.

Es relevante porque demuestra que un único checkpoint de cerca de 1.000 millones de parámetros puede cubrir una cobertura lingüística masiva sin recurrir a un modelo distinto por idioma. La versión aquí analizada es una cuantización a bfloat16 del modelo base en `hf-audio/omniasr-ctc-1b-v2`, con un tamaño de repositorio de 2,0 GB, publicada con licencia Apache 2.0 y creada el 2 de enero de 2027.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `omniasr_ctc` (modelo ASR con decodificación CTC) |
| Parámetros totales | 975.674.928 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (esta versión); formato del modelo base no detallado |
| Idiomas soportados | más de 1.000 códigos ISO 639-3, entre ellos `eng`, `fra`, `deu`, `spa`, `por`, `ara`, `hin`, `zho` (`cmn`), `jpn`, `rus` y numerosas lenguas de bajos recursos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El identificador `omniasr_ctc` y la etiqueta `automatic-speech-recognition` indican un modelo de ASR que produce transcripciones mediante decodificación CTC sobre logits de caracteres o subpalabras. Esto implica un encoder de secuencia (típicamente convolucional o transformer) seguido de una proyección a un vocabulario multilingüe compartido, sin decodificador autoregresivo. La información disponible no detalla el número de capas, la dimensión del modelo ni el tamaño de los segmentos de audio de entrada, por lo que esos datos deben considerarse no disponibles.

El entrenamiento se asocia al corpus `facebook/omnilingual-asr-corpus` y al artículo arXiv 2511.09690, que documentan el proyecto Omnilingual ASR. No se ha detallado en la información proporcionada el número de tokens o de horas de audio utilizadas, la composición del dataset ni si se aplicaron fases de RLHF o DPO (procedimientos habituales en modelos de lenguaje pero poco frecuentes en ASR CTC). Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz a texto (ASR) para más de mil lenguas identificadas por código ISO 639-3.
- Salida con timestamps alineados por carácter o subpalabra, derivable de la matriz CTC (según el comportamiento estándar de los modelos CTC; no confirmado explícitamente en la ficha).
- Reconocimiento multilingüe sin necesidad de cambiar de checkpoint ni de especificar el idioma en el caso general, si bien la información disponible no confirma si el modelo admite «language conditioning» explícito.
- Procesamiento de audio de un solo canal y mono; detalles de frecuencia de muestreo no disponibles.
- No soporta, según la información disponible: tool calling, function calling, razonamiento multi-paso, generación de código, visión, audio en salida ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado y transcripción de archivos de audio y vídeo en plataformas de contenido: el modelo transcribe directamente con CTC, sin decodificador autoregresivo, lo que permite procesar lotes grandes con menor coste computacional por hora de audio.
- Archivado de patrimonio lingüístico: la cobertura de más de mil lenguas permite transcribir grabaciones de idiomas sin recursos, combinando varios idiomas en un único pipeline sin entrenar un modelo por lengua.
- Actas y transcripciones de reuniones internas: integrable en `transformers` con `pipeline("automatic-speech-recognition")`, procesa audio mono y devuelve texto plano sin requerir un paso de generación adicional.
- Investigación en ASR multilingüe: sirve como línea base para evaluar técnicas de adaptación a dominio o como punto de partida para comparar cobertura lingüística frente a Whisper o MMS.
- Indexación y búsqueda de archivos de audio: al convertir audio en texto transcribible, facilita la construcción de índices de búsqueda semántica o por palabras clave en repositorios de podcast, radio o llamadas.
- Transcripción en tiempo casi real con GPU moderada: el coste de inferencia CTC, sin decodificación secuencial, permite servir peticiones de audio corto con baja latencia en una GPU consumer (A10/RTX 4090) para aplicaciones de atención al cliente o dictado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en bfloat16 (el repo pesa 2,0 GB y el modelo tiene ~976 millones de parámetros); en fp32 se situaría en torno a 4 GB.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM en bfloat16, incluyendo RTX 3060, RTX 4070/4080, RTX 4090, A10G, L4, A100 y H100. En consumer GPU es plenamente viable.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `text-generation-inference`/TGI (compatibilidad con endpoints declarada en `endpoints_compatible`), `vLLM` (no confirmado para la arquitectura `omniasr_ctc`), `llama.cpp`/`Ollama` (no confirmado sin una conversión a GGUF publicada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Cobertura de idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `voicewell/omniasr-ctc-1b-v2-bfloat16` | ~976 M | >1.000 idiomas | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `hf-audio/omniasr-ctc-1b-v2` (base) | ~976 M | >1.000 idiomas | Apache 2.0 | Hugging Face |
| Whisper large-v3 (OpenAI) | 1.550 M | ~99 idiomas | MIT | Hugging Face, múltiples demos |
| MMS (Meta) | desde ~300 M hasta 1.000 M+ según checkpoint | >1.100 idiomas en la familia | CC-BY-NC (verificar) | Hugging Face |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks comparativos en la información proporcionada. La principal diferencia de OmniASR frente a Whisper es la decodificación CTC (sin decodificador autoregresivo) y una cobertura lingüística mucho más amplia; frente a MMS, el uso de la licencia Apache 2.0 (frente a la CC-BY-NC de MMS en varios checkpoints) facilita su uso comercial.

## Limitaciones y advertencias

- La versión bfloat16 se ha generado a partir de `hf-audio/omniasr-ctc-1b-v2`; conviene validar la calidad de transcripción frente al modelo base en las lenguas de interés, ya que no se documentan métricas de degradación por la cuantización.
- Modelo exclusivamente ASR: no genera texto libre, no responde preguntas ni procesa texto; no sirve para tareas de razonamiento o agentes.
- El repositorio no documenta el tamaño de ventana de audio ni el máximo de duración por segmento, por lo que hay que trocear audios largos manualmente.
- Riesgo de errores en lenguas con muy pocos datos: la cobertura declarada de más de mil idiomas no implica la misma calidad por lengua.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del corpus `facebook/omnilingual-asr-corpus` y del artículo de referencia si se publica un modelo derivado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que la versión cuantizada no ha sido validada ampliamente por la comunidad.
- No se dispone de datos de sesgos por acento, género o variedad dialectal; la información de la model card es mínima (solo metadatos YAML de idiomas y licencia).

## Enlaces

- Hugging Face: https://huggingface.co/voicewell/omniasr-ctc-1b-v2-bfloat16
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-1b-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Artículo de referencia: https://arxiv.org/abs/2511.09690
