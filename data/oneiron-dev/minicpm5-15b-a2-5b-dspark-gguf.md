# oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF

## Resumen

MiniCPM5-15B-A2.5B-DSpark-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por el usuario oneiron-dev sobre el modelo base openbmb/MiniCPM5-15B-A2.5B. Se trata de una cuantizacion en formato GGUF del modelo DSpark original de OpenBMB, disenada para acelerar la inferencia del modelo objetivo en llama.cpp mediante la tecnica de speculative decoding. El modelo emplea una arquitectura MoE (Mixture of Experts) con 15B parametros totales y 2,5B parametros activos, segun la nomenclatura del nombre del modelo.

El aporte principal de esta ficha es una cuantizacion optimizada con recorte de vocabulario (VocaTrim) y cuantizacion selectiva de la matriz `markov_w2`, manteniendo sin cuantizar la tabla de consulta `markov_w1` (F16) y la cabeza de confianza `conf_proj` (F32). Con ello se consigue, en una RTX 4090, una velocidad de decodificacion de 437,35 tok/s frente a los 290,30 tok/s del modelo objetivo sin draft, lo que supone una mejora de 1,507x.

El modelo esta publicado bajo licencia Apache 2.0, soporta ingles y chino, y requiere una version de llama.cpp con soporte para `minicpm5_moe` y `--spec-type draft-dspark`. El repositorio ocupa 4,1 GB y acumula 1.496 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (5 capas en el borrador DSpark) con cabeza Markov secuencial |
| Parametros totales | 659.566.081 (metadatos del Hub; el nombre indica 15B-A2,5B para el modelo objetivo) |
| Parametros activos | 2,5B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K, Q8_0 (variantes DS2, MW2Q8 y VocaTrim d2t) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 4,1 GB |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B y openbmb/MiniCPM5-15B-A2.5B-DSpark |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DSpark con `block_size=7` y 5 capas transformer. Incluye una tabla de consulta `markov_w1` en F16, una cabeza de confianza `conf_proj` en F32 y una GEMV Markov secuencial de 130.560 filas (`markov_w2.weight`). La cuantizacion aplicada por oneiron-dev mantiene sin cuantizar `markov_w1` y `conf_proj`, y cuantiza tanto el backbone transformer de 5 capas como `markov_w2.weight` a Q4_0, Q4_K o Q8_0 segun la variante. Ademas, incorpora cabezas reducidas `d2t` de llama.cpp (65K, 98K, 114K y 130K) que emparejan una LM head Q4_0 con una `markov_w2.weight` recortada y cuantizada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica destacable es la cuantizacion selectiva combinada con VocaTrim, que reduce el coste de memoria y mantiene la tasa de aceptacion del borrador (3,39 tokens aceptados por paso en la variante Q4_0_MW2Q8).

## Capacidades

- Generacion de texto en ingles y chino.
- Decodificacion especulativa como modelo borrador para el modelo objetivo MiniCPM5-15B-A2.5B.
- Soporte de tool calling y function calling (heredado del modelo base, segun tags `endpoints_compatible` y `conversational`).
- Soporte de agentes y razonamiento multi-paso (heredado del modelo base).
- Capacidades multilingues limitadas a ingles y chino.
- No se mencionan capacidades de vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia en produccion: usar el borrador junto con `MiniCPM5-15B-A2.5B-Q4_K_M.gguf` en llama.cpp con `--spec-type draft-dspark` para aumentar el throughput de 290,30 a 437,35 tok/s en una RTX 4090, reduciendo coste por token en servicios de generacion de texto.
- Servidores de chat de baja latencia: desplegar `llama-server` con el borrador y KV cache `q8_0` para atender conversaciones multi-turno con menor tiempo hasta el primer token efectivo en tareas de coding, extraccion y matematicas, donde la tasa de aceptacion alcanza 3,54-4,20 tokens por paso.
- Pipelines de generacion de codigo: integrar el borrador en flujos de autocompletado o generacion de codigo en IDE, aprovechando la mejora de 1,561x en la categoria coding medida en MT-Bench.
- Procesamiento de extraccion de datos: usar el borrador en tareas de extraccion estructurada, donde se observa la mayor ganancia (1,756x, 4,01 tokens aceptados), para procesar grandes volumenes de documentos.
- Evaluacion y benchmarking de modelos: emplear las distintas variantes cuantizadas (Q4_0_DS2, Q4_K_M_DS2, Q4_0_MW2Q8, Q8_0_DS2) para comparar el equilibrio entre velocidad, VRAM y tasa de aceptacion en entornos de investigacion.
- Despliegue en GPUs de consumo: ejecutar el borrador en una RTX 4090 con un pico de 10.118 MiB de VRAM (objetivo Q4_K_M + borrador + KV cache q8_0), lo que permite acelerar inferencia en estaciones de trabajo sin GPUs de datacenter.

## Benchmarks y rendimiento

Resultados en MT-Bench (80 prompts, greedy, KV cache q8_0, RTX 4090, llama.cpp):

| Arm | tok/s ponderado | vs Plain | vs BF16 oficial | Long. acept. en vivo | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 290,30 | baseline | — | — | — |
| `ngram-mod` | 319,18 | 1,099x | — | — | — |
| DSpark BF16 oficial (openbmb) | 401,15 | 1,382x | baseline | 3,41 | 10.656 |
| Q8_0 publico (dbstraffin) | 426,38 | 1,469x | — | 3,40 | 10.262 |
| Q4_K_M publico (dbstraffin) | 429,20 | 1,478x | — | 3,37 | 10.066 |
| DSpark Q4_0_DS2 | 434,56 | 1,497x | 1,083x | 3,38 | 10.102 |
| DSpark Q4_K_M_DS2 | 431,22 | 1,485x | 1,075x | 3,38 | 10.112 |
| DSpark Q4_0_MW2Q8 | 437,35 | 1,507x | 1,090x | 3,39 | 10.118 |
| DSpark Q4_0_DS2 + VocaTrim d2t-65K | 429,43 | 1,479x | 1,071x | 3,41 | 10.166 |
| DSpark Q4_0_DS2 + VocaTrim d2t-98K | 435,93 | 1,502x | 1,087x | 3,49 | 10.208 |
| DSpark Q4_0_DS2 + VocaTrim d2t-114K | 436,35 | 1,503x | 1,088x | 3,51 | 10.228 |
| DSpark Q4_0_DS2 + VocaTrim d2t-130K | 436,28 | 1,503x | 1,088x | 3,52 | 10.246 |
| DSpark Q4_K_M_DS2 + VocaTrim d2t-98K | 434,21 | 1,496x | 1,082x | 3,49 | 10.216 |
| DSpark Q4_0_MW2Q8 + VocaTrim d2t-98K | 435,84 | 1,501x | 1,087x | 3,49 | 10.220 |
| DSpark Q8_0_DS2 + VocaTrim d2t-98K | 428,26 | 1,475x | 1,068x | 3,56 | 10.488 |

Desglose por categoria para Q4_0_MW2Q8 (full vocab):

| Categoria | tok/s ponderado | vs Plain | Long. acept. en vivo |
|---|---:|---:|---:|
| coding | 453,57 | 1,561x | 3,54 |
| extraction | 508,70 | 1,756x | 4,01 |
| humanities | 378,69 | 1,304x | 2,90 |
| math | 530,41 | 1,827x | 4,20 |
| reasoning | 451,58 | 1,556x | 3,51 |
| roleplay | 396,59 | 1,367x | 3,04 |
| stem | 378,51 | 1,303x | 2,90 |
| writing | 450,93 | 1,553x | 3,49 |

Muestreo no greedy (T=1,0, top_p=0,95, top_k=20, 16 prompts): objetivo plano 290,40 tok/s; borrador ganador 373,80 tok/s (1,287x, 2,93 tokens aceptados en vivo).

## Requisitos de hardware

- VRAM pico con objetivo Q4_K_M, borrador ganador y KV cache q8_0: 10.118 MiB (objetivo solo: 9.238 MiB; sobrecoste del borrador: 880 MiB).
- GPU recomendada: NVIDIA RTX 4090 (medicion oficial). No se han publicado datos para A100, H100 u otras GPUs.
- Cabe en GPU de consumo de gama alta (RTX 4090) con 24 GB de VRAM; no se dispone de datos para GPUs con menos memoria.
- Opciones de despliegue: llama.cpp (`llama-server` con `-md` y `--spec-type draft-dspark`), requiere soporte upstream de `minicpm5_moe`.
- Latencia y throughput: 437,35 tok/s en RTX 4090 con Q4_0_MW2Q8; 373,80 tok/s con muestreo no greedy.
- Requiere compilacion de llama.cpp con soporte `--spec-type draft-dspark`; no necesita parches de motor ni cambios en el cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MT-Bench, RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF (Q4_0_MW2Q8) | 659.566.081 (borrador) | no disponible | 437,35 tok/s (1,507x vs plain) | Apache 2.0 | Hugging Face (GGUF) |
| openbmb/MiniCPM5-15B-A2.5B-DSpark (BF16 oficial) | no disponible | no disponible | 401,15 tok/s (1,382x vs plain) | Apache 2.0 | Hugging Face (BF16) |
| dbstraffin/MiniCPM5-DSpark-GGUF (Q4_K_M) | no disponible | no disponible | 429,20 tok/s (1,478x vs plain) | no disponible | Hugging Face (GGUF) |
| dbstraffin/MiniCPM5-DSpark-GGUF (Q8_0) | no disponible | no disponible | 426,38 tok/s (1,469x vs plain) | no disponible | Hugging Face (GGUF) |

## Limitaciones y advertencias

- Es un modelo borrador para decodificacion especulativa; no esta pensado para usarse como modelo generativo independiente sin el modelo objetivo.
- Solo soporta ingles y chino; no hay datos sobre otros idiomas.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B.
- Requiere una version de llama.cpp con soporte `minicpm5_moe` y `--spec-type draft-dspark`; versiones anteriores no funcionaran.
- El rendimiento medido corresponde exclusivamente a una RTX 4090 con llama.cpp; no hay datos de otras GPUs ni de otros motores de inferencia.
- La longitud de contexto no esta especificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo base DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Repositorio GGUF del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Borradores GGUF publicos (dbstraffin): https://huggingface.co/dbstraffin/MiniCPM5-DSpark-GGUF
