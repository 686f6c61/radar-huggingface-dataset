# yuri-rod/nemotron-3.5-asr-ptbr-mlx-8bit

## Resumen

Este repositorio contiene una conversión a MLX y cuantización a 8 bits del modelo `ottema/nemotron-3.5-asr-ptbr`, un sistema de reconocimiento automático del habla (ASR) especializado en portugués de Brasil. El modelo original parte de `nvidia/nemotron-3.5-asr-streaming-0.6b`, un ASR multilingüe de NVIDIA con arquitectura FastConformer-RNN-T y streaming cache-aware, que ottema afinó sobre aproximadamente 264 horas de habla brasileña real procedente de CORAA, MLS PT y Common Voice 9 PT.

El resultado es un modelo de 637.991.968 parámetros (0,64B) que mejora sustancialmente al modelo base en habla espontánea: 20,96% WER en el split de test de CORAA frente al 31,87% del base y el 25,15% de Whisper Large v3. La conversión de yuri-rod mantiene esa precisión en formato MLX con pesos de 8 bits, lo que permite ejecutarlo localmente en Apple Silicon con un rendimiento de 47x tiempo real sobre un M5 Pro.

La relevancia práctica es doble: por un lado, ofrece transcripción pt-BR de calidad en hardware de consumo (el repo ocupa 0,8 GB); por otro, demuestra que la cuantización a 8 bits con grupo de 64 es prácticamente gratuita en precisión (8,09% WER frente a 8,07% en bf16 en FLEURS) y duplica la velocidad respecto a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNN-T (encoder Conformer con decodificador RNN-T), streaming cache-aware |
| Parametros totales | 637.991.968 (0,64B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de streaming cache-aware, valor numérico no publicado) |
| Tipos de cuantizacion | 8 bits afín (group size 64) en capas lineales y embeddings; convoluciones y normalizaciones en bf16 |
| Idiomas soportados | portugués (pt), con `default_language` fijado a pt-BR |
| Licencia | OpenMDW 1.1 (pesos afinados); modelo base bajo NVIDIA Open Model License |
| Formato de pesos | safetensors (MLX), librería mlx-audio |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-RNN-T de NVIDIA de 0,6B parámetros con soporte nativo de streaming cache-aware, lo que permite transcripción incremental con estado persistente entre fragmentos de audio. Sobre esa base, ottema realizó un fine-tuning supervisado con unas 264 horas de audio brasileño: CORAA (habla espontánea, CC BY-SA 4.0), MLS PT (CC BY 4.0) y Common Voice 9 PT (CC0). El ajuste se orientó a habla conversacional real, no a lectura de textos, y por ello el modelo produce salida en minúsculas y sin puntuación: es una decisión del entrenamiento, no un defecto de la conversión.

La conversión a MLX se hizo con la herramienta `mlx_audio.stt.models.nemotron_asr.convert`, partiendo del commit `28f18acf7a1d26d088955d4de5fdb6c7ebff2e52` del modelo de ottema, con `--dtype bfloat16 -q --q-bits 8 --q-group-size 64`. Las capas lineales y los embeddings se cuantizan a 8 bits afín con grupo de 64; las convoluciones y normalizaciones permanecen en bf16. No se aplicaron técnicas de RLHF ni DPO: es un modelo ASR puramente supervisado.

## Capacidades

- Transcripción de voz a texto en portugués de Brasil, con especial rendimiento en habla espontánea y conversacional.
- Streaming cache-aware: procesa audio de forma incremental manteniendo caché de estado, apto para transcripción en tiempo real.
- Marcas temporales a nivel de token (inicio y fin), agrupadas en oraciones, útiles para subtitulado y alineación.
- Salida en minúsculas y sin puntuación, coherente con el formato de entrenamiento.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- Capacidad multilingüe limitada al portugués en esta conversión (el base es multilingüe, pero el fine-tuning y la configuración por defecto están orientados a pt-BR).
- No dispone de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado automático de vídeo en portugués de Brasil: las marcas temporales por token permiten generar subtítulos alineados sin post-procesado adicional, y el rendimiento de 47x tiempo real hace viable procesar horas de material en minutos.
- Transcripción de reuniones y llamadas: el modelo está afinado sobre habla espontánea (CORAA), el escenario donde supera claramente al base y a Whisper Large v3, por lo que es adecuado para audio de sala con solapamientos y ruido moderado.
- Dictado local en macOS: al ejecutarse sobre MLX en Apple Silicon con 0,8 GB de pesos, puede integrarse en aplicaciones de escritorio que transcriban micrófono en streaming sin enviar audio a terceros.
- Análisis de atención al cliente: transcripción por lotes de grabaciones de call center en pt-BR para alimentar sistemas de análisis de sentimiento o control de calidad, aprovechando el throughput alto en hardware de consumo.
- Accesibilidad y documentación: generación de transcripciones de clases, entrevistas o podcasts brasileños, con la ventaja de que el modelo corre en local y evita problemas de privacidad.
- Preprocesado de datasets de voz: conversión rápida de audio a texto para construir corpus etiquetados o para verificación cruzada de transcripciones existentes en proyectos de investigación en pt-BR.
- Prototipado en pipelines de investigación: la API de `mlx-audio` permite cargar el modelo con una línea y obtener tokens con timestamps, lo que facilita experimentos de alineación forzada o diarización posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card. WER y CER normalizados (minúsculas, sin puntuación). La comparativa FLEURS se realizó sobre los primeros 300 clips del split de test `pt_br` (unos 62 minutos de audio) en un M5 Pro con decodificación greedy y modo offline. La velocidad se expresa como segundos de audio procesados por segundo de reloj.

| Pesos | WER (FLEURS) | CER (FLEURS) | Velocidad |
|---|---:|---:|---:|
| bf16 | 8,07% | 3,89% | 20x |
| 8 bits (este modelo) | 8,09% | 3,96% | 47x |
| 4 bits | 11,08% | 4,79% | 49x |

Comparativa en CORAA (habla espontánea, split de test), según la model card del modelo base de ottema:

| Modelo | WER (CORAA) |
|---|---:|
| ottema/nemotron-3.5-asr-ptbr (fine-tune) | 20,96% |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base) | 31,87% |
| Whisper Large v3 | 25,15% |

Nota del autor: en FLEURS (habla leída y limpia) el modelo base ya obtiene 7,37% WER con la conversión de 8 bits de `mlx-community`, por lo que la ventaja del fine-tune se concentra en audio conversacional.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 0,8 GB, por lo que la inferencia en 8 bits requiere del orden de 1 GB de memoria unificada, más el overhead de activaciones y caché de streaming.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4, M5 y variantes Pro/Max/Ultra) con MLX; los datos de rendimiento publicados corresponden a un M5 Pro.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- No está pensado para GPU NVIDIA o AMD: la conversión es específica de MLX y no se distribuyen pesos GGUF ni formatos para vLLM, TGI o llama.cpp.
- Opciones de despliegue: librería `mlx-audio` 0.6.7 o superior, tanto por API Python (`mlx_audio.stt.load`) como por CLI (`python -m mlx_audio.stt.generate`).
- Throughput: 47x tiempo real en 8 bits sobre M5 Pro (frente a 20x en bf16); la latencia por fragmento en streaming no está publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/streaming | WER CORAA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (8 bits MLX) | 0,64B | Streaming cache-aware | 20,96% (heredado del fine-tune) | OpenMDW 1.1 | Hugging Face, MLX |
| ottema/nemotron-3.5-asr-ptbr (bf16) | 0,64B | Streaming cache-aware | 20,96% | OpenMDW 1.1 | Hugging Face, NeMo |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | Streaming cache-aware | 31,87% | NVIDIA Open Model License | Hugging Face |
| Whisper Large v3 | 1,55B (aprox.) | No streaming nativo | 25,15% | MIT (pesos) | Hugging Face, múltiples runtimes |

El fine-tune de ottema y esta conversión comparten arquitectura y precisión efectiva; la diferencia es el formato y el runtime. Frente a Whisper Large v3, este modelo es menos de la mitad de tamaño y obtiene mejor WER en habla espontánea brasileña, aunque Whisper ofrece multilingüismo amplio y puntuación nativa.

## Limitaciones y advertencias

- Salida en minúsculas y sin puntuación: cualquier caso de uso que requiera texto formateado necesita un post-proceso (capitalización, puntuación, segmentación) que el modelo no realiza.
- Especializado en pt-BR: aunque el modelo base es multilingüe, el fine-tuning y la configuración por defecto están orientados a portugués de Brasil; el rendimiento en portugués europeo u otros idiomas no está documentado y probablemente sea inferior.
- Sesgos de los datos de entrenamiento: CORAA, MLS y Common Voice no representan por igual todos los acentos, registros y edades; es esperable un rendimiento desigual según variedad dialectal y calidad de micrófono.
- Riesgo de alucinación en ASR: en segmentos con ruido, silencios largos o habla solapada el modelo puede generar texto plausible no pronunciado; conviene validar en el dominio propio antes de producción.
- Restricciones de licencia: los pesos afinados están bajo OpenMDW 1.1 y el modelo base bajo NVIDIA Open Model License; es necesario revisar ambas para uso comercial, y los datos de entrenamiento añaden condiciones (CORAA CC BY-SA 4.0, MLS CC BY 4.0, Common Voice CC0).
- Dependencia de plataforma: los pesos son MLX y solo se ejecutan en Apple Silicon con `mlx-audio` 0.6.7+; no hay conversión a GGUF, ONNX ni formatos para GPU NVIDIA.
- Advertencia del propio autor: en habla leída y limpia el modelo base ya rinde bien, así que la ventaja de este fine-tune se limita al audio conversacional; conviene evaluar con datos propios antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuri-rod/nemotron-3.5-asr-ptbr-mlx-8bit
- Árbol de archivos: https://huggingface.co/yuri-rod/nemotron-3.5-asr-ptbr-mlx-8bit/tree/main
- Modelo base del fine-tune: https://huggingface.co/ottema/nemotron-3.5-asr-ptbr
- Modelo original de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversión de referencia del base en 8 bits: https://huggingface.co/mlx-community/nemotron-3.5-asr-streaming-0.6b-8bit
- Librería mlx-audio: https://github.com/Blaizzy/mlx-audio
- Documentación de Nemotron ASR en mlx-speech: https://github.com/appautomaton/mlx-speech/blob/main/docs/nemotron-asr.md
- README del modelo base en GitHub: https://github.com/weyan618/nemotron-asr/blob/main/nemotron-asr/nemotron-3.5-asr-streaming-0.6b/README.md
- Página de modelos Nemotron de NVIDIA: https://developer.nvidia.com/topics/ai/nemotron
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
