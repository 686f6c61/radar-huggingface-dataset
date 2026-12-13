# oneiron-dev/MiniCPM5-2B-DSpark-GGUF

## Resumen

MiniCPM5-2B-DSpark-GGUF es una conversión a formato GGUF del modelo borrador (draft model) de decodificación especulativa DSpark, diseñado para acelerar la inferencia del modelo objetivo openbmb/MiniCPM5-2B en llama.cpp. Lo desarrolla el usuario oneiron-dev a partir de los pesos BF16 originales de openbmb/MiniCPM5-2B-DSpark, que no contaban con builds GGUF oficiales. El modelo resuelve un problema muy concreto: la decodificación autorregresiva de un modelo de 2B es lenta en hardware de consumo, y un draft model bien alineado permite generar varios tokens por paso del modelo objetivo.

La innovación principal es la combinación de tres técnicas: cuantización selectiva del backbone transformer de 5 capas (Q4_0_DS, Q4_K_M_DS o Q8_0_DS) manteniendo las proyecciones Markov y de confianza en F16/F32, recorte de vocabulario mediante cabezas reducidas `d2t` (32K, 49K o 65K tokens) que reducen simultáneamente `output.weight` y `markov_w2.weight`, y un esquema de decodificación especulativa con `block_size=7`. El resultado es un draft model de aproximadamente 324 millones de parámetros que, según el autor, alcanza 679 tok/s en una RTX 4090, un 2,026x sobre el modelo objetivo sin draft.

Es relevante ahora porque demuestra que es posible acelerar sustancialmente modelos pequeños en llama.cpp sin parches al motor ni cambios en el cliente, usando únicamente la flag `--spec-type draft-dspark` disponible en builds recientes (b13171+). Todo el trabajo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas (draft model para decodificación especulativa DSpark, `block_size=7`) con cabezas Markov y de confianza |
| Parametros totales | 323.776.001 (según safetensors del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (depende del modelo objetivo MiniCPM5-2B y de `-c` en llama.cpp) |
| Tipos de cuantizacion | Q4_0_DS, Q4_K_M_DS, Q8_0_DS (backbone); cabezas LM en Q4_0 o Q8_0; Markov en F16; confianza en F32 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 3,3 GB |
| Variantes publicadas | d2t32k-Q4_0, d2t49k-Q4_0, d2t65k-Q4_0, d2t32k-Q8_0, Q8_0_DS-d2t32k-Q8_0 |
| Requiere | llama.cpp upstream con soporte `--spec-type draft-dspark` (b13171+) |

## Arquitectura y entrenamiento

El modelo es un draft model de 5 capas transformer con un backbone cuantizado de forma selectiva. A diferencia de una cuantización uniforme, el autor preserva en precisión alta (F16) las proyecciones `markov_*` y en F32 la cabeza de confianza `conf_proj*`, mientras cuantiza el cuerpo transformer a Q4_0_DS, Q4_K_M_DS o Q8_0_DS. Esta separación responde a que las proyecciones Markov y de confianza son críticas para la aceptación de tokens durante la decodificación especulativa: degradarlas reduce la tasa de aceptación y, por tanto, la velocidad efectiva.

La técnica VocaTrim aplica cabezas reducidas `d2t` que recortan el vocabulario de salida a 32K, 49K o 65K tokens, reduciendo simultáneamente `output.weight` y `markov_w2.weight`. Esto disminuye el tamaño del archivo y el coste de cómputo de la cabeza, a cambio de una ligera pérdida de cobertura de vocabulario. El esquema DSpark usa `block_size=7`, es decir, el draft propone bloques de hasta 7 tokens que el modelo objetivo verifica en un solo paso. No se dispone de información sobre el dataset de entrenamiento del draft model original (openbmb/MiniCPM5-2B-DSpark), número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de tokens como draft model: no genera texto de forma autónoma, sino que propone tokens candidatos que el modelo objetivo MiniCPM5-2B verifica.
- Decodificación especulativa con `block_size=7` y hasta 6 tokens de draft por paso (`--spec-draft-n-max 6`).
- Aceleración de inferencia greedy y no-greedy (probada con `T=1.0`, `top_p=0.95`, `top_k=20`).
- Compatible con llama.cpp upstream sin parches al motor ni cambios en el cliente.
- Soporte de tool calling y agentes: heredado del modelo objetivo, no del draft.
- Capacidades multilingües: en y zh (las del modelo objetivo).
- No soporta visión, audio ni modo thinking propio; esas capacidades pertenecen al modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia en producción: desplegar MiniCPM5-2B-Q4_K_M como objetivo y este draft con `--spec-type draft-dspark` permite pasar de 335 a 679 tok/s en RTX 4090, lo que reduce el tiempo hasta el primer token percibido en conversaciones multi-turno.
- Asistentes de código en IDE local: la categoría coding alcanza 691,52 tok/s (2,061x sobre el objetivo sin draft), adecuado para autocompletado y generación de fragmentos en entornos de desarrollo con GPU de consumo.
- Extracción de información estructurada: la categoría extraction logra 752,51 tok/s (2,247x), útil para pipelines que procesan lotes de documentos y necesitan throughput alto con modelos pequeños.
- Razonamiento matemático por lotes: math alcanza 810,37 tok/s (2,417x), el mejor resultado por categoría, apropiado para evaluación masiva de problemas o generación de datasets sintéticos.
- Despliegue en una sola GPU de consumo: con 2870 MiB de VRAM pico (objetivo + draft + caché KV q8_0), cabe en RTX 4090, RTX 3090 o GPUs con 8 GB o más, permitiendo servir el modelo en estaciones de trabajo sin A100/H100.
- Roleplay y escritura creativa: 623,75 y 681,43 tok/s respectivamente, suficiente para generar respuestas largas en aplicaciones de entretenimiento o narrativa interactiva con latencia baja.
- Evaluación comparativa de drafts: el repo publica cinco variantes con distintos recortes de vocabulario y cuantizaciones, útil para hacer A/B testing de configuraciones de decodificación especulativa en un pipeline propio.

## Benchmarks y rendimiento

Resultados del autor en RTX 4090 con llama.cpp upstream, `question.jsonl` (80 prompts MT-Bench, greedy, caché KV q8_0, `--spec-draft-n-max 6 --spec-draft-p-min 0`):

| Arm | tok/s | vs Plain | vs Paretrix | Live acc. len | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Plain target (dos runs) | 335,39 | baseline | — | — | — |
| ngram-mod | 359,05 | 1,071x | — | — | — |
| Paretrix-Balanced (público) | 680,26 | 2,028x | baseline | 3,99 | 2776 |
| DSpark BF16 (vocab completo) | 632,68 | 1,886x | 0,930x | 4,01 | 3192 |
| DSpark Q8_0_DS | 653,31 | 1,948x | 0,960x | 4,01 | 2950 |
| DSpark Q4_0_DS | 655,92 | 1,956x | 0,964x | 3,94 | 2828 |
| DSpark Q4_K_M_DS | 661,90 | 1,974x | 0,973x | 3,99 | 2834 |
| Q4_0_DS + d2t-32K Q4_0 | 669,17 | 1,995x | 0,984x | 3,62 | 2816 |
| Q4_0_DS + d2t-49K Q4_0 | 679,12 | 2,025x | 0,998x | 3,73 | 2844 |
| Q4_0_DS + d2t-65K Q4_0 | 679,43 | 2,026x | 0,999x | 3,78 | 2870 |
| Q4_0_DS + d2t-32K Q8_0 | 664,84 | 1,982x | 0,977x | 3,63 | 2848 |
| Q8_0_DS + d2t-32K Q8_0 | 654,16 | 1,950x | 0,962x | 3,67 | 2972 |

Desglose por categoría de la variante ganadora (Q4_0_DS + d2t-65K Q4_0):

| Categoría | tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 691,52 | 2,061x | 3,86 |
| extraction | 752,51 | 2,247x | 4,22 |
| humanities | 577,57 | 1,721x | 3,18 |
| math | 810,37 | 2,417x | 4,58 |
| reasoning | 711,58 | 2,122x | 3,98 |
| roleplay | 623,75 | 1,860x | 3,44 |
| stem | 639,69 | 1,905x | 3,55 |
| writing | 681,43 | 2,032x | 3,79 |

Muestreo no-greedy (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts): objetivo sin draft 336,42 tok/s; draft ganador 547,85 tok/s (1,629x, 3,01 live acc. len). Sin divergencias greedy de margen amplio (0) en todos los brazos DSpark.

## Requisitos de hardware

- VRAM estimada: 2870 MiB pico con objetivo MiniCPM5-2B-Q4_K_M + draft ganador + caché KV q8_0; el objetivo solo consume 1974 MiB y el draft añade 896 MiB de overhead.
- GPU recomendadas: RTX 4090 (mediciones del autor), RTX 3090, A100 y H100 para mayor throughput y concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y GPUs con 8 GB o más de VRAM, siempre que se use cuantización Q4 del objetivo y del draft.
- Opciones de despliegue: llama.cpp upstream (b13171+) con `llama-server` y flags `-md`, `--spec-type draft-dspark`, `-ngl 99`, `-ngld 99`, `-fa on`, `--cache-type-k q8_0 --cache-type-v q8_0`, `--jinja`. No se mencionan vLLM, TGI ni Ollama para este draft.
- Throughput medido: 679,43 tok/s en RTX 4090 con la variante Q4_0_DS + d2t-65K Q4_0; 547,85 tok/s en muestreo no-greedy.
- Latencia: no se publican datos de TTFT ni percentiles de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | tok/s (RTX 4090) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| MiniCPM5-2B-DSpark-GGUF (oneiron-dev, d2t-65K Q4_0) | 323,8 M | no disponible | 679,43 | Apache 2.0 | Hugging Face |
| MiniCPM5-2B-DSpark-Paretrix-GGUF (Soulfate24) | no disponible | no disponible | 680,26 | no disponible | Hugging Face |
| DSpark BF16 (openbmb, vocab completo) | 323,8 M | no disponible | 632,68 | Apache 2.0 | Hugging Face |
| ngram-mod (draft integrado en llama.cpp) | no aplica | no disponible | 359,05 | no aplica | llama.cpp |

El modelo iguala prácticamente al Paretrix público (0,999x) con menor VRAM pico (2870 frente a 2776 MiB, ligeramente superior en este caso) y supera al DSpark BF16 en 1,074x gracias al recorte de vocabulario y la cuantización selectiva. Frente a ngram-mod, la mejora es de 1,892x.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo objetivo MiniCPM5-2B y la flag `--spec-type draft-dspark` de llama.cpp b13171+; sin ella no funciona.
- El recorte de vocabulario `d2t` reduce la cobertura de tokens; la variante d2t-32K baja la longitud de aceptación a 3,62 frente a 3,78 de d2t-65K, lo que puede penalizar en dominios con vocabulario especializado.
- Solo soporta inglés y chino; no hay evidencia de rendimiento en castellano.
- Los benchmarks son del autor, en una sola GPU (RTX 4090) y con 80 prompts MT-Bench; no hay validación independiente ni resultados en otras GPU.
- La aceleración cae en muestreo no-greedy (1,629x frente a 2,026x en greedy), por lo que en producción con temperatura alta el beneficio es menor.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo MiniCPM5-2B; el draft no los corrige.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en producción.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base openbmb/MiniCPM5-2B y de los pesos DSpark originales antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM5-2B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Draft original: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- GGUF del objetivo: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Draft público comparable: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
