# stfotso/omniasr-ctc-1b-v2_fine_tuned_ghomala

## Resumen

El modelo `stfotso/omniasr-ctc-1b-v2_fine_tuned_ghomala` es un sistema de reconocimiento automatico del habla (ASR) especializado en ghomala' (ISO 639-3: `bbj`), una lengua grassfields-bantu del grupo bamileke hablada en el oeste de Camerun, concretamente en el dialecto de Bandjoun. Lo desarrolla el usuario stfotso mediante ajuste fino del modelo base `hf-audio/omniasr-ctc-1b-v2` de Meta AI y Hugging Face Audio, publicado bajo licencia Apache 2.0.

El modelo resuelve un problema de baja representacion: las lenguas de bajos recursos como el ghomala' apenas cuentan con sistemas ASR funcionales, y este ajuste fino aporta una transcripcion con diacriticos tonales (ortografia normalizada en Unicode NFC) sobre un corpus de audio eclesiastico. Con 975,7 millones de parametros reales (el autor declara 1,05B), arquitectura CTC sobre el encoder de Omnilingual ASR y una ventana de inferencia por utterance (no un modelo generativo de contexto largo), esta pensado para transcripcion de audio de 16 kHz mono.

Es relevante ahora porque demuestra que un ajuste fino ligero (1,4 horas en una unica NVIDIA L4) sobre un modelo multilingue de 1B puede alcanzar un CER del 6,81 % en una lengua africana de bajos recursos, y porque publica una comparativa interna entre las variantes de 300M, 1B y 3B del mismo backbone. El repositorio tiene 3,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabeza CTC (Omnilingual ASR CTC v2) |
| Parametros totales | 975.674.928 (declarado como 1,05B por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ASR por utterance; se entrena/infiere sobre segmentos de audio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16/float32) |
| Idiomas soportados | ghomala' (`bbj`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone `hf-audio/omniasr-ctc-1b-v2`, un encoder transformer con cabeza de clasificacion temporal conexionista (CTC) para ASR. El ajuste fino conserva la arquitectura del modelo base y reemplaza la salida por el vocabulario ghomala' con ortografia normalizada en Unicode NFC, incluyendo diacriticos tonales. El entrenamiento se realizo con AdamW (`lr=1e-5`, warmup lineal de 300 pasos y decaimiento lineal), precision `bfloat16`, 5.000 pasos y una unica NVIDIA L4 de 24 GB, con un tiempo total de 5.082 segundos (aproximadamente 1,4 horas).

Los datos de entrenamiento suman 8.119 utterances (17,04 horas) procedentes de la Ghomala Spoken Bible (licencia CC-BY-4.0) y del corpus de audio en ghomala' de jw.org. La evaluacion se hizo sobre el split de test reservado de la Ghomala Spoken Bible: 426 utterances limpias (0,95 horas) de 16 capitulos no vistos. No se documenta uso de RLHF ni DPO, lo cual es coherente con un modelo CTC supervisado.

## Capacidades

- Reconocimiento automatico del habla en ghomala' (dialecto de Bandjoun) a partir de audio de 16 kHz mono.
- Transcripcion con diacriticos tonales en ortografia normalizada Unicode NFC.
- Transcripcion sin marcas de tono como variante de salida (metricas CER/WER calculadas en ambos modos).
- Inferencia por utterance: no es un modelo generativo de texto ni soporta contexto conversacional largo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta vision ni audio multimodal mas alla de la entrada de voz.
- Capacidad multilingue limitada al ghomala'; no se declara transferencia a otras lenguas.
- Compatible con `transformers >= 5.24` mediante `AutoModelForCTC` y `AutoProcessor`.

## Casos de uso

- Transcripcion de sermon y material religioso: el modelo se entreno sobre la Ghomala Spoken Bible y el corpus de jw.org, por lo que es adecuado para digitalizar y buscar contenido de audio eclesiastico en ghomala' con CER del 6,81 %.
- Preservacion linguistica y archivo: permite convertir grabaciones de hablantes nativos en texto con diacriticos tonales, facilitando corpus escritos para linguistas y para la documentacion del ghomala'.
- Subtitulado de video y audio comunitario: al trabajar sobre segmentos de 16 kHz mono, se puede integrar en pipelines de subtitulado para medios locales o radios comunitarias del oeste de Camerun.
- Investigacion en ASR de bajos recursos: sirve como punto de partida (fine-tuning) para otras lenguas grassfields-bantu, dado su bajo coste de adaptacion (1,4 h en una L4).
- Educacion y alfabetizacion: transcripcion de material didactico oral en ghomala' para generar textos de apoyo con ortografia tonal correcta.
- Evaluacion comparativa de tamano de modelo: util para estudiar el compromiso entre precision (CER) y coste computacional frente a las variantes de 300M y 3B del mismo backbone.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test reservado de la Ghomala Spoken Bible (426 utterances, 0,95 horas, 16 capitulos no vistos). Los valores no estan verificados de forma independiente (`verified: false`).

| Modelo | Parametros | CER con tonos | CER sin tonos | WER con tonos | WER sin tonos | Precision de tonos |
|---|---|---|---|---|---|---|
| CTC 300M v2 | 326M | 7,45 % | 4,12 % | 23,94 % | 12,42 % | 24,33 % |
| CTC 1B v2 (este modelo) | 1,05B | 6,81 % | 3,47 % | 21,98 % | 10,48 % | 28,59 % |
| CTC 3B v2 | 3,08B | ~5,8 % | ~2,9 % | ~18,9 % | ~9,1 % | ~32,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-4 GB en bfloat16/float16 para los 975,7M de parametros, mas overhead del procesador de audio; el repositorio completo ocupa 3,9 GB.
- GPU recomendadas: NVIDIA L4 (la usada en el entrenamiento), A100, H100 para lotes grandes; RTX 4090 y RTX 3090 son suficientes para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, etc.); tambien en Apple Silicon via MPS segun el codigo de ejemplo del autor.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `AutoProcessor`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo es CTC, no generativo, por lo que el ecosistema de servidores LLM no aplica directamente).
- Latencia y throughput: no disponibles de forma oficial; el entrenamiento de 5.000 pasos tardo 5.082 s en una L4, lo que da una referencia del coste computacional, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test Ghomala) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniasr-ctc-1b-v2_fine_tuned_ghomala (este) | 975,7M | no disponible | 6,81 % | Apache 2.0 | Hugging Face |
| omniasr-ctc-300M v2 fine-tuned Ghomala | 326M | no disponible | 7,45 % | Apache 2.0 | Hugging Face (mismo autor) |
| omniasr-ctc-3B v2 fine-tuned Ghomala | 3,08B | no disponible | ~5,8 % | Apache 2.0 | Hugging Face (mismo autor) |
| hf-audio/omniasr-ctc-1b-v2 (modelo base) | ~1,05B | no disponible | no disponible (multilingue) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo solo cubre el ghomala' en el dialecto de Bandjoun; no se garantiza su rendimiento en otras variantes o lenguas vecinas.
- El corpus de entrenamiento (17,04 horas) es pequeno y de dominio religioso, lo que puede introducir sesgo de dominio y degradar el rendimiento en conversacion espontanea o ruido ambiental.
- Riesgo de alucinacion y errores de transcripcion, especialmente en la prediccion de tonos: la precision de tonos es del 28,59 %, por lo que las marcas tonales son poco fiables.
- El CER sin tonos (3,47 %) es notablemente mejor que con tonos (6,81 %), lo que sugiere que la ortografia tonal es el principal punto debil.
- Los resultados de benchmarks estan declarados por el autor y no verificados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos (Ghomala Spoken Bible CC-BY-4.0, jw.org) pueden tener condiciones adicionales que conviene revisar.
- No es un modelo generativo: no soporta dialogo, tool calling ni agentes; su uso esta acotado a transcripcion de audio.
- Requiere audio de 16 kHz mono; otras frecuencias o canales deben remuestrearse previamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stfotso/omniasr-ctc-1b-v2_fine_tuned_ghomala
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-1b-v2
- Dataset Ghomala Spoken Bible: https://huggingface.co/datasets/flagship-ai/ghomala-spoken-bible
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
