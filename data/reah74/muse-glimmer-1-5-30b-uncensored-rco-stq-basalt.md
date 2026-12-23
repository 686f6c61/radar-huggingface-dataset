# reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt es un paquete de cuantizacion de precision mixta (formato STQ PAIR1) publicado por el usuario reah74 sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado de la familia Meta Muse Glimmer 1.5 30B. El paquete esta disenado para ejecutarse en una unica GPU consumer de 16 GB (RTX 5080) con contexto de 128K en KV INT8, decodificacion especulativa DFlash2 y vision multimodal.

La aportacion principal es el uso de las tablas de asignacion de tensores del proyecto GSQ-RCO como senal de importancia para distribuir tasas STQ discretas entre las 260 proyecciones densas del transformer, logrando dos variantes (A, orientada a calidad, 12,902 GiB; B, orientada a memoria, 12,222 GiB) que reducen el tamano del fichero entre un 6,89 % y un 11,80 % respecto al pack de referencia. No se trata de ficheros GGUF GSQ-RCO ni de una implementacion exacta de GSQ-RCO, sino de variantes STQ-Trellis PAIR1 independientemente cuantizadas.

El modelo cubre la tarea image-text-to-text, soporta ingles y coreano, y se distribuye bajo licencia Apache-2.0 con el motor de inferencia Basalt (MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas, proyecciones fusionadas de atencion Q/gate/K/V, salida de atencion y FFN gate/up/down) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) con KV INT8 |
| Tipos de cuantizacion | STQ PAIR1 Hadamard/trellis de precision mixta; variantes RCO-IQ3_S-STQ (2,76505 bpw reales) y RCO-IQ3_XXS-STQ (2,53311 bpw reales); embeddings y cabeza de salida NVFP4 heredados |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 single-file pack (libreria `basalt`); no es GGUF |

Datos adicionales del paquete:

| Variante | bpw STQ real | Tamano fichero | Pesos de texto | Pesos en GPU (spec 16) | Reduccion vs referencia |
|---|---:|---:|---:|---:|---:|
| RCO-IQ3_S-STQ (A, calidad) | 2,76505 | 12,902 GiB | 9,512 GiB | 11,251 GiB | 6,89 % |
| RCO-IQ3_XXS-STQ (B, memoria) | 2,53311 | 12,222 GiB | 8,833 GiB | 10,571 GiB | 11,80 % |
| Referencia STQ 3,00bpw-Attn3,50 | 3,09155 | 13,857 GiB | 10,469 GiB | 12,207 GiB | — |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con 52 capas, proyecciones de atencion fusionadas (Q, gate, K y V en una sola proyeccion), proyeccion de salida de atencion y tres proyecciones FFN (gate, up y down). El paquete incorpora ademas un codificador de vision y un drafter DFlash2 para decodificacion especulativa, ambos heredados sin cambios del pack de referencia. Los embeddings y la cabeza de salida se mantienen en NVFP4.

La cuantizacion se realizo directamente desde los Safetensors BF16 del checkpoint no censurado mediante STQ PAIR1 con transformada de Hadamard y cuantizacion trellis, sin recuantizar ningun tensor GGUF. Las etiquetas IQ3_S e IQ3_XXS se refieren unicamente a las tablas de asignacion de origen: la asignacion se mapeo a tasas STQ discretas en pasos nominales de 0,125 bpw usando la puntuacion agregada de precision del GGUF de origen con pendiente 0,75 y offsets especificos por variante (A: 0,36; B: 0,34). La proyeccion fusionada de atencion comparte una unica tasa y se impuso un minimo de 2,125 bpw para evitar un escalon de calidad del codebook PAIR1 observado en pruebas locales.

Los componentes no STQ (1.153 tensores verificados: embeddings NVFP4, cabeza de salida, normas, codificador de vision, drafter DFlash2 y tokenizador) no se re-codificaron desde el checkpoint no censurado, por lo que se trata de packs hibridos. La verificacion de integridad paso para ambos: 260 tensores STQ presentes, 1.153 tensores no STQ comprobados contra la base y hashes SHA-256 verificados. En 25 tensores muestreados, el NMSE mediano de descuantizacion completa fue 0,01806 (A) y 0,02977 (B).

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y coreano.
- Procesamiento multimodal image-text-to-text mediante el codificador de vision heredado.
- Decodificacion especulativa DFlash2 (spec 16) para acelerar la generacion, con ganancias de decodificacion de aproximadamente 2,5x a 3x frente a spec 0 segun los datos del autor.
- Contexto largo de hasta 131.072 tokens con KV cache en INT8.
- Modo de razonamiento de bajo esfuerzo (low reasoning effort) empleado en las pruebas de rendimiento.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con 11,25 GiB (variante A) o 10,57 GiB (variante B) de pesos en GPU, el modelo cabe en una RTX 5080 de 16 GB y permite conversaciones image-text-to-text sin depender de la nube.
- Analisis de documentos largos: la ventana de 131.072 tokens con KV INT8 permite procesar informes, contratos o bases de codigo extensas en una sola pasada; la variante B mantiene 178,1 tok/s de decodificacion a 128K frente a 116,5 tok/s de A.
- Generacion asistida en tiempo real: con DFlash2 activado, la decodificacion alcanza 170-212 tok/s en contextos de 4K a 64K, adecuada para interfaces interactivas de chat o autocompletado.
- Procesamiento por lotes con prompts largos: el prefill supera los 2.000 tok/s incluso a 128K, lo que permite ingerir documentos extensos con latencia de primer token baja.
- Investigacion sobre cuantizacion extrema: los planes de tasas exactos y las tablas de mapeo incluidas en `quantization/` sirven para estudiar el compromiso entre bpw, NMSE de descuantizacion y velocidad en modelos de 30B.
- Despliegue en entornos con VRAM limitada: la variante B reduce el fichero un 11,80 % respecto a la referencia y libera aproximadamente 0,68 GiB de VRAM, util para compartir GPU con otros procesos.
- Evaluacion comparativa de decodificacion especulativa: el par de variantes y los datos con spec 16 y spec 0 permiten medir el impacto del drafter DFlash2 en distintos niveles de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente mediciones de rendimiento en una RTX 5080 16 GB (Ryzen 9 7900, 64 GB RAM, Windows WDDM, Basalt v0.10.0 build `69c1f47665`, KV INT8, contexto maximo 131.072, vision desactivada, peticion unica, generacion greedy, semilla 1, low reasoning effort, 128 tokens de salida reservados, cache de prompt desactivada, mediana de 3 ejecuciones).

DFlash2 activado (spec 16):

| Contexto | Referencia prefill / decode (tok/s) | A prefill / decode (tok/s) | B prefill / decode (tok/s) |
|---|---:|---:|---:|
| 4K | 2960,7 / 180,1 | 2858,6 / 170,2 | 2990,9 / 171,1 |
| 16K | 2822,8 / 182,0 | 2732,3 / 161,1 | 2851,2 / 173,6 |
| 32K | 2684,4 / 173,5 | 2601,3 / 144,2 | 2711,0 / 204,8 |
| 64K | 2448,5 / 147,8 | 2380,5 / 158,7 | 2471,7 / 212,5 |
| 128K | 2089,8 / 133,2 | 2038,3 / 116,5 | 2105,8 / 178,1 |

DFlash2 desactivado (spec 0):

| Contexto | Referencia prefill / decode (tok/s) | A prefill / decode (tok/s) | B prefill / decode (tok/s) |
|---|---:|---:|---:|
| 4K | 3027,8 / 67,6 | 3040,9 / 68,9 | 3050,9 / 72,7 |
| 16K | 2879,9 / 66,2 | 2899,9 / 66,9 | 2910,0 / 71,2 |
| 32K | 2733,6 / 65,1 | 2755,1 / 66,4 | 2764,0 / 70,2 |
| 64K | 2490,9 / 63,3 | 2506,1 / 64,3 | 2515,8 / 68,2 |
| 128K | 2119,2 / 59,8 | 2132,7 / 60,7 | 2138,7 / no disponible |

Las etiquetas de contexto corresponden a longitudes reales de prompt de 4.079, 16.361, 32.737, 65.489 y 129.925 tokens. La VRAM se muestreo a nivel de sistema con intervalos de 1 segundo, por lo que las asignaciones instantaneas pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,251 GiB de pesos en GPU para la variante A y 10,571 GiB para la B con spec 16; el resto del presupuesto de 16 GB se dedica a KV cache INT8 y buffers de contexto.
- GPU recomendada segun el autor: una RTX 5080 de 16 GB. Cualquier GPU con 16 GB o mas de VRAM deberia poder ejecutar los packs, aunque no se han publicado pruebas en otros modelos.
- Cabe en GPU consumer de 16 GB (RTX 5080); no hay datos sobre GPUs de 12 GB o menos.
- Opciones de despliegue: motor Basalt v0.10.0 con soporte STQ (build `69c1f47665` o posterior). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.038 a 2.991 tok/s y decodificacion de 116,5 a 212,5 tok/s con DFlash2; sin DFlash2, decodificacion de 59,8 a 72,7 tok/s. Los datos son de peticion unica; no se ha medido concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RCO-IQ3_S-STQ (A) | 30B | 128K | Basalt STQ, 2,76505 bpw | Apache-2.0 | Hugging Face (0 descargas) |
| RCO-IQ3_XXS-STQ (B) | 30B | 128K | Basalt STQ, 2,53311 bpw | Apache-2.0 | Hugging Face (0 descargas) |
| STQ 3,00bpw-Attn3,50 (referencia) | 30B | 128K | Basalt STQ, 3,09155 bpw | Apache-2.0 | Pack de referencia del autor |
| GSQ-RCO GGUF (ISTA-DASLab) | 30B | no disponible | GGUF GSQ-RCO | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (Meta) | 30B | no disponible | BF16 / NVFP4 | Apache-2.0 | Hugging Face |

La comparativa de rendimiento entre variantes se limita a las tablas de throughput del autor. No se han publicado evaluaciones de calidad que permitan comparar directamente A y B frente a la referencia o frente al modelo original.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored": el autor no documenta que filtros de seguridad se han eliminado ni como afecta al comportamiento en produccion.
- El autor advierte de que las variantes A y B son compromisos observados, no rankings exhaustivos de calidad; la referencia usa el modelo original de Meta y no la misma fuente no censurada, por lo que no es una ablacion controlada.
- Los packs son hibridos: 1.153 tensores no STQ (embeddings NVFP4, cabeza de salida, vision, drafter) provienen del pack de referencia y no del checkpoint no censurado, lo que puede introducir discrepancias respecto al modelo base completo.
- El NMSE mediano de descuantizacion es de 0,01806 (A) y 0,02977 (B) en 25 tensores muestreados; la variante B presenta mayor error de reconstruccion.
- El codebook PAIR1 mostro un escalon de calidad por debajo de 2,125 bpw en pruebas locales; no se garantiza el comportamiento con tasas inferiores.
- Solo se soportan ingles y coreano; el rendimiento en castellano no esta documentado.
- La compatibilidad de software esta restringida al motor Basalt con soporte STQ; no hay soporte documentado en otros runners.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base y del checkpoint no censurado deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt
- Modelo base no censurado: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (revision `c3dfca9ffb812d77a89ea5976565de8da79242dc`)
- Modelo original Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Tablas de asignacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/main/tensor-allocation
- Pack STQ de referencia: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Formato PAIR1 y codebook Sushi: https://github.com/beamivalice/sushi
- Atribucion trellis ExLlamaV3: https://github.com/turboderp-org/exllamav3
