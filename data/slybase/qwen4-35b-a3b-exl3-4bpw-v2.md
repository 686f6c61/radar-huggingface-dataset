# slybase/Qwen4-35B-A3B-EXL3-4bpw-v2

## Resumen

Qwen4-35B-A3B-EXL3-4bpw-v2 es una cuantización de 4,23 bits por peso (bpw) en formato EXL3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario slybase. Se trata de una cuantización mixta de libros de códigos (`mul24` + `mul1`) pensada para reducir el peso del modelo hasta unos 21,14 GB de shards en GPU más 10,56 GB de tabla n-gram en RAM de host, lo que permite ejecutar un MoE de 35B parámetros en GPUs de 24-32 GB.

El paquete ocupa 31,8 GB en el Hub y declara 10.562.625.152 parámetros en los metadatos de pesos, aunque el modelo base se anuncia como MoE de 35B con 3B activos. La relevancia de esta versión radica en su evaluación QuantMark: Tier S (Near-Lossless), con una fidelidad del 97,22 % y un KL macro de 0,028217 frente al modelo base. Se trata, por tanto, de una cuantización orientada a preservar la distribución de salida del original en tareas de agente, código, prosa y razonamiento.

Es importante señalar que esta cuantización no es portable con un motor estándar: los librocódigos `mul24` no son aceptados por `exllamav3` upstream ni por TensorFold upstream. El autor la validó sobre Radeon AI PRO R9700 (`gfx1201`, ROCm 10.2) con una build específica de TensorFold (`qwen4-exl3-mul24`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (familia qwen4_moe), con capas GDN/atención, expertos compartidos y MTP; modalidad image-text-to-text |
| Parametros totales | 35B en el modelo base (según nombre); 10.562.625.152 en los metadatos de pesos del repositorio |
| Parametros activos | 3B (según el identificador A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,23 bpw mixto (`mul24` y `mul1`); expertos enrutados L2-L38 a 4 bits, L0/L1/L39 a 6 bits, expertos compartidos a 6 bits, GDN/atención/indexer/lm_head/visión a 6 bits `mul1`, MTP a 4 bits `mul1`, n-gram K=4 `mul1` en RAM de host; soporta modo `exl3_int8` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout EXL3), biblioteca `exllamav3`; requiere motor compatible con `mul24` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de la familia qwen4, con dimensión de expertos enrutados que se cuantizan por capas: los expertos enrutados de las capas L2 a L38 se almacenan a 4 bits con códigos `mul24`, mientras que las capas L0, L1 y L39, los expertos compartidos, las capas GDN, la atención y el indexer se mantienen a 6 bits, con libros `mul1` en el caso de GDN, atención, indexer, `lm_head` y visión. Incluye un módulo MTP cuantizado a 4 bits `mul1` y una tabla n-gram K=4 en `mul1` alojada en RAM de host.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alignment (RLHF/DPO) del modelo base en la información proporcionada. La cuantización se calibró con un conjunto propio del autor, `cal_v2`, de tipo chat/tool-calling nativo de Qwen4, con 96/384 filas y 0 aciertos de contenido de 32 tokens frente a cuatro holdouts, según la model card. El pipeline declarado es `image-text-to-text`, coherente con la presencia de tensor `model.visual.*` en la cuantización.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Generación y comprensión de código, con soporte declarado de tool calling y escenarios agénticos (dominio `agentic` evaluado en QuantMark).
- Comprensión de imagen y texto (pipeline `image-text-to-text`; visión cuantizada a 6 bits `mul1`).
- Capacidades multilingües (dominio `multilingual` evaluado en QuantMark; idiomas concretos no disponibles).
- Soporte de `exl3_int8` como modo de precisión reducida adicional en el motor.
- Módulo MTP (multi-token prediction) incluido en el paquete.
- Integración con TensorFold para decodificación especulativa basada en tabla n-gram K=4 en RAM de host.

## Casos de uso

- Inferencia local en GPUs de 24-32 GB: el paquete deja los shards en 21,14 GB y la tabla n-gram en 10,56 GB de RAM de host, lo que permite ejecutar un MoE de 35B/3B en una Radeon AI PRO R9700 o una GPU de gama alta similar con el motor adecuado.
- Asistentes con tool calling en producción: la fidelidad del 97,28 % en el dominio `agentic` y la preservación de la distribución de salida hacen que el modelo cuantizado sea apto para flujos con function calling sobre el modelo base sin reentrenar.
- Generación de código en entornos de desarrollo local: el dominio `code` obtiene una fidelidad del 98,21 %, lo que permite autocompletado, refactorización y generación de tests en un equipo personal con GPU.
- Evaluación de cuantizaciones en pipelines de investigación: la existencia de una entrada QuantMark oficial con digest verificable y la comparación frente a las cuantizaciones de Mia (v1, v2, v3) permiten usar este paquete como referencia reproducible en estudios de pérdida de calidad.
- Procesamiento visual junto con texto: el pipeline `image-text-to-text` y la visión cuantizada a 6 bits permiten analizar capturas, gráficos o documentos escaneados con la ventana del modelo base.
- Clasificación y resumen de registros técnicos: los dominios `canary_syslogs`, `canary_scientific` y `prose` mantienen fidelidades entre 97,25 % y 98,90 %, útil para resumen de logs o extracción en entornos sin nube.
- Despliegue en hardware AMD: es una de las pocas cuantizaciones de la familia Qwen4 evaluada específicamente sobre Radeon AI PRO R9700 con ROCm 10.2, lo que permite aprovechar GPUs profesionales AMD en local.

## Benchmarks y rendimiento

Resultados QuantMark oficiales para Qwen4-35B-A3B-EXL3-4bpw-v2 (slice `fast_core`, 70 filas públicas, 72.743 tokens, `scoring_mode=topk_lower_bound`, `topk_k=20`, motor TensorFold, Radeon AI PRO R9700 32 GB):

| Métrica | Valor |
|---|---:|
| Fidelity tier | S (Near-Lossless) |
| Fidelity | 97,22 % |
| Macro KL (10 dominios) | 0,028217 |
| Top-1 match rate | 92,00 % |
| Fidelity excl. RealMark | 97,94 % |

Desglose por dominio:

| Dominio | KL medio | Fidelity |
|---|---:|---:|
| Agentic | 0,027582 | 97,28 % |
| Code | 0,018014 | 98,21 % |
| Multilingual | 0,030559 | 96,99 % |
| Prose | 0,011756 | 98,83 % |
| RealMark sessions | 0,095127 | 90,93 % |
| Reasoning | 0,012154 | 98,79 % |
| Canary Legal | 0,029395 | 97,10 % |
| Canary Literary | 0,027881 | 97,25 % |
| Canary Scientific | 0,018640 | 98,15 % |
| Canary Syslogs | 0,011063 | 98,90 % |

Comparativa `fast_core` (runs propias del autor, TensorFold):

| Modelo | Política | Top-1 | Macro-KL `lumped_20` | Macro-KL `api_k20` | KL agentic `api_k20` |
|---|---|---:|---:|---:|---:|
| v2 | Policy OFF | 92,26 % | 0,03511 | 0,02776 | 0,02231 |
| v2 | Policy ON | 92,00 % | 0,03550 | 0,02822 | 0,02758 |
| v1 | Policy OFF | 92,02 % | 0,03492 | 0,02781 | 0,02518 |
| v1 | Policy ON | 91,91 % | 0,03614 | 0,02878 | 0,02718 |
| Mia v2 (`v2-24GB`, 20,70 GB) | Policy OFF | 91,86 % | 0,03734 | 0,02969 | 0,02537 |
| Mia v2 (`v2-24GB`, 20,70 GB) | Policy ON | 91,68 % | 0,03850 | 0,03062 | 0,02513 |
| Mia v3 (`v3-24GB`, 20,68 GB) | QuantMark PR | 91,98 % | - | 0,03755 | 0,02264 |
| Mia v1 (`24GB`, BF16 PLE 57,6 GiB) | QuantMark PR | 92,32 % | - | 0,03340 | 0,02231 |

Otros benchmarks con el mismo motor TensorFold y Policy ON:

| Benchmark | v2 | v1 | Mia v2 |
|---|---:|---:|---:|
| `domains-v1` (25.361 tok, `exact_top128`) | 0,01964 (97,40 %) | 0,02036 (97,34 %) | 0,02005 (97,34 %) |
| `domains-v1` `tools_no_call` | 0,03162 | 0,03836 | 0,02893 |
| WikiText-2 (8x2048) | 0,04376 (92,47 %) | 0,04269 (92,44 %) | 0,04551 |

Velocidad declarada por el autor en Radeon AI PRO R9700 a 210 W, comparativa ABBA frente a v1: 291,35 tok/s de decode en BetterBench v0.6.1 (+0,38 %), 48,0 ms de TTFT p50 y 0 fallos de GPU.

## Requisitos de hardware

- Shards en GPU: 21,14 GB (19,69 GiB); tabla n-gram K=4 en RAM de host: 10,56 GB (9,84 GiB). Tamaño total del repositorio: 31,8 GB.
- Hardware de referencia: AMD Radeon AI PRO R9700 (32 GB, `gfx1201`), ROCm 10.2, 210 W.
- No cabe en GPUs consumer de 16 GB; en 24 GB entra con margen para shards pero sigue necesitando los 9,84 GiB de RAM de host para la tabla n-gram.
- Motores: el autor indica que `exllamav3` upstream y TensorFold upstream rechazan los libros `mul24`. Para reproducir números hay que usar `SlyBase/TensorFold@qwen4-exl3-mul24`. Otras GPUs necesitan una build con soporte `mul24`.
- Para motores que exigen visión en BF16 (por ejemplo TensorFold `r1-a --vision`) es necesario empalmar `model.visual.*` desde el shard 3 del modelo base BF16.
- Latencia y throughput declarados: 291,35 tok/s (decode), 48,0 ms TTFT p50, 0 fallos de GPU.
- No hay datos de despliegue en vLLM, llama.cpp, Ollama o TGI para este formato.

## Comparativa con modelos similares

| Modelo | Tamaño en GPU | Licencia | Motor | Top-1 | KL macro (`api_k20`) | KL agentic |
|---|---|---:|---|---:|---:|---:|
| Qwen4-35B-A3B-EXL3-4bpw-v2 (este) | 21,14 GB | apache-2.0 | TensorFold `qwen4-exl3-mul24` | 92,00 % (Policy ON) / 92,26 % (OFF) | 0,02776 (OFF) | 0,02231 (OFF) |
| Qwen4-35B-A3B-EXL3-4bpw (v1) | 21,14 GB | apache-2.0 | TensorFold `qwen4-exl3-mul24` | 91,91 % (ON) / 92,02 % (OFF) | 0,02781 (OFF) | 0,02518 (OFF) |
| Mia v2 (`v2-24GB`) | 20,70 GB | no disponible | TensorFold | 91,86 % (OFF) / 91,68 % (ON) | 0,02969 (OFF) | 0,02537 (OFF) |
| Mia v3 (`v3-24GB`) | 20,68 GB | no disponible | QuantMark PR | 91,98 % | 0,03755 | 0,02264 |
| Modelo base Qwen4-35B-A3B BF16 | no disponible (referencia) | apache-2.0 | exllamav3/TensorFold estándar | 100 % (referencia) | 0 | 0 |

## Limitaciones y advertencias

- Requiere un motor con soporte `mul24` (build `SlyBase/TensorFold@qwen4-exl3-mul24`); con `exllamav3` o TensorFold upstream la cuantización no carga, y los resultados QuantMark no son reproducibles.
- La fidelidad en el dominio `RealMark sessions` cae al 90,93 % (KL 0,095127), notablemente por debajo del resto de dominios; conviene evitar este paquete en tareas con esa distribución.
- El paquete necesita 9,84 GiB adicionales de RAM de host para la tabla n-gram, lo que condiciona el tamaño de la máquina anfitriona.
- La visión está cuantizada a 6 bits `mul1`; motores que exigen BF16 en el tower visual deben empalmar `model.visual.*` desde el shard BF16 del modelo base.
- El autor no publica datos sobre sesgos, alucinación, idiomas o longitud de contexto del modelo base en esta tag.
- Licencia apache-2.0 heredada del modelo base; no se declaran restricciones adicionales para uso comercial en la model card, aunque el motor específico puede tener sus propias condiciones.
- Los datos de rendimiento y fidelidad provienen de runs del propio autor y de QuantMark con `trust_tier=community`; no son de terceros independientes.
- El pipeline declarado es `image-text-to-text`, pero no se documentan capacidades de audio ni de tool calling más allá de lo evaluado en QuantMark.

## Enlaces

- Hugging Face: https://huggingface.co/slybase/Qwen4-35B-A3B-EXL3-4bpw-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión anterior v1: https://huggingface.co/slybase/Qwen4-35B-A3B-EXL3-4bpw
- Entrada QuantMark oficial: https://github.com/kindlingai/quantmark/blob/main/submissions/qwen4/slybase/exl3-4bpw-v2.json
- Entrada QuantMark de Mia v3: https://github.com/kindlingai/quantmark/blob/main/submissions/qwen4/mia-ailab/exl3-v3-24gb.json
- Entrada QuantMark de Mia v1: https://github.com/kindlingai/quantmark/blob/main/submissions/qwen4/mia-ailab/exl3-24gb.json
- TensorFold (rama con soporte mul24): https://github.com/SlyBase/TensorFold/tree/qwen4-exl3-mul24
- exllamav3: https://github.com/turboderp-org/exllamav3
