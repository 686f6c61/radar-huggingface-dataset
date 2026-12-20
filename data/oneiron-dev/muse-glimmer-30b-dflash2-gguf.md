# oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF

## Resumen

Muse-Glimmer-30B-DFlash2-GGUF es un modelo borrador (draft model) en formato GGUF para decodificacion especulativa sobre el modelo objetivo meta-models/Muse-Glimmer-30B, publicado por oneiron-dev. Implementa la arquitectura DFlash2 de Meta con 5 capas SWA-2048 y un block_size de 16, disenada para proponer hasta 15 tokens por paso que el modelo objetivo verifica despues contra su vocabulario completo de 202.048 tokens.

El modelo base Muse-Glimmer-30B tiene un estado oculto de 6.656 dimensiones y una cabeza de salida de 1.34B parametros. Este borrador reduce el coste de ancho de banda por paso mediante cuantizacion sensible (Q4_0_D2 con selector y proyecciones convolucionales causales en F16) y recorte de vocabulario (VocaTrim d2t con cabezas de 49K, 65K y 98K tokens). Segun el autor, alcanza 200,51 tok/s en MT-Bench 80 sobre una RTX 4090, un 3,889x sobre decodificacion plana.

Es relevante porque permite acelerar la inferencia de un modelo de 30B en hardware consumer sin modificar el motor: funciona con llama.cpp upstream (b13171+) mediante `--spec-type draft-dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DFlash2 para decodificacion especulativa (5 capas SWA-2048, block_size=16, 5 target taps [2, 14, 26, 38, 50] sobre 52 capas del objetivo) |
| Parametros totales | 3.099.364.608 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 32768 en el servidor) |
| Tipos de cuantizacion | Q4_0, Q4_0_D2 (selector y conv en F16), Q8_0 (variantes VocaTrim) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 derivado de la build BF16 oficial incoai/Muse-Glimmer-30B-DFlash2-GGUF. Opera leyendo 5 target taps distribuidos en las 52 capas del modelo objetivo (indices 2, 14, 26, 38 y 50) y proponiendo hasta 15 tokens por paso con block_size de 16, que el objetivo verifica en una sola pasada contra su vocabulario de 202.048 entradas.

Las innovaciones tecnicas destacadas son la cuantizacion Q4_0_D2, que mantiene en F16 el selector y las proyecciones convolucionales causales para preservar sensibilidad, y VocaTrim d2t, que reduce la cabeza lm_head del borrador a 49K, 65K o 98K tokens para disminuir el ancho de banda por paso en una unica RTX 4090 sin parches al motor. No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto como modelo borrador dentro de un pipeline de decodificacion especulativa.
- Propuesta de hasta 15 tokens por paso con verificacion posterior por el modelo objetivo.
- Compatible con llama.cpp upstream (b13171+) mediante `--spec-type draft-dflash2`.
- Soporte de muestreo greedy y probabilistico del borrador (`--spec-draft-sampling probabilistic`).
- Integracion con llama-server y endpoints compatibles.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No es un modelo autonomo: no realiza tool calling, agentes ni razonamiento por si mismo; su funcion es acelerar al objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar Muse-Glimmer-30B con este borrador en llama-server para multiplicar por 3,3-3,9x el throughput en una RTX 4090, reduciendo coste por token en servicios de generacion de texto.
- Servidores de chat de baja latencia: con 200,51 tok/s en greedy sobre MT-Bench, el modelo permite conversaciones interactivas fluidas con un objetivo de 30B en hardware consumer.
- Procesamiento por lotes de extraccion de informacion: la categoria extraction alcanza 322,01 tok/s (6,253x) con longitud de aceptacion de 9,28, adecuada para pipelines de extraccion estructurada a gran escala.
- Generacion de codigo asistida: la categoria coding rinde 173,00 tok/s (3,355x), util para autocompletado o generacion de codigo en IDE con el objetivo verificado por el modelo completo.
- Tareas matematicas y de razonamiento: math alcanza 267,64 tok/s (5,189x) y reasoning 208,30 tok/s (4,040x), apropiadas para asistentes de resolucion de problemas con verificacion completa.
- Despliegue con presupuesto de VRAM ajustado: usar las variantes VocaTrim d2t-65K o d2t-98K cuando se necesite reducir el ancho de banda de la cabeza, aceptando una ligera caida de aceptacion (4,87-5,21 frente a 5,71).
- Evaluacion comparativa de decodificacion especulativa: el conjunto de variantes (full vocab, d2t-49K/65K/98K, Q4_0 vs Q8_0) sirve para medir el compromiso entre velocidad y aceptacion en un entorno controlado.

## Benchmarks y rendimiento

Resultados en MT-Bench 80 (held-out, greedy, KV cache q8_0, RTX 4090, llama.cpp upstream):

| Configuracion | tok/s ponderado | vs Plain | Long. aceptacion | VRAM pico (MiB) | Divergencias |
|---|---:|---:|---:|---:|---:|
| Plain target (Q4_K_M) | 51,55 | baseline | — | 16020 | — |
| ngram-mod | 60,48 | 1,173x | — | — | — |
| DFlash v1 Q4_K_M oficial | 184,40 | 3,577x | 5,15 | — | — |
| DFlash2 Q8_0 oficial (incoai) | 194,08 | 3,765x | 5,70 | — | — |
| DFlash2 Q4_K_M oficial (incoai) | 200,25 | 3,885x | 5,66 | — | — |
| DFlash2 Q4_0-mix (vocab completo) | 200,51 | 3,889x | 5,71 | 18290 | 0 |
| DFlash2 Q4_0_D2 (vocab completo) | 199,80 | 3,875x | 5,71 | 18486 | 0 |
| DFlash2 Q4_0_D2 + d2t-49K Q4_0 | 165,95 | 3,219x | 4,59 | 18782 | 0 |
| DFlash2 Q4_0_D2 + d2t-65K Q4_0 | 175,39 | 3,402x | 4,87 | 18848 | 0 |
| DFlash2 Q4_0_D2 + d2t-98K Q4_0 | 186,33 | 3,614x | 5,21 | 19028 | 0 |
| DFlash2 Q4_0_D2 + d2t-65K Q8_0 | 174,15 | 3,378x | 4,88 | 19056 | 0 |

Desglose por categoria de DFlash2 Q4_0-mix (vocab completo):

| Categoria | tok/s ponderado | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 173,00 | 3,355x | 4,92 |
| extraction | 322,01 | 6,253x | 9,28 |
| humanities | 164,84 | 3,196x | 4,68 |
| math | 267,64 | 5,189x | 7,64 |
| reasoning | 208,30 | 4,040x | 5,94 |
| roleplay | 220,66 | 4,279x | 6,29 |
| stem | 149,06 | 2,892x | 4,23 |
| writing | 193,45 | 3,752x | 5,49 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=64, 16 prompts): Plain 51,57 tok/s; borrador greedy 163,94 tok/s (3,179x, aceptacion 4,67); borrador probabilistico 176,45 tok/s (3,422x, aceptacion 5,03).

## Requisitos de hardware

- VRAM pico medida: 18.290 MiB con objetivo Q4_K_M, borrador ganador y KV cache q8_0; el objetivo solo consume 16.020 MiB, por lo que el borrador anade unos 2.270 MiB.
- GPU recomendada: una unica RTX 4090 (24 GB) es suficiente para el objetivo Q4_K_M mas el borrador; GPUs con menos de 24 GB no caben con esta configuracion.
- No cabe en GPUs consumer de gama media (16 GB o menos) con el objetivo Q4_K_M y el borrador simultaneamente.
- Despliegue: llama.cpp upstream (b13171+) con `--spec-type draft-dflash2`; ejemplo con llama-server, `-ngl 99 -ngld 99 -c 32768 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-n-max 15 --spec-draft-p-min 0`.
- Throughput medido: 200,51 tok/s en greedy (MT-Bench 80) y 176,45 tok/s en muestreo probabilistico sobre una RTX 4090.
- Latencia: no disponible de forma explicita; se deriva del throughput anterior.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | tok/s (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2 Q4_0-mix (este) | Borrador DFlash2 | 3,10B | no disponible | 200,51 | apache-2.0 | GGUF en HF |
| incoai DFlash2 Q4_K_M | Borrador DFlash2 | no disponible | no disponible | 200,25 | apache-2.0 | GGUF en HF |
| incoai DFlash2 Q8_0 | Borrador DFlash2 | no disponible | no disponible | 194,08 | apache-2.0 | GGUF en HF |
| Meta DFlash v1 Q4_K_M | Borrador DFlash v1 | no disponible | no disponible | 184,40 | no disponible | GGUF en HF |
| ngram-mod | Borrador n-grama | — | — | 60,48 | — | integrado en llama.cpp |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo meta-models/Muse-Glimmer-30B y llama.cpp b13171+ con soporte `muse_glimmer` y `--spec-type draft-dflash2`.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Las variantes VocaTrim d2t reducen la longitud de aceptacion (4,59-5,21 frente a 5,71) y el throughput, por lo que solo conviene usarlas si el ancho de banda de la cabeza es el cuello de botella.
- Los benchmarks se midieron en un unico entorno (RTX 4090, q8_0 KV cache, MT-Bench 80); el rendimiento puede variar en otras GPUs, contextos o cargas.
- Riesgo de alucinacion: no aplica de forma directa al ser un borrador, pero cualquier token propuesto se verifica contra el objetivo; aun asi, el comportamiento del sistema depende del modelo objetivo.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe respetarse la licencia del modelo objetivo subyacente.
- El repositorio ocupa 12,4 GB y contiene varias variantes; seleccionar el archivo adecuado segun el compromiso velocidad/aceptacion.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF
- Build BF16 oficial de referencia: https://huggingface.co/incoai/Muse-Glimmer-30B-DFlash2-GGUF
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-30B
- GGUF del objetivo: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Paper, blog o demo adicionales: no disponible
