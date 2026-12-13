# oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF

## Resumen

Nanbeige4.3-3B-DFlash2-GGUF es un modelo borrador (*draft model*) para decodificación especulativa, publicado por el usuario oneiron-dev en Hugging Face. No es un modelo conversacional autónomo, sino un componente auxiliar diseñado para acelerar la inferencia del modelo objetivo Nanbeige/Nanbeige4.3-3B en `llama.cpp`. Concretamente, implementa la variante DFlash2 de decodificación especulativa, que emplea un borrador de 5 capas de atención completa con *target taps* distribuidos sobre las 44 capas del modelo objetivo, y un tamaño de bloque de 8.

El repositorio contiene pesos en formato GGUF cuantizados en Q4_0 (con selectores y proyecciones convolucionales causales en F16) y variantes con vocabulario recortado (*VocaTrim*) mediante la técnica `d2t`, que reducen la cabeza de salida de 166.144 tokens a 32K, 65K o 98K. El objetivo es reducir el ancho de banda de la cabeza del borrador sin modificar el motor de inferencia y manteniendo la verificación exacta del modelo objetivo.

La relevancia de esta ficha es práctica: permite a desarrolladores que ya sirven Nanbeige4.3-3B en `llama.cpp` obtener aceleraciones de aproximadamente 2,3x en throughput con un coste adicional de VRAM de alrededor de 1 GB, usando infraestructura estándar (RTX 4090, `llama-server`) y sin parches al motor. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 (5 capas de atención completa, 5 target taps sobre 44 capas objetivo, block_size=8) |
| Parametros totales | 973.141.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en la configuración de ejemplo (`-c 65536`) |
| Tipos de cuantizacion | Q4_0 (cuerpo), Q4_0_D2, Q8_0 (cabezas VocaTrim), F16 (selectores y convoluciones causales) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de tipo DFlash2, derivado de la conversión BF16 oficial Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF. Su arquitectura consta de 5 capas de atención completa con 5 *target taps* que consultan información de las 44 capas del modelo objetivo Nanbeige4.3-3B, y opera con un tamaño de bloque de 8 tokens. La variante `Q4_0_D2` preserva la sensibilidad numérica manteniendo en F16 los selectores y las proyecciones convolucionales causales, mientras que el resto del cuerpo se cuantiza a Q4_0.

La innovación principal es la técnica *VocaTrim* con `d2t` nativo: la cabeza `lm_head` del borrador, originalmente de 166.144 tokens, se recorta a 32K, 65K o 98K tokens, lo que reduce el ancho de banda de la cabeza en un modelo objetivo de 3B con capas en bucle. Esto se consigue sin parches al motor y manteniendo la verificación exacta del objetivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO para el borrador.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa sobre Nanbeige4.3-3B en `llama.cpp` (requiere `--spec-type draft-dflash2`).
- Generación de tokens candidatos con verificación exacta por parte del modelo objetivo (cero divergencias greedy específicas del borrador en el benchmark publicado).
- Soporte de muestreo greedy y no greedy (probabilístico) en el borrador.
- Compatible con `llama-server` y `llama.cpp` upstream (v1.1.0 / b13171+).
- Idiomas: inglés y chino (heredados del modelo objetivo).
- No es un modelo conversacional autónomo: no debe usarse solo, sino como borrador emparejado con Nanbeige4.3-3B.

## Casos de uso

- Servicio de chat de baja latencia: emparejar el borrador con Nanbeige4.3-3B-Q6_K en `llama-server` para obtener hasta 298 tok/s en RTX 4090, adecuado para asistentes conversacionales con requisitos de tiempo real.
- Extracción de información estructurada: la categoría *extraction* alcanza 378,68 tok/s (2,987x sobre el objetivo solo), lo que lo hace idóneo para pipelines de parseo de documentos y formularios.
- Razonamiento matemático interactivo: la categoría *math* logra 350,87 tok/s (2,748x), útil en herramientas de resolución paso a paso con retroalimentación inmediata.
- Generación de código en producción: 286,56 tok/s en *coding* (2,248x), integrable en asistentes de IDE o revisión automatizada de parches.
- Despliegue en GPU de consumo: con un pico de 5.034 MiB (objetivo Q6_K + borrador + caché KV q8_0), cabe en una RTX 4090 y permite servir el modelo en estaciones de trabajo.
- Evaluación comparativa de decodificación especulativa: las variantes VocaTrim 32K/65K/98K permiten medir el compromiso entre ancho de banda de la cabeza y tasa de aceptación (3,33 a 3,62 tokens aceptados por paso).
- Prototipado de agentes multi-paso: el throughput sostenido en *reasoning* (335,98 tok/s) reduce la latencia acumulada en cadenas de razonamiento largas.

## Benchmarks y rendimiento

Resultados en `question.jsonl` (80 prompts MT-Bench, decodificación greedy, RTX 4090, `llama.cpp` b13171, caché KV q8_0):

| Arm | tok/s ponderado | vs Plain | Long. aceptada viva | VRAM pico (MiB) |
|---|---:|---:|---:|---:|
| Plain target (Q6_K) | 127,48 | baseline | — | 3.988 |
| ngram-mod | 135,24 | 1,061x | — | — |
| Official Q8_0 | 287,16 | 2,253x | 3,72 | — |
| Official Q4_K_M | 296,13 | 2,323x | 3,71 | — |
| DFlash2 Q4_0-mix (vocab completo) | 298,06 | 2,338x | 3,73 | 5.034 |
| DFlash2 Q4_0_D2 (vocab completo) | 296,28 | 2,324x | 3,73 | 5.132 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-32K Q4_0 | 277,78 | 2,179x | 3,33 | 5.274 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 292,87 | 2,297x | 3,54 | 5.368 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 297,65 | 2,335x | 3,62 | 5.486 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-32K Q8_0 | 278,41 | 2,184x | 3,36 | 5.322 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 290,79 | 2,281x | 3,56 | 5.464 |

Desglose por categoría para DFlash2 Q4_0-mix (vocab completo):

| Categoría | tok/s ponderado | vs Plain | Long. aceptada viva |
|---|---:|---:|---:|
| coding | 286,56 | 2,248x | 3,58 |
| extraction | 378,68 | 2,987x | 4,80 |
| humanities | 272,18 | 2,133x | 3,40 |
| math | 350,87 | 2,748x | 4,41 |
| reasoning | 335,98 | 2,635x | 4,22 |
| roleplay | 261,77 | 2,051x | 3,26 |
| stem | 245,53 | 1,926x | 3,06 |
| writing | 301,55 | 2,361x | 3,77 |

Muestreo no greedy (T=0,6, top_p=0,95, top_k=20, 16 prompts): objetivo solo 127,68 tok/s; borrador greedy 251,46 tok/s (1,970x, 3,15 de longitud aceptada); borrador probabilístico 280,50 tok/s (2,197x, 3,51).

## Requisitos de hardware

- VRAM del borrador: aproximadamente 1.046 MiB de sobrecarga sobre el objetivo solo (pico total 5.034 MiB con objetivo Q6_K y caché KV q8_0).
- GPU probada: RTX 4090 (24 GB). Cabe holgadamente en GPU de consumo de gama alta.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para mayor margen de contexto y concurrencia.
- Despliegue: `llama.cpp` upstream v1.1.0 / b13171+ con `llama-server`, flags `--spec-type draft-dflash2 --spec-draft-n-max 7`, `-ngl 99 -ngld 99`, `-fa on`, caché KV `q8_0`.
- Throughput medido: 298,06 tok/s en el mejor brazo (2,338x sobre el objetivo solo).
- Latencia: no se publican cifras de latencia por token; el throughput agregado es el indicador disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput (RTX 4090) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| DFlash2 Q4_0-mix (este) | 973 M | 65.536 | 298,06 tok/s | Apache 2.0 | Hugging Face |
| Official Q8_0 (Nanbeige4.3-3B-Dflash2-GGUF) | no disponible | no disponible | 287,16 tok/s | Apache 2.0 | Hugging Face |
| Official Q4_K_M (Nanbeige4.3-3B-Dflash2-GGUF) | no disponible | no disponible | 296,13 tok/s | Apache 2.0 | Hugging Face |
| ngram-mod (borrador n-grama) | no aplica | no aplica | 135,24 tok/s | no aplica | integrado en llama.cpp |

No se dispone de datos de otros borradores DFlash2 comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como borrador emparejado con Nanbeige4.3-3B y requiere `llama.cpp` upstream con soporte `nanbeige` y `--spec-type draft-dflash2`.
- Las aceleraciones medidas son específicas de RTX 4090, decodificación greedy y caché KV q8_0; el rendimiento puede variar en otro hardware o configuraciones.
- Las variantes VocaTrim reducen la longitud aceptada (3,33 a 3,62 frente a 3,73 del vocabulario completo), por lo que el ahorro de ancho de banda no siempre compensa en throughput.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano.
- Riesgo de alucinación heredado del modelo objetivo; el borrador no corrige errores semánticos, solo acelera la generación verificada.
- El muestreo no greedy requiere `--spec-draft-sampling probabilistic` para mantener la aceleración; el modo greedy pierde aproximadamente un 15% de throughput.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo objetivo Nanbeige4.3-3B por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- GGUF oficial DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
- GGUF del objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
