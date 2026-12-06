# ThakiCloud/Thaki-ASR-KO-Dialects-v1

## Resumen

Thaki-ASR-KO-Dialects-v1 es un ajuste fino (fine-tune) de Qwen3-ASR-1.7B, publicado por ThakiCloud, especializado en reconocimiento automatico del habla (ASR) para cinco dialectos regionales del coreano: Gangwon, Gyeongsang, Jeolla, Jeju y Chungcheong, manteniendo intacto el coreano estandar. El modelo parte del checkpoint base Qwen/Qwen3-ASR-1.7B (licencia Apache-2.0) y se entrena con ajuste completo de parametros, incluido el codificador de audio, con pesos maestros en FP32 y una sola epoca.

El problema que aborda es la degradacion del reconocimiento en variedades dialectales del coreano, especialmente el jeju (제주어), donde el modelo base presenta tasas de error muy elevadas. Segun las mediciones del autor, la tasa de error de caracteres (CER) agrupada en los conjuntos de prueba sellados de dialectos baja del 13,52% al 10,81% (una mejora relativa del 20,1%), con mejora en las cinco regiones y sin degradacion en coreano estandar (Zeroth-Korean pasa de 3,83% a 3,66%).

Es relevante porque demuestra que un fine-tune relativamente economico (289,6 horas de audio dialectal de AI Hub mas el conjunto de entrenamiento Zeroth-Korean) puede mejorar de forma sustancial el rendimiento en dialectos sin sacrificar el dominio estandar. No obstante, el propio autor lo describe como una "research-gate release", no como un modelo validado para produccion. El checkpoint tiene 2.038.052.480 parametros y un tamano de repositorio de 8,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer multimodal audio-texto, herencia de Qwen3-ASR-1.7B) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint bf16 cargable; el autor no documenta cuantizaciones) |
| Idiomas soportados | coreano (ko); acepta los otros 51 idiomas del modelo base, no evaluados |
| Licencia | Apache-2.0 (pesos); sin audio ni transcripciones de AI Hub incluidos |
| Formato de pesos | safetensors (checkpoint unico cargable en bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-1.7B, un modelo de reconocimiento automatico del habla que combina un codificador de audio con un decodificador de lenguaje de tipo transformer. El ajuste fino es de parametros completos, incluyendo el codificador de audio, con pesos maestros en FP32 y una sola epoca de entrenamiento. No se documentan innovaciones arquitectonicas propias; el checkpoint es un reemplazo directo (drop-in replacement) del modelo base y se usa con el paquete oficial `qwen-asr`.

Los datos de entrenamiento consisten en 289,6 horas de audio dialectal coreano de AI Hub (cinco regiones, con un maximo de 60 horas por region) mas el conjunto de entrenamiento Zeroth-Korean (19.233 enunciados). El autor define puertas de evaluacion pre-registradas: GD1 exige una mejora agrupada de CER dialectal de al menos el 15% sin regresion regional, y GD2 exige que Zeroth-Korean no empeore mas de 0,3 puntos porcentuales respecto al base. Ambas se superaron. La decodificacion empleada en todas las cifras es greedy (`do_sample=False`), con `language="Korean"` forzado, `max_new_tokens=256` e inferencia en bf16 sobre una H100.

## Capacidades

- Reconocimiento automatico del habla en coreano, con mejora especifica en cinco dialectos regionales (Gangwon, Gyeongsang, Jeolla, Jeju, Chungcheong).
- Transcripcion de audio de 16 kHz mono en formato WAV, ya sea desde ruta local, URL o tupla (array numpy, frecuencia de muestreo).
- Mantenimiento del rendimiento en coreano estandar de lectura (Zeroth-Korean).
- Soporte de los otros 51 idiomas del modelo base, aunque no evaluados por el autor.
- Salida con convenciones de transcripcion heredadas de las etiquetas de entrenamiento: forma hablada sin normalizacion de puntuacion (AI Hub) y numeros escritos en coreano (Zeroth-Korean), con mayor frecuencia de numerales coreanos que el modelo base.
- Procesamiento por lotes con `max_inference_batch_size=16`.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion de archivos de audio dialectal coreano: el modelo reduce la CER agrupada del 13,52% al 10,81% en los conjuntos de prueba sellados, por lo que es adecuado para digitalizar grabaciones de hablantes de Gangwon, Gyeongsang, Jeolla, Jeju y Chungcheong.
- Investigacion linguistica sobre el jeju (제주어): la mejora mas pronunciada se da en el split dialectal de Jeju (CER del 39,07% al 28,44%), lo que lo hace util para corpus y estudios de esta variedad.
- Archivado y preservacion de patrimonio oral: la mejora en dialectos permite transcribir entrevistas y grabaciones historicas con menor tasa de error que el modelo base.
- Generacion de subtitulos para contenido regional coreano: con decodificacion greedy determinista y salida en forma hablada, encaja en pipelines de subtitulado de material dialectal.
- Punto de partida para fine-tunes posteriores: al ser un checkpoint compatible con `qwen-asr` y licencia Apache-2.0, sirve como base para adaptaciones a dominios o regiones adicionales.
- Evaluacion comparativa de ASR en coreano: sus conjuntos de prueba sellados y sus puertas pre-registradas permiten reproducir la comparacion frente al modelo base con la misma decodificacion y hardware.
- Prototipado en investigacion: el autor lo presenta como research-gate release, adecuado para experimentos controlados con audio limpio de un solo canal.

## Benchmarks y rendimiento

Resultados de CER medidos por el autor sobre conjuntos de prueba sellados, misma decodificacion y hardware (1x H100 NVL), comparando el modelo base con este checkpoint:

| Region | n utts | CER base | CER v1 | Cambio relativo |
|---|---|---|---|---|
| Gangwon (강원) | 300 | 10,62% | 8,29% | −21,9% |
| Gyeongsang (경상) | 300 | 5,94% | 4,97% | −16,4% |
| Jeolla (전라) | 300 | 13,43% | 11,94% | −11,1% |
| Jeju (제주) | 300 | 31,55% | 23,62% | −25,1% |
| Chungcheong (충청) | 195 | 8,51% | 6,63% | −22,1% |
| Agrupado (1.395 utts / 25.332 caracteres) | 1.395 | 13,52% | 10,81% | −20,1% |
| Media ponderada por enunciado | 1.395 | 14,42% | 11,43% | −20,7% |

Desglose dialectal frente a estandar en los conjuntos de prueba:

| Split | n | CER base | CER v1 | Cambio relativo |
|---|---|---|---|---|
| Jeju · dialectal | 134 | 39,07% | 28,44% | −27,2% |
| Jeju · estandar | 166 | 24,15% | 18,88% | −21,8% |
| Gangwon · dialectal | 63 | 11,71% | 10,69% | −8,7% |
| Gangwon · estandar | 237 | 10,31% | 7,62% | −26,1% |
| Gyeongsang · estandar | 293 | 5,87% | 4,74% | −19,2% |
| Jeolla · dialectal | 27 | 16,88% | 11,56% | −31,5% |
| Jeolla · estandar | 273 | 13,04% | 11,98% | −8,1% |
| Chungcheong · dialectal | 51 | 11,66% | 8,33% | −28,6% |
| Chungcheong · estandar | 144 | 7,43% | 6,05% | −18,6% |

Guardarrail de coreano estandar:

| Conjunto | n | CER base | CER v1 | Puerta |
|---|---|---|---|---|
| Zeroth-Korean test (muestra sellada de 200 utts) | 200 | 3,83% | 3,66% | ≤ 4,13% → superada |

El autor advierte que los splits con menos de 150 enunciados (Jeolla dialectal n=27, Chungcheong dialectal n=51, Gangwon dialectal n=63) deben leerse solo como orientacion; un unico enunciado en el split Jeolla dialectal equivale a unos 3,7 puntos porcentuales de CER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.038.052.480 parametros en bf16 el peso de los parametros ronda los 4 GB, a lo que hay que sumar el codificador de audio y las activaciones.
- GPU empleada por el autor para todas las mediciones: 1x H100 NVL, con inferencia en bf16.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo documenta H100.
- Encaje en GPU de consumo: no documentado; el tamano de parametros sugiere que podria caber en GPU de consumo de gama alta, pero no hay confirmacion del autor.
- Opciones de despliegue: paquete oficial `qwen-asr` con `Qwen3ASRModel.from_pretrained` y `device_map`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: la model card afirma que la arquitectura y el numero de parametros no cambian respecto al modelo base, por lo que el throughput es el mismo, pero la seccion de latencia aparece truncada en la informacion disponible; no se ofrecen cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-ASR-KO-Dialects-v1 | 2.038.052.480 | coreano (51 adicionales no evaluados) | ASR con fine-tune en dialectos coreanos | Apache-2.0 | Hugging Face (76 descargas) |
| Qwen/Qwen3-ASR-1.7B (base) | no disponible en la informacion | 52 idiomas | ASR multilingue | Apache-2.0 | Hugging Face |
| Otras alternativas de ASR coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base. No se dispone de datos de benchmarks de terceros para establecer una comparativa con otros sistemas de ASR en coreano.

## Limitaciones y advertencias

- El autor lo califica explicitamente como research-gate release, no como modelo validado para produccion.
- Evaluado solo con grabaciones limpias, de un solo canal, de AI Hub, con un conjunto de hablantes sesgado hacia voces femeninas.
- No evaluado con audio ruidoso o de campo lejano, hablantes masculinos, ninos ni idiomas distintos del coreano.
- Los otros 51 idiomas del modelo base son aceptados pero no fueron evaluados; su rendimiento es desconocido.
- El jeju sigue presentando una CER elevada (23,62% agrupada; 28,44% en el split dialectal), por lo que la transcripcion de esta variedad sigue siendo propensa a errores.
- Los splits dialectales pequenos (n < 150) tienen alta varianza y no deben interpretarse como estimaciones fiables.
- El guardarrail de coreano estandar solo acredita que no empeoro en habla de lectura; no implica una mejora general del ASR en coreano.
- Mayor frecuencia de numerales coreanos en la salida que el modelo base, y ausencia de normalizacion de puntuacion en las transcripciones de estilo AI Hub.
- La licencia Apache-2.0 cubre los pesos, pero no se incluyen audio ni transcripciones de AI Hub; su uso queda sujeto a las condiciones de dicho corpus.
- No se documentan sesgos especificos mas alla del sesgo de genero en el conjunto de evaluacion.
- Riesgo de alucinacion y de errores de sustitucion, insercion y borrado de caracteres inherente al ASR; el autor no cuantifica este riesgo fuera de los conjuntos evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-ASR-KO-Dialects-v1
- Model card en coreano: https://huggingface.co/ThakiCloud/Thaki-ASR-KO-Dialects-v1/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset Zeroth-Korean: https://huggingface.co/datasets/Bingsu/zeroth-korean
- Paper referenciado (arXiv:2601.21337): https://arxiv.org/abs/2601.21337
