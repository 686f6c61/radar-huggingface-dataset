# webkul/hinglish-asr-transcribe2-nano-fintuned-int8

## Resumen
`webkul/hinglish-asr-transcribe2-nano-fintuned-int8` es un checkpoint de reconocimiento automático de voz (ASR) para audio "Hinglish" (code-switching hindi-inglés), derivado de `CohereLabs/cohere-transcribe-2.0-nano` mediante un fine-tune de parametros completos y posteriormente cuantizado a INT8 con bitsandbytes. El objetivo concreto es resolver un problema especifico y afin: transcribir conversaciones en las que hablantes alternan hindi e inglés dentro de la misma frase, produciendo salidas en hindi romanizado y en inglés, tal como aparece en los datos de entrenamiento. La particularidad clave es que el modelo no transcribe en el alfabeto devanagari, sino en el estilo romanizado que muestra el conjunto de entrenamiento.

El checkpoint ocupa aproximadamente 561 MB (el repo pesa 0,6 GB), lo que facilita el despliegue en GPUs CUDA modestas. El autor publica resultados internos sobre un conjunto congelado de 321 ejemplos (unos 100,2 minutos de audio): 7,04 % WER con normalización ITN (inverse text normalization) y 4,72 % CER con ITN; en modo bruto, 7,07 % WER y 4,76 % CER. Se trata de cifras del propio proyecto, no de benchmarks verificados de forma independiente.

La arquitectura base se mantiene intacta respecto al modelo original: un encoder FastConformer de 24 capas y un decoder Transformer de 4 capas. La cuantización INT8 solo afecta a las capas lineales del checkpoint ya afinado, sin cambios estructurales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: FastConformer (24 capas) + Transformer (4 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (bitsandbytes, `llm_int8_threshold=6.0`) |
| Idiomas soportados | Hindi, inglés e Hinglish (code-switching) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (quantizado en 8 bits), acompañado de `config.json`, `generation_config.json`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja` y `alignment_tokenizer/` |
| Tarea (pipeline) | Automatic speech recognition |
| Tamano del repo | 0,6 GB |
| Entrada de audio | Mono, 16 kHz |
| Modelo base | `CohereLabs/cohere-transcribe-2.0-nano` |

## Arquitectura y entrenamiento
El modelo es un encoder-decoder de speech-to-text sin cambios respecto al Cohere Transcribe 2 Nano: un encoder FastConformer de 24 capas que convierte la forma de onda mono de 16 kHz en representaciones acústicas, y un decoder Transformer de 4 capas que genera los tokens de la transcripción. La cuantización aplicada es bitsandbytes 8-bit sobre capas lineales (`llm_int8_threshold=6.0`); el autor no describe ningún cambio arquitectónico en la versión INT8.

El entrenamiento consistió en un fine-tuning supervisado de parametros completos sobre el modelo base (incluyendo capacidades propias de vocabulario Hinglish romanizado) y, después, cuantización para reducir el tamaño. Los datos de entrenamiento no se detallan en la model card (composición, número de tokens, si hubo RLHF o DPO no aparecen). El autor menciona un conjunto de evaluación congelado de 321 ejemplos y 100,2 minutos de audio, con métricas WER y CER calculadas bajo la normalización y tokenización del proyecto, incluyendo una variante con ITN.

## Capacidades
- Transcripción de voz a texto en escenarios de code-switching hindi-inglés.
- Salida en hindi romanizado e inglés, coherente con el estilo presente en los datos de entrenamiento.
- Salida en modo verbo (verbatim) mediante `transcript_mode="verbatim"`.
- Detección automática del idioma (`language=None`) al construir la petición de transcripción.
- Soporte de audio mono a 16 kHz con preprocesado integrado a través de `AutoProcessor`.
- Componentes de alineación (archivo `alignment_tokenizer/`) previstos para tareas de alineación temporal.
- Uso mediante la API `apply_transcription_request` de Transformers, no solo ASR convencional.
- No se documentan capacidades de visión, audio nativo adicional (más allá del propio audio de entrada en ASR), agentes o tool calling.

## Casos de uso
- Transcripción de llamadas de atención al cliente en la India: conversaciones reales entre clientes y agentes suelen mezclar hindi e inglés en la misma frase. El modelo produce la transcripción completa en formato romanizado, que es el que suelen manejar los equipos de operaciones. Al ser un modelo de 561 MB, se puede servir en GPUs CUDA modestas.
- Subtitulado o actas de reuniones internas con言语 mixto hindi-inglés, con el ajuste de la salida verbo (`transcript_mode="verbatim"`) para no perder muletillas ni términos técnicos en inglés.
- Generación de datos de entrenamiento para modelos de NLP: transcripciones de horas de audio en code-switching etiquetadas como hindi romanizado e inglés, útiles para crear datasets de texto entremezclado.
- Análisis de contenido de podcasts, vídeos o entrevistas de creadores indios que hablan en Hinglish, para indexación y búsqueda por texto.
- Accesibilidad en aplicaciones móviles: transcripción en tiempo casi real (según la GPU) de mensajes de voz en apps de mensajería para usuarios que alternan idiomas.
- Sistemas de búsqueda en archivos de audio de medios sociales: convertit el audio en texto romanizado de bajo coste computacional para construir un índice invertido y habilitar búsquedas semánticas sobre horas de contenido.
- Investigación sobre ASR code-switching: base de comparación reproducible (junto con las métricas del autor y el conjunto congelado de 321 ejemplos) para evaluar técnicas de cuantización INT8 en modelos ASR nano.

## Benchmarks y rendimiento
El autor publica resultados internos sobre un conjunto congelado de 321 ejemplos (aprox. 100,2 minutos de audio), con normalización y tokenización propias. Se muestran a continuación:

| Configuracion | ITN WER | ITN CER | Raw WER | Raw CER |
|---|---|---|---|---|
| Checkpoint INT8 (este modelo) | 7,04 % | 4,72 % | 7,07 % | 4,76 % |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos externos (MMLU, HumanEval, etc. no aplican a ASR). Las cifras anteriores son del propio proyecto y no estan verificadas de forma independiente.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; el checkpoint pesa unos 561 MB en disco, lo que en inferencia con activaciones y buffers de audio debería mantenerse en un rango de pocos gigabytes en GPUs CUDA. El autor no ofrece cifras de VRAM medidas.
- GPU recomendadas: cualquier GPU CUDA compatible con PyTorch, Transformers, Accelerate y bitsandbytes (p. ej., RTX 3090/4090, A100, H100, L4). El autor no especifica recomendaciones concretas.
- Cabe en GPUs de consumo: sí previsiblemente en cualquier GPU CUDA con al menos unos pocos GB de VRAM (p. ej., RTX 3060 12 GB, RTX 4060 Ti 16 GB), dado el pequeño tamaño del checkpoint INT8. No obstante, no se han publicado pruebas concretas por modelo de GPU.
- Opciones de despliegue: Transformers con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, Accelerate y bitsandbytes. El autor indica que es una configuración destinada a CUDA y que la carga en CPU no está soportada por esta release; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint (no aplicable en ASR con bitsandbytes INT8).
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | ASR Hinglish |
|---|---|---|---|---|---|
| `webkul/hinglish-asr-transcribe2-nano-fintuned-int8` | FastConformer 24L + Transformer 4L, INT8 | no disponible | no disponible | Apache-2.0 | Sí, salida romanizada |
| `CohereLabs/cohere-transcribe-2.0-nano` (base) | FastConformer 24L + Transformer 4L | no disponible | no disponible | no disponible | No específico; base general |
| Otros modelos ASR Hinglish (p. ej., Whisper fine-tunes) | Whisper encoder-decoder | no disponible | no disponible | variable | variable; no confirmado |

Comparativa detallada con alternativas concretas: no disponible. Las cifras de rendimiento comparativo entre este modelo y los de la tabla no se han publicado.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor. Al haberse afinado sobre un corpus concreto con estilo romanizado, es probable que reproduzca las particularidades dialectales y de registro de ese corpus, pero no hay análisis de sesgo publicado.
- Riesgo de alucinación: como todo modelo generativo ASR, puede producir texto plausible en pasajes inaudibles o con ruido; no se han publicado tasas de alucinación concretas.
- Limitaciones de contexto e idioma: soporte enfosado en hindi, inglés e Hinglish; no se ha documentado rendimiento en otras lenguas o en variantes dialectales del hindi. El estilo de salida es romanizado, no devanagari.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con las obligaciones de atribución y conservación de avisos de licencia. Se debe revisar la licencia del modelo base `CohereLabs/cohere-transcribe-2.0-nano` (no disponible en la información proporcionada) para confirmar compatibilidad de redistribución.
- Caveats para producción: la cuantización bitsandbytes INT8 depende de CUDA y de versiones compatibles de PyTorch, Transformers, Accelerate y bitsandbytes; no hay soporte de carga en CPU documentado. Los resultados publicados (7,04 % WER con ITN, 4,72 % CER con ITN) son internos y no verificados de forma independiente; no hay benchmarks externos.
- El conjunto de evaluación (321 ejemplos, 100,2 min) es pequeño, por lo que las métricas tienen margen de variación alto en dominios distintos.
- La salida depende del `transcript_mode` y del estilo de los datos de entrenamiento; en entornos con convenciones de transcripción distintas (por ejemplo, con puntuación o capitalización fija) puede requerir postprocesado.
- No se documentan capacidades de agentes, tool calling ni razonamiento multi-paso; es un modelo ASR puro.

## Enlaces
- Hugging Face: https://huggingface.co/webkul/hinglish-asr-transcribe2-nano-fintuned-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repo de ejemplo/salida del fine-tune (citado en la model card): https://huggingface.co/webkul/hinglish-asr-transcribe2-nano-finetuned
- Repositorios y documentación adicionales: no disponibles en la información proporcionada.
