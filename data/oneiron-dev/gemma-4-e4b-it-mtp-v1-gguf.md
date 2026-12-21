# oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF

## Resumen

`oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF` es un drafter de decodificación especulativa por predicción multi-token (MTP) en formato GGUF para el modelo base `google/gemma-4-E4B-it`. Lo publica el usuario `oneiron-dev` bajo licencia Apache 2.0 y está pensado para ejecutarse directamente en `llama.cpp` upstream. No es un modelo independiente: es un componente auxiliar que propone varios tokens por adelantado para que el modelo principal los verifique en un único forward pass.

El proyecto parte del asistente oficial de 4 capas de Google para Gemma-4-E4B-it, cuya cabeza de salida de 262.144 tokens domina el ancho de banda de memoria por paso en una sola GPU. La versión `v1` es el resultado de siete rondas iterativas sobre una RTX 4090: cuerpo F16 de 4 capas con una cabeza de salida `Q4_0` de covarianza centrada y balanceada, destilación recurrente de prefijos, continuación de rutas difíciles y finalmente 10.211 prompts nuevos y disjuntos con la cabeza `Q4_0` empaquetada congelada byte a byte.

El resultado es un fichero de 75,3 MB que eleva la longitud de aceptación en vivo de 2,450 a 2,732 tokens por ronda y alcanza 315,83 tok/s en decodificación greedy con un solo usuario en RTX 4090, frente a 177,93 tok/s del modelo objetivo sin drafter (1,775x) y 285,51 tok/s del competidor público más rápido (1,1062x).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas (cuerpo F16) con cabeza de salida `Q4_0` de covarianza centrada y balanceada; drafter MTP para decodificación especulativa |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos a partir de él) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible para el drafter; el modelo objetivo Gemma-4-E4B-it tiene una cabeza de salida de 262.144 tokens |
| Tipos de cuantizacion | Cuerpo en F16 y cabeza de salida en `Q4_0` empaquetada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El drafter es un modelo auxiliar de 4 capas en F16 con una cabeza de salida cuantizada a `Q4_0` mediante covarianza centrada y balanceada. Se apoya en el mecanismo MTP de `llama.cpp` (`draft-mtp`) para proponer ráfagas de tokens que el modelo objetivo Gemma-4-E4B-it verifica en un solo paso. La innovación principal es mantener la cabeza `Q4_0` empaquetada congelada byte a byte mientras se escala el entrenamiento con datos frescos de destilación on-policy, lo que reduce el ancho de banda de memoria por paso sin degradar la aceptación.

El entrenamiento se desarrolló en siete rondas iterativas sobre una RTX 4090. Se partió de una cabeza `Q4_0` de covarianza centrada y balanceada sin entrenamiento, seguida de destilación recurrente de prefijos, continuación de rutas difíciles y una fase final con 10.211 prompts nuevos y disjuntos. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset, más allá de que los prompts de evaluación de `google/IFEval` quedaron excluidos de todos los datos de entrenamiento.

## Capacidades

- Decodificación especulativa multi-token (MTP) para acelerar la inferencia de `google/gemma-4-E4B-it` en `llama.cpp` upstream.
- Propuesta de ráfagas de hasta 5 tokens por ronda (`n=5`, `p=0`) que el modelo objetivo verifica en un forward pass.
- Longitud de aceptación en vivo de 2,732 tokens por ronda en decodificación greedy sobre IFEval.
- Aceptación de 3,636 tokens por ronda en HumanEval (código) y 4,306 en GSM8K (matemáticas).
- Funcionamiento con decodificación no greedy (`T=1.0`, `top_p=0.95`, `top_k=64`) con 2,650 tokens de aceptación.
- Compatible con `llama-server` y con endpoints compatibles (`endpoints_compatible`).
- Soporte de caché KV en `q8_0`.
- Cero divergencias greedy específicas del drafter y cero diferencias no clasificadas en el benchmark de 80 prompts.

## Casos de uso

- Aceleración de servidores de inferencia en producción: el drafter se carga junto a `google/gemma-4-E4B-it` en `llama-server` para elevar el throughput de decodificación de un solo usuario de 177,93 a 315,83 tok/s en RTX 4090, con un coste de VRAM adicional de unos 96 MiB (3.654 MiB frente a 3.558 MiB del objetivo solo).
- Generación de código asistida: en HumanEval el modelo alcanza 409,47 tok/s con una aceptación de 3,636 tokens por ronda, lo que lo hace adecuado para autocompletado de código en entornos interactivos donde la latencia por token es crítica.
- Razonamiento matemático paso a paso: en GSM8K el drafter logra 469,76 tok/s y una aceptación de 4,306 tokens por ronda, útil en pipelines de resolución de problemas con cadenas de razonamiento largas.
- Despliegue en GPU de consumo: con 3.654 MiB de VRAM pico en RTX 4090, el conjunto objetivo más drafter cabe en GPUs consumer de 8 GB o superiores, permitiendo aceleración especulativa sin hardware de datacenter.
- Evaluación y benchmarking reproducible: el repositorio documenta un benchmark pareado de cuatro bloques simétricos sobre 80 prompts deterministas de `google/IFEval` con dos baselines en frío (0,35% de dispersión A/A), lo que permite reproducir y comparar drafters en igualdad de condiciones.
- Integración en pipelines de CI/CD: al ser un GGUF compatible con `llama.cpp` upstream y con endpoints compatibles, puede incorporarse a flujos automatizados de generación de texto o validación de código sin dependencias propietarias.
- Generación con muestreo no greedy: con `T=1.0`, `top_p=0.95` y `top_k=64` mantiene 301,02 tok/s (1,715x frente a plano), adecuado para aplicaciones creativas o de chat donde se requiere diversidad.

## Benchmarks y rendimiento

Benchmark pareado de cuatro bloques simétricos sobre 80 prompts deterministas de `google/IFEval`, un solo usuario, decodificación greedy, caché KV `q8_0`, dos baselines en frío (0,35% de dispersión A/A, 0 diferencias en las trazas del modelo plano), en una RTX 4090 con `llama.cpp` upstream.

| Modelo | Repositorio / tipo | tok/s ponderado | vs plano [IC 95%] | vs más rápido público [IC 95%] | Aceptación en vivo | ms/ronda | VRAM pico (MiB) | Divergencias draft-spec |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frío) | `unsloth/gemma-4-E4B-it-GGUF` | 177,93 | baseline | — | — | — | 3558 | — |
| `ngram-mod` | `ggml-org/llama.cpp` | 176,08 | 0,990x | — | — | — | 3558 | — |
| xbill9 QAT-Exact Q4_0 (más rápido público) | `xbill9/gemma-4-E4B-it-qat-assistant-q4_0-exact-gguf` (`draft-mtp`, `n=5`, `p=0`) | 285,51 | 1,605x | baseline | 2,450 | 8,580 | 3638 | — |
| Unsloth QAT MTP Q4_0 | `unsloth/gemma-4-E4B-it-qat-GGUF` (`draft-mtp`, `n=5`, `p=0`) | 285,42 | 1,604x | — | 2,450 | 8,584 | 3638 | — |
| Unsloth MTP Q8_0 | `unsloth/gemma-4-E4B-it-GGUF` (`draft-mtp`, `n=5`, `p=0`) | 283,04 | 1,591x | — | 2,492 | 8,805 | 3676 | — |
| Unsloth QAT MTP Q4_0 (n=6) | `unsloth/gemma-4-E4B-it-qat-GGUF` (`draft-mtp`, `n=6`, `p=0`) | 281,78 | 1,584x | — | 2,514 | 8,922 | 3638 | — |
| AtomicChat MTP Q4_K_S | `AtomicChat/gemma-4-E4B-it-assistant-GGUF` (`draft-mtp`, `n=5`, `p=0`) | 272,41 | 1,531x | — | 2,383 | 8,748 | 3656 | — |
| rasyosef DSpark Q8_0 | `rasyosef/gemma-4-E4B-it-dspark-GGUF` (`draft-dspark`, `n=4`, `p=0`) | 246,68 | 1,386x | — | 2,068 | 8,383 | 5260 | — |
| Control Q4_0 de covarianza balanceada sin entrenamiento | `draft-mtp`, `n=5`, `p=0` | 290,71 | 1,634x [1,579; 1,692] | 1,0182x [1,0074; 1,0292] | 2,491 | 8,570 | 3654 | 2 |
| **Fresh-10K F16 body + frozen H-cov Q4_0 head (v1)** | `draft-mtp`, `n=5`, `p=0` | **315,83** | **1,775x [1,711; 1,842]** | **1,1062x [1,0921; 1,1204]** | **2,732** | **8,652** | **3654** | **0** |
| Fresh-10K + pulido de escala de filas activas | `draft-mtp`, `n=5`, `p=0` | 314,09 | 1,765x [1,704; 1,830] | 1,1001x [1,0869; 1,1132] | 2,726 | 8,679 | 3654 | 0 |
| Fresh-10K + refit de cabeza y pulido de escala | `draft-mtp`, `n=5`, `p=0` | 312,39 | 1,756x [1,695; 1,819] | 1,0941x [1,0806; 1,1078] | 2,727 | 8,729 | 3654 | 0 |

Evaluaciones adicionales en la misma ejecución pareada:

| Conjunto | Plano tok/s | Más rápido público tok/s | v1 drafter tok/s | vs plano | vs más rápido público [IC 95%] | Aceptación en vivo v1 |
|---|---:|---:|---:|---:|---:|---:|
| HumanEval (20 prompts) | 174,24 | 370,72 | 409,47 | 2,350x | 1,1045x [1,0787; 1,1297] | 3,636 |
| GSM8K (20 prompts) | 174,96 | 423,87 | 469,76 | 2,685x | 1,1083x [1,0817; 1,1355] | 4,306 |
| No greedy `T=1.0, top_p=0.95, top_k=64` (16 prompts) | 175,50 | 278,56 | 301,02 | 1,715x | 1,0806x [1,0599; 1,1023] | 2,650 |

## Requisitos de hardware

- VRAM estimada: 3.654 MiB de pico en RTX 4090 para el conjunto objetivo más drafter (frente a 3.558 MiB del objetivo solo), según el benchmark del autor. El fichero del drafter ocupa 75,3 MB.
- GPUs recomendadas: RTX 4090 (datos medidos). El resto de GPUs no está medido en la información disponible.
- GPU consumer: cabe en GPUs consumer con al menos 4 GB de VRAM efectiva para el conjunto completo; el autor solo reporta mediciones en RTX 4090.
- Opciones de despliegue: `llama.cpp` upstream con `llama-server` y flags específicos documentados en la sección "Run it" del repositorio; compatible con endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 8,652 ms por ronda y 315,83 tok/s en decodificación greedy sobre IFEval; 409,47 tok/s en HumanEval y 469,76 tok/s en GSM8K; 301,02 tok/s con muestreo no greedy.

## Comparativa con modelos similares

| Modelo | Tipo | tok/s (IFEval) | Aceptación en vivo | VRAM pico (MiB) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF` | MTP GGUF (v1) | 315,83 | 2,732 | 3654 | Apache 2.0 | Hugging Face, 599 descargas |
| `xbill9/gemma-4-E4B-it-qat-assistant-q4_0-exact-gguf` | MTP GGUF (más rápido público) | 285,51 | 2,450 | 3638 | No disponible | Hugging Face |
| `unsloth/gemma-4-E4B-it-qat-GGUF` | MTP GGUF | 285,42 | 2,450 | 3638 | No disponible | Hugging Face |
| `unsloth/gemma-4-E4B-it-GGUF` | MTP GGUF (Q8_0) | 283,04 | 2,492 | 3676 | No disponible | Hugging Face |
| `AtomicChat/gemma-4-E4B-it-assistant-GGUF` | MTP GGUF (Q4_K_S) | 272,41 | 2,383 | 3656 | No disponible | Hugging Face |
| `rasyosef/gemma-4-E4B-it-dspark-GGUF` | DSpark GGUF (Q8_0) | 246,68 | 2,068 | 5260 | No disponible | Hugging Face |
| `google/gemma-4-E4B-it-assistant` | Asistente oficial de 4 capas | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un drafter, no un modelo de generación autónomo: requiere cargar `google/gemma-4-E4B-it` como modelo objetivo y ejecutarse con `llama.cpp` upstream.
- Solo soporta inglés (`en`); no hay datos de rendimiento en otros idiomas.
- Las mediciones se limitan a una RTX 4090 con decodificación greedy y caché KV `q8_0`; el rendimiento en otras GPUs, cuantizaciones del modelo objetivo o configuraciones de servidor no está medido.
- El benchmark principal usa 80 prompts de `google/IFEval`; HumanEval y GSM8K usan solo 20 prompts cada uno, lo que reduce la potencia estadística de esas cifras.
- La cuantización de la cabeza a `Q4_0` introduce una posible pérdida de precisión frente a cabezas en mayor precisión; el autor reporta cero divergencias greedy específicas del drafter, pero no se han evaluado divergencias con muestreo no greedy más allá de 16 prompts.
- La licencia Apache 2.0 del drafter no exime de cumplir la licencia del modelo base `google/gemma-4-E4B-it`, que debe verificarse por separado para uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; heredados del modelo objetivo.
- El repositorio tiene 0 likes y 599 descargas; es un proyecto reciente (creado el 17 de diciembre de 2026) sin validación independiente más allá del benchmark del autor.
- No se publican datos de parámetros totales verificados; no debe inferirse el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Asistente oficial de Google: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Competidor más rápido público: https://huggingface.co/xbill9/gemma-4-E4B-it-qat-assistant-q4_0-exact-gguf
- Unsloth QAT GGUF: https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Unsloth GGUF: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- AtomicChat assistant GGUF: https://huggingface.co/AtomicChat/gemma-4-E4B-it-assistant-GGUF
- rasyosef DSpark GGUF: https://huggingface.co/rasyosef/gemma-4-E4B-it-dspark-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Dataset de evaluación: https://huggingface.co/datasets/google/IFEval
