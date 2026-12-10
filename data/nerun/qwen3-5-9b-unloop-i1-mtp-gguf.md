# nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF

## Resumen

Qwen3.5-9B-Unloop-i1-MTP-GGUF es un conjunto de cuantizaciones GGUF del modelo occ-ai/Qwen3.5-9B-Unloop, un transformer de la familia Qwen 3.5 con aproximadamente 9 mil millones de parametros, publicado por el usuario nerun. El paquete incluye cuantizaciones generadas con matriz de importancia (imatrix) mediante llama.cpp build b12977, con el bloque MTP (multi-token prediction) embebido en cada fichero y una plantilla de chat corregida (froggeric/Qwen-Fixed-Chat-Templates v22.5) insertada en los metadatos del tokenizer. El objetivo es ofrecer una version lista para llama.cpp con decodificacion especulativa nativa y un abanico de tamanos que va desde 2,9 GiB hasta 16,9 GiB en BF16.

El modelo base esta orientado a codigo, uso agentico, razonamiento y conversacion, e incluye soporte de vision mediante un proyector multimodal (mmproj) separado. Segun la model card, Unloop destaca por su estabilidad de generacion: registra un 0% de respuestas truncadas en el benchmark propio 3L2Mark, frente al 14,8% de PentaCoder y el 45,2% del Qwen 3.5 9B original.

La relevancia de esta publicacion radica en que combina cuantizacion imatrix, cabecera MTP para speculative decoding y plantilla de chat funcional en un unico paquete GGUF, lo que simplifica el despliegue local en llama.cpp sin necesidad de ficheros adicionales de plantilla ni de descargar el donante MTP por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5), con bloque MTP embebido y proyector de vision separado; detalles internos no disponibles |
| Parametros totales | 456.010.480 (dato de safetensors del modelo base; la nomenclatura del repo indica 9B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso fija `-fitc 32768`, no confirmado como maximo) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); BF16 y Q8_0 sin imatrix; imatrix disponible como fichero aparte (8 MiB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base occ-ai/Qwen3.5-9B-Unloop mas alla de su pertenencia a la familia Qwen 3.5, del soporte de vision mediante mmproj y de la presencia de un bloque MTP (multi-token prediction) que actua como cabecera de decodificacion especulativa. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El proceso de cuantizacion si esta documentado: conversion a BF16 con `convert_hf_to_gguf.py` (llama.cpp b12977), calculo de la matriz de importancia con `llama-imatrix` sobre una copia BF16 usando el dataset de calibracion `calibration_datav3` de bartowski1182, y generacion de cada cuantizacion con `llama-quantize --imatrix`. Los ficheros BF16 y Q8_0 no aplican la matriz de importancia: BF16 es el origen del calculo y Q8_0 la ignora por diseno. La innovacion destacable es la integracion del bloque MTP en cada cuantizacion, lo que habilita decodificacion especulativa (`--spec-type draft-mtp`) sin descargar el fichero donante `source/MTP-donor.gguf`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat corregida embebida en los metadatos del GGUF.
- Razonamiento y modo de pensamiento (los tags del repo incluyen `reasoning`; la model card no detalla el uso de etiquetas think).
- Generacion de codigo en multiples lenguajes; segun la model card rinde especialmente bien en todo salvo Python y SQL frente a PentaCoder.
- Capacidades agenticas y de razonamiento multi-paso (tag `agentic`).
- Vision: soportada cargando el proyector `mmproj-Q8_0.gguf` o `mmproj-BF16.gguf` con `--mmproj`.
- Decodificacion especulativa nativa mediante la cabecera MTP embebida.
- Estabilidad de generacion: 0% de respuestas truncadas en el benchmark 3L2Mark del autor.
- Eficiencia de tokens: consume de media un 9% menos de tokens por respuesta que PentaCoder.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Asistente de codigo local: con cuantizaciones desde 2,9 GiB (IQ1_S) hasta 7,1 GiB (Q6_K), el modelo puede ejecutarse en un portatil con GPU consumer para autocompletado, refactorizacion y explicacion de codigo, con la ventaja de que el 0% de truncamientos reduce las respuestas cortadas en mitad de una funcion.
- Agente autonomo de multiples pasos: la combinacion de etiqueta agentic, contexto configurable (el ejemplo usa 32.768 tokens) y decodificacion especulativa MTP permite cadenas de razonamiento largas con menor latencia por token generado.
- Atencion al cliente automatizada: la plantilla de chat corregida v22.5 embebida evita desajustes de formato en produccion, y el modo conversacional del modelo base lo hace adecuado para dialogos multi-turno.
- Procesamiento de documentos con imagenes: cargando el mmproj Q8_0 (595 MiB) se habilita vision para tareas de extraccion de datos de capturas, diagramas o formularios escaneados, sin cambiar de modelo.
- Despliegue en hardware limitado: la cuantizacion IQ1_S (2,9 GiB) permite ejecutar el modelo en GPUs de 4 GB o incluso en CPU con llama.cpp, util para prototipado y pruebas offline.
- Servidor de inferencia con llama-server: el ejemplo de la model card (`-ngl auto -c 0 -fit on -fitc 32768 -fa on -np 1 -ctk q8_0 -ctv q8_0`) esta pensado para servir peticiones con Flash Attention y cache KV cuantizada, adecuado para entornos de desarrollo internos.
- Evaluacion comparativa de cuantizaciones: el paquete incluye 26 variantes de cuantizacion mas BF16, lo que permite medir la degradacion de calidad frente al original en pipelines de investigacion.

## Benchmarks y rendimiento

La model card no publica cifras numericas de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo aporta datos comparativos del benchmark propio 3L2Mark del autor:

| Metrica | Unloop | PentaCoder | Qwen 3.5 9B original |
|---|---|---|---|
| Respuestas truncadas (cut-offs) | 0% | 14,8% | 45,2% |
| Tokens por respuesta (media) | 9% menos que PentaCoder | referencia | no disponible |
| Rendimiento por lenguaje | Gana en todo salvo Python y SQL | Mejor en Python y SQL | no disponible |

El autor indica que diferencias inferiores a 4 puntos en 3L2Mark caen dentro del margen de error y que, en tareas de codigo en la clase 8-9B, NVIDIA Nemotron 3.5 Bolt E4B es mas fuerte. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): de 2,9 GiB (IQ1_S) a 16,9 GiB (BF16); las opciones practicas para calidad razonable son Q4_K_M (5,5 GiB), Q5_K_M (6,3 GiB) y Q6_K (7,1 GiB).
- Vision: anadir 595 MiB (mmproj Q8_0) o 879 MiB (mmproj BF16) al presupuesto de VRAM.
- Cache KV: el ejemplo oficial usa cuantizacion q8_0 para claves y valores (`-ctk q8_0 -ctv q8_0`), lo que reduce el consumo frente a FP16 a contextos largos.
- GPU recomendadas: no especificadas por el autor. Por tamano, las cuantizaciones Q4-Q6 caben en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y superiores; BF16 requiere GPUs de 24 GB o mas (RTX 3090/4090, A100, H100).
- Consumer GPU: si, desde cuantizaciones IQ1/IQ2 en GPUs de 4-6 GB; Q4_K_M entra en 8 GB con margen ajustado.
- Despliegue: llama.cpp (obligatorio build b12343 o superior; v1.0.0 = b12359, v1.1.0 = b12774, v1.1.1 = b12977). El ejemplo usa `llama-server` con `-ngl auto -c 0 -fit on -fitc 32768 -fa on -np 1`.
- Decodificacion especulativa: `--spec-type draft-mtp --spec-draft-n-max 2` aprovecha la cabecera MTP embebida.
- Latencia y throughput: no disponibles; el autor solo afirma mejora de eficiencia por la reduccion del 9% en tokens de respuesta y por el MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (3L2Mark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Unloop (este) | ~9B (nomenclatura) | no disponible | 0% cut-offs, 9% menos tokens que PentaCoder | no disponible | GGUF en HF |
| PentaCoder (Qwen 3.5 9B) | ~9B | no disponible | 14,8% cut-offs, mejor en Python y SQL | no disponible | no disponible |
| Qwen 3.5 9B original | ~9B | no disponible | 45,2% cut-offs | no disponible | no disponible |
| NVIDIA Nemotron 3.5 Bolt E4B | E4B (MoE, activos no disponibles) | no disponible | El mas fuerte en codigo de la clase segun el autor | no disponible | GGUF via unsloth en HF |

## Limitaciones y advertencias

- Discrepancia de parametros: los safetensors del modelo base declaran 456.010.480 parametros, mientras la nomenclatura indica 9B; conviene verificar el tamano real antes de planificar el despliegue.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base occ-ai/Qwen3.5-9B-Unloop y la de Qwen 3.5 antes de produccion.
- Idiomas no documentados: no hay lista oficial de idiomas soportados.
- Contexto maximo no confirmado: el `-fitc 32768` del ejemplo es una configuracion, no necesariamente el limite del modelo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo razonamiento y el uso agentico requieren validacion externa.
- Sesgos: no documentados.
- Dependencia estricta de llama.cpp b12343 o superior; builds antiguos fallan al cargar con error de tensor faltante (`blk.0.ssm_beta.weight`).
- Cuantizaciones muy bajas (IQ1_S, IQ1_M, IQ2_XXS) degradan la calidad de forma notable; el autor no publica evaluaciones de perplejidad por cuantizacion.
- Los ficheros BF16 y Q8_0 no usan imatrix, por lo que su calidad relativa al original no se beneficia de la calibracion.
- El benchmark 3L2Mark es propio del autor de las cuantizaciones (nerun), no un benchmark independiente; los resultados deben tomarse con cautela.
- El propio autor reconoce que en codigo existen modelos mejores en la clase 8-9B (Nemotron 3.5 Bolt E4B).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF
- Modelo base: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop
- Plantilla de chat utilizada: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Leaderboard 3L2Mark: https://nerun.github.io/3L2Mark/leaderboard.html
- Benchmark 3L2Mark (repo): https://nerun.github.io/3L2Mark/
- Script de cuantizacion imatrix: https://github.com/nerun/imatrix-gguf-quantizer
- Dataset de calibracion: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- NVIDIA Nemotron 3.5 Bolt E4B GGUF (comparativa): https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
