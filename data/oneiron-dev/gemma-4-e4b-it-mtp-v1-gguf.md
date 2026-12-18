# oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF

## Resumen

`gemma-4-E4B-it-MTP-v1-GGUF` es un drafter de decodificación especulativa basado en multi-token prediction (MTP), publicado en formato GGUF por el usuario oneiron-dev y pensado para acelerar la inferencia de `google/gemma-4-E4B-it` en `llama.cpp`. No es un modelo de lenguaje autónomo: es un modelo auxiliar de 4 capas que propone varios tokens por adelantado para que el modelo principal los verifique en un único forward pass.

La aportación técnica clave es la congelación byte a byte de una cabeza de salida `Q4_0` (75,3 MB) sobre un cuerpo de 4 capas en `F16`, combinada con destilación on-policy sobre 10.211 prompts nuevos y disjuntos. Según el autor, esto eleva la longitud de aceptación en vivo de 2,450 a 2,732 tokens por ronda y el throughput de 177,93 a 315,83 tok/s en una RTX 4090 (1,775x sobre el modelo base sin drafter), con 0 divergencias greedy específicas del drafter.

El modelo se distribuye con licencia Apache-2.0, está etiquetado únicamente para inglés y su repo ocupa 0,1 GB. Su relevancia es práctica: permite acelerar un modelo Gemma-4 en hardware consumer sin reentrenar el modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas (drafter MTP) con cabeza de salida de 262.144 tokens |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el drafter opera sobre el contexto del modelo objetivo) |
| Tipos de cuantizacion | Cuerpo en F16 con cabeza de salida `Q4_0` empaquetada y congelada |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El drafter sigue el esquema de multi-token prediction: un cuerpo de 4 capas en `F16` acoplado a una cabeza de salida `Q4_0` de 262.144 tokens, que en la versión de Google domina el ancho de banda de memoria por paso en una sola GPU. La propuesta de oneiron-dev es mantener esa cabeza empaquetada en `Q4_0` con inicialización por covarianza balanceada y centrada, sin entrenamiento previo, y congelarla byte a byte durante todo el proceso.

El entrenamiento se organiza en siete rondas iterativas sobre una RTX 4090: destilación recurrente de prefijos, continuación de rutas difíciles y, finalmente, 10.211 prompts frescos y disjuntos con la cabeza `Q4_0` congelada. El autor reporta que escalar datos de destilación on-policy con la cabeza fija fue lo que llevó la aceptación en vivo de 2,450 a 2,732 tokens por ronda, con un tamaño de fichero de 75,3 MB. No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Decodificación especulativa MTP para `google/gemma-4-E4B-it` en `llama.cpp` upstream.
- Propuesta de ráfagas de tokens (configuración de referencia `n=5`, `p=0`) que el modelo principal verifica en un solo pass.
- Integración con `llama-server` mediante los flags de drafter MTP.
- Compatibilidad con decodificación greedy y no greedy (`T=1.0, top_p=0.95, top_k=64`).
- Funcionamiento con caché KV en `q8_0`.
- Soporte de prompts de código y matemáticas (evaluado sobre HumanEval y GSM8K).
- No es un modelo de chat ni de generación autónoma: no aporta capacidades propias de razonamiento, tool calling o agentes.

## Casos de uso

- Aceleración de inferencia en producción con `llama.cpp`: emparejar el drafter con `gemma-4-E4B-it-Q4_K_M.gguf` y los flags MTP para pasar de 177,93 a 315,83 tok/s en una RTX 4090, reduciendo coste por token en despliegues de un solo usuario.
- Servidores de baja latencia para asistentes interactivos: con 8,652 ms por ronda y aceptación de 2,732 tokens, el tiempo hasta el primer token percibido y la cadencia de streaming mejoran de forma medible en entornos con una única GPU.
- Generación de código asistida: en HumanEval el drafter alcanza 409,47 tok/s frente a 174,24 tok/s del modelo base (2,350x), lo que lo hace adecuado para autocompletado en IDE con presupuesto de latencia ajustado.
- Razonamiento matemático paso a paso: en GSM8K se miden 469,76 tok/s (2,685x sobre el base) con aceptación de 4,306 tokens, útil para pipelines que generan cadenas de razonamiento largas.
- Evaluación y benchmarking de técnicas de decodificación especulativa: el repo incluye un benchmark pareado de cuatro bloques sobre 80 prompts deterministas de `google/IFEval` excluidos del entrenamiento, reutilizable como banco de pruebas reproducible.
- Despliegue en estaciones de trabajo con GPU consumer: el pico de VRAM medido es de 3.654 MiB, por lo que cabe en tarjetas de 8 GB o superiores junto al modelo objetivo cuantizado.
- Generación con muestreo no greedy: con `T=1.0, top_p=0.95, top_k=64` mantiene 301,02 tok/s (1,715x sobre el base), apto para aplicaciones creativas o de diálogo abierto.

## Benchmarks y rendimiento

Benchmark pareado de cuatro bloques simétricos sobre 80 prompts deterministas de `google/IFEval` (excluidos del entrenamiento), un solo usuario, decodificación greedy, caché KV `q8_0`, dos ejecuciones en frío del baseline (0,35% de dispersión A/A, 0 diferencias en la traza del modelo base), en una RTX 4090 con `llama.cpp` upstream.

| Modelo | Repositorio / tipo | tok/s ponderado | vs base [IC 95%] | vs mejor público [IC 95%] | Aceptación en vivo | ms/ronda | VRAM pico (MiB) | Divergencias del drafter |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Base sin drafter (dos ejecuciones en frío) | `unsloth/gemma-4-E4B-it-GGUF` | 177,93 | baseline | — | — | — | 3558 | — |
| `ngram-mod` | `ggml-org/llama.cpp` | 176,08 | 0,990x | — | — | — | 3558 | — |
| xbill9 QAT-Exact Q4_0 (mejor público) | `xbill9/gemma-4-E4B-it-qat-assistant-q4_0-exact-gguf` | 285,51 | 1,605x | baseline | 2,450 | 8,580 | 3638 | — |
| Unsloth QAT MTP Q4_0 | `unsloth/gemma-4-E4B-it-qat-GGUF` | 285,42 | 1,604x | — | 2,450 | 8,584 | 3638 | — |
| Unsloth MTP Q8_0 | `unsloth/gemma-4-E4B-it-GGUF` | 283,04 | 1,591x | — | 2,492 | 8,805 | 3676 | — |
| Unsloth QAT MTP Q4_0 (n=6) | `unsloth/gemma-4-E4B-it-qat-GGUF` | 281,78 | 1,584x | — | 2,514 | 8,922 | 3638 | — |
| AtomicChat MTP Q4_K_S | `AtomicChat/gemma-4-E4B-it-assistant-GGUF` | 272,41 | 1,531x | — | 2,383 | 8,748 | 3656 | — |
| rasyosef DSpark Q8_0 | `rasyosef/gemma-4-E4B-it-dspark-GGUF` | 246,68 | 1,386x | — | 2,068 | 8,383 | 5260 | — |
| Control de covarianza balanceada sin entrenamiento | `draft-mtp`, n=5, p=0 | 290,71 | 1,634x [1,579; 1,692] | 1,0182x [1,0074; 1,0292] | 2,491 | 8,570 | 3654 | 2 |
| **v1: cuerpo F16 + cabeza H-cov Q4_0 congelada (10K frescos)** | `draft-mtp`, n=5, p=0 | **315,83** | **1,775x [1,711; 1,842]** | **1,1062x [1,0921; 1,1204]** | **2,732** | **8,652** | **3654** | **0** |
| 10K frescos + ajuste de escala por fila activa | `draft-mtp`, n=5, p=0 | 314,09 | 1,765x [1,704; 1,830] | 1,1001x [1,0869; 1,1132] | 2,726 | 8,679 | 3654 | 0 |
| 10K frescos + reajuste de cabeza y escala | `draft-mtp`, n=5, p=0 | 312,39 | 1,756x [1,695; 1,819] | 1,0941x [1,0806; 1,1078] | 2,727 | 8,729 | 3654 | 0 |

Evaluaciones adicionales en la misma ejecución pareada:

| Conjunto de evaluación | Base tok/s | Mejor público tok/s | v1 tok/s | vs base | vs mejor público [IC 95%] | Aceptación v1 |
|---|---:|---:|---:|---:|---:|---:|
| HumanEval (20 prompts) | 174,24 | 370,72 | 409,47 | 2,350x | 1,1045x [1,0787; 1,1297] | 3,636 |
| GSM8K (20 prompts) | 174,96 | 423,87 | 469,76 | 2,685x | 1,1083x [1,0817; 1,1355] | 4,306 |
| No greedy `T=1.0, top_p=0.95, top_k=64` (16 prompts) | 175,50 | 278,56 | 301,02 | 1,715x | 1,0806x [1,0599; 1,1023] | 2,650 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, etc.) en la información disponible; las cifras anteriores miden exclusivamente el throughput de decodificación especulativa.

## Requisitos de hardware

- VRAM pico medida del conjunto (modelo objetivo + drafter): 3.654 MiB en la configuración v1, frente a 3.558 MiB del modelo base sin drafter. El sobrecoste del drafter es de aproximadamente 96 MiB.
- GPU de referencia: NVIDIA RTX 4090. El autor no publica mediciones en A100, H100 ni otras tarjetas.
- Cabe en GPU consumer: sí, con el pico de 3,6 GB medido cabe en tarjetas de 8 GB o superiores, siempre que el modelo objetivo cuantizado y la caché KV quepan en el mismo dispositivo.
- Despliegue: `llama.cpp` upstream, ejecutado con `llama-server` y los flags de drafter MTP (`draft-mtp`, `n=5`, `p=0`), caché KV en `q8_0`.
- Latencia y throughput medidos: 315,83 tok/s ponderados en IFEval, 409,47 tok/s en HumanEval, 469,76 tok/s en GSM8K y 301,02 tok/s con muestreo no greedy; 8,652 ms por ronda en la configuración v1.
- Descarga: el repo del drafter ocupa 0,1 GB; el modelo objetivo `gemma-4-E4B-it-Q4_K_M.gguf` se descarga por separado desde `unsloth/gemma-4-E4B-it-GGUF`.

## Comparativa con modelos similares

| Drafter | Tipo / configuración | tok/s (IFEval) | Aceptación en vivo | VRAM pico (MiB) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| **oneiron-dev MTP v1 (este)** | `draft-mtp`, n=5, p=0, cuerpo F16 + cabeza Q4_0 congelada | **315,83** | **2,732** | 3654 | apache-2.0 | Hugging Face |
| xbill9 QAT-Exact Q4_0 | `draft-mtp`, n=5, p=0 | 285,51 | 2,450 | 3638 | no disponible | Hugging Face |
| Unsloth QAT MTP Q4_0 | `draft-mtp`, n=5, p=0 | 285,42 | 2,450 | 3638 | no disponible | Hugging Face |
| Unsloth MTP Q8_0 | `draft-mtp`, n=5, p=0 | 283,04 | 2,492 | 3676 | no disponible | Hugging Face |
| AtomicChat MTP Q4_K_S | `draft-mtp`, n=5, p=0 | 272,41 | 2,383 | 3656 | no disponible | Hugging Face |
| rasyosef DSpark Q8_0 | `draft-dspark`, n=4, p=0 | 246,68 | 2,068 | 5260 | no disponible | Hugging Face |

La ventaja declarada de este drafter sobre el mejor competidor público es de 1,1062x [1,0921; 1,1204] en tok/s, con 0 divergencias greedy específicas del drafter frente a las 2 del control sin entrenamiento. El coste en VRAM es prácticamente idéntico al de los otros drafters MTP (3654 frente a 3638 MiB) y muy inferior al del drafter DSpark (5260 MiB).

## Limitaciones y advertencias

- Es un modelo auxiliar, no un modelo de chat: no genera respuestas por sí solo y requiere emparejarse con `google/gemma-4-E4B-it` y `llama.cpp` upstream con soporte de `draft-mtp`.
- Solo etiquetado para inglés; no hay declaración de soporte multilingüe.
- Las mediciones proceden de una única RTX 4090, un solo usuario, con caché KV `q8_0` y flags concretos de `llama-server`; el rendimiento en otros aceleradores o con mayor concurrencia no está documentado.
- Los conjuntos de evaluación son pequeños (20 prompts en HumanEval y GSM8K, 16 en no greedy, 80 en IFEval), por lo que los intervalos de confianza son amplios y no cubren la diversidad de cargas reales.
- La ganancia frente a los mejores drafters públicos es modesta (en torno al 10% en tok/s) y depende de la configuración exacta de `n` y `p`.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de dominio; al ser un drafter, cualquier error de propuesta se corrige en la verificación del modelo principal, pero puede degradar la aceleración.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-E4B-it` tiene su propia licencia, que debe verificarse por separado antes de desplegar en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo asistente base: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Modelo objetivo cuantizado usado en el benchmark: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Competidor QAT Q4_0: https://huggingface.co/xbill9/gemma-4-E4B-it-qat-assistant-q4_0-exact-gguf
- Competidor QAT GGUF: https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Competidor DSpark: https://huggingface.co/rasyosef/gemma-4-E4B-it-dspark-GGUF
- Competidor AtomicChat: https://huggingface.co/AtomicChat/gemma-4-E4B-it-assistant-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Dataset de evaluación: https://huggingface.co/datasets/google/IFEval
