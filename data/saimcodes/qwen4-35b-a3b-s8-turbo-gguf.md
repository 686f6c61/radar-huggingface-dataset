# saimcodes/Qwen4-35B-A3B-S8-Turbo-GGUF

## Resumen

Qwen4-35B-A3B-S8-Turbo-GGUF es una conversión y re-cuantización comunitaria del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario saimcodes con el objetivo de ejecutar un Mixture-of-Experts de gran tamaño en dispositivos ARM de gama baja con 4 GB de RAM, como un Samsung Galaxy S8 sin root. El repositorio contiene un shard 1 re-cuantizado (9,52 GB) con 489 matrices densas convertidas a Q4_0 y Q8_0, y un borrador especulativo opcional DFlash Q4_0 de 234 MB; el shard 2 (tabla de engramas por capa, 11,52 GB) no se duplica y debe descargarse de Unsloth.

El modelo base combina 35B de parámetros MoE con una tabla de n-gramas "engram" de 20B por capa, sumando 56,38B de parámetros totales. La propuesta es relevante porque demuestra inferencia offline de un MoE de esta escala en hardware de 2017 mediante streaming de expertos, repacking NEON en ARMv8.0-A y descarga del head de salida a la GPU Mali-G71 vía OpenCL, con velocidades de decodificación de 2,5 a 3,9 tokens por segundo en el dispositivo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tabla de engramas n-grama por capa; transformer con capas GATED_DELTA_NET |
| Parametros totales | 56,38B (35B MoE + 20B de tabla de engramas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q8_0 (matrices densas re-cuantizadas); IQ1_S, IQ2_XXS, IQ1_M, IQ2_XS, Q4_K (expertos enrutados); IQ4_NL (tabla de engramas, shard 2); borrador DFlash en Q4_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sharded, 2 shards) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Alibaba (Qwen4-35B-A3B) con 35B de parámetros en el bloque MoE y una tabla adicional de engramas n-grama por capa de 20B de parámetros, lo que eleva el total a 56,38B. El repositorio S8-Turbo no entrena el modelo: parte de la cuantización UD-IQ1_S de Unsloth y re-cuantiza 489 matrices densas de las capas blk.0 a blk.40 desde F32, BF16, Q8_0, Q5_K y Q4_K hacia Q4_0 y Q8_0, reduciendo el shard 1 en 224,5 MiB. Los 123 tensores de expertos enrutados (7,85 GB) y el embedding de tokens permanecen sin modificar byte a byte.

La innovación técnica principal está en el motor de ejecución asociado (BigMoeOnEdge, del repositorio github.com/saim-x/qwen4-35b-a3b-s8): streaming de expertos con O_DIRECT y mmap + MADV_RANDOM sobre el shard 2, repacking denso con NEON de 4x8 en ARMv8.0-A, descarga del head de salida a la GPU Mali-G71 mediante OpenCL con arm_dot_acc, y una pasada fusionada para GATED_DELTA_NET. Incluye además un borrador especulativo DFlash de difusión por bloques en Q4_0, con tasas de aceptación del 61,2 al 72,9 % en modo chatml sobre Mali-G71 con grafo completo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento de sentido común y aritmética básica (supera la prueba del bate y la pelota en todas las configuraciones medidas).
- Ejecución offline en dispositivos Android ARM64 sin conexión de red.
- Streaming de expertos con caché configurable (hasta 800 MiB en el S8 de referencia).
- Decodificación especulativa opcional mediante el borrador DFlash Q4_0 (61-73 % de aceptación en GPU Mali-G71).
- Modo de chat con plantilla chatml.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia offline en móviles de gama baja: el modelo puede ejecutarse en un Galaxy S8 con 4 GB de RAM sin root gracias al streaming de expertos con O_DIRECT y una caché de 800 MiB, lo que permite asistentes locales sin conexión en dispositivos de 2017.
- Investigación en decodificación especulativa para MoE: el borrador DFlash Q4_0 incluido permite experimentar con aceptación de borradores del 61 al 73 % en dispositivos de 6 a 12 GB de RAM con descarga completa a GPU Mali.
- Evaluación de motores de inferencia en ARM: el repositorio publica parches NEON y OpenCL para ARMv8.0-A y Mali-G71, útiles para desarrolladores que quieran reproducir o extender el motor BigMoeOnEdge.
- Pruebas de cuantización mixta: la re-cuantización de matrices densas a Q4_0/Q8_0 manteniendo los expertos en IQ1_S/IQ2_XXS sirve como caso de estudio de compromiso entre tamaño y perplejidad (2,24 a 3,42 en la muestra de 113 tokens).
- Demostraciones educativas de MoE en el borde: el APK de 16,5 KB y el CLI permiten mostrar en vivo cómo un modelo de 56,38B se ejecuta en un teléfono con 4 GB de RAM.
- Generación de texto en inglés y chino en entornos sin conectividad, como escenarios de campo o dispositivos aislados en modo avión.

## Benchmarks y rendimiento

| Configuración | Decode (tok/s) | Prefill (tok/s) | Lectura de expertos (MiB/tok) | Acierto de caché | Perplejidad (113 tok) | Bate y pelota |
|---|---:|---:|---:|---:|---:|---|
| v3.0 Turbo CLI (k=4, c=800, sub=0.15, 8T, Mali) | 2,54-3,874 | 4,3 | 5,58-5,88 | 80,5-81,5 % | 3,42 | Pasa |
| v3.0 Quality CLI (k=6, c=800, sub=0.15, 8T, Mali) | 2,35-3,441 | 3,4 | 8,71-9,58 | 74,5-81,5 % | 2,62 | Pasa |
| v3.0 Safe-RAM CLI (k=4, c=600, sub=0.15, 8T) | 3,553 | 4,2 | 9,05 | 74,4 % | 3,42 | Pasa |
| v3.0 Live Android APK (t=4 M2, c=350, Mali) | 2,11-3,0 | 3,8 | 6,8-16 | 72-88 % | 2,62 | Pasa |
| v3.0 Full Routing (k=8, c=800, sub=0, Mali) | 1,476-1,968 | 2,9 | 77,55-77,74 | 56,8-57,2 % | 2,24 | Pasa |
| v1.0 Baseline (UD-IQ1_S, k=8, c=0, 4T, mmap) | 1,052 | 2,1 | 224,0 | 0 % | 2,24 | Pasa |

Todas las mediciones se realizaron en un Galaxy S8 SM-G950F con Android 9 y sin root, en modo avión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4 GB de RAM en el dispositivo de referencia (Galaxy S8), con caché de expertos de 350 a 800 MiB; el repositorio completo ocupa 9,8 GB (shard 1 de 9,52 GB más borrador de 234 MB), y requiere además el shard 2 de 11,52 GB descargado de Unsloth.
- GPU recomendadas: Mali-G71 MP20 (integrada en Exynos 8895) para la descarga del head de salida vía OpenCL; el borrador DFlash requiere descarga completa a GPU, recomendado para dispositivos de 6 a 12 GB de RAM.
- Cabe en GPU de consumo: no está orientado a GPU de escritorio; el motor está diseñado para ARMv8.0-A con NEON y OpenCL en Mali.
- Opciones de despliegue: motor propio BigMoeOnEdge (bmoe-cli y APK de 16,5 KB); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,54-3,874 tok/s de decodificación y 4,3 tok/s de prefill en la configuración Turbo; 1,052 tok/s en la línea base v1.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decode en S8 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-S8-Turbo (este) | 56,38B totales (35B MoE + 20B engramas) | no disponible | 2,54-3,874 tok/s | Apache-2.0 | Hugging Face (shard 1 y borrador; shard 2 en Unsloth) |
| Qwen4-35B-A3B UD-IQ1_S (Unsloth) | 56,38B totales | no disponible | 1,052 tok/s (línea base) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (Alibaba, pesos originales) | 56,38B totales | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al mismo modelo base en distintas cuantizaciones, ya que la información disponible no incluye otros modelos de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay datos de rendimiento en castellano.
- La perplejidad de la muestra de 113 tokens (2,24-3,42) es una comprobación rápida, no una evaluación completa de calidad.
- La re-cuantización de matrices densas a Q4_0/Q8_0 puede degradar la calidad frente a los pesos originales; no se publican evaluaciones exhaustivas.
- El shard 2 no está incluido y debe descargarse por separado desde Unsloth y renombrarse; sin él el modelo no funciona.
- El borrador DFlash Q4_0 requiere 6 GB o más de RAM o descarga completa a GPU; en dispositivos de 4 GB es inestable y más lento que el motor híbrido CPU + Mali.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la cuantización provienen de Alibaba y Unsloth, por lo que conviene verificar sus términos.
- El motor BigMoeOnEdge es un proyecto comunitario sin soporte formal; no se documenta compatibilidad con ecosistemas estándar como llama.cpp o vLLM.
- Riesgo de alucinación no cuantificado en la información disponible.
- Las mediciones se hicieron en modo avión y con el dispositivo en reposo; el rendimiento puede degradarse con otras aplicaciones activas.

## Enlaces

- Hugging Face: https://huggingface.co/saimcodes/Qwen4-35B-A3B-S8-Turbo-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de código y APK: https://github.com/saim-x/qwen4-35b-a3b-s8
- Blog técnico con grabaciones en el S8: https://saim-x.github.io/qwen4-35b-a3b-s8/blog/
- Logs de benchmarks: https://github.com/saim-x/qwen4-35b-a3b-s8/blob/master/benchmarks/s8-v3-raw-logs.txt
- Traza por token: https://github.com/saim-x/qwen4-35b-a3b-s8/blob/master/benchmarks/s8-v3-per-token.csv
