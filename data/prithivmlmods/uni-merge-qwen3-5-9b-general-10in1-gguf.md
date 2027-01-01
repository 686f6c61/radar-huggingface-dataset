# prithivMLmods/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1-GGUF es la distribucion en formato GGUF del checkpoint multimodal unificado Uni-Merge-Qwen3.5-9B-General-10in1, desarrollado por InclusionAI y empaquetado para llama.cpp por el usuario de Hugging Face prithivMLmods. Parte de Qwen/Qwen3.5-9B (9.197.093.888 parametros en precision completa) y fusiona diez especialistas abiertos —cinco LLM y cinco MLLM— mediante CADS-Flow, una tecnica de merging sin reentrenamiento ni sobrecoste de inferencia. El resultado cubre codigo, matematicas, razonamiento, seguimiento de instrucciones, grounding de GUI, salida estructurada, OCR y razonamiento espacial en un unico modelo de proposito general.

La relevancia practica esta en que consolida diez capacidades especializadas en un solo juego de pesos: el autor reporta una retencion del 101,62 % en el conjunto Common-8 y del 102,71 % en la absorcion de especialistas, con mejoras medias de +1,32 y +12,88 puntos respectivamente frente al modelo base. Esta publicacion concreta anade builds GGUF calibrados con imatrix, incluido un encoder visual `mmproj-F16.gguf` de 875,6 MiB, y soporte de Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos.

El repositorio ocupa 131,9 GB e incluye tanto pesos BF16 para Transformers, vLLM y SGLang como cuantizaciones de 3 y 4 bits para llama.cpp, Ollama y LM Studio. Se distribuye bajo licencia Apache 2.0, con terminos heredados de los modelos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM/VLM) basada en Qwen3.5-9B, con cabezas adicionales de Multi-Token Prediction (MTP) |
| Parametros totales | 9.197.093.888 (aprox. 9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (vLLM se lanza con `--max-model-len 20480` segun el autor) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S; encoder visual en F16 |
| Idiomas soportados | en, zh (segun metadatos; los tags incluyen tambien `multilingual` y `translation`) |
| Licencia | Apache 2.0 (sujeta a terminos upstream: MIT para `ornith-ai/Ornith-1.5-9B` y `microsoft/Sico-GUI-9B`; sin etiqueta explicita para `ZoomGain-9B` y `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200`) |
| Formato de pesos | GGUF (BF16 e imatrix cuantizados) y BF16 para Transformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 131,9 GB |
| Libreria | transformers |

Tamano de los ficheros GGUF publicados:

| Fichero | Cuantizacion | Tamano |
|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1.BF16.gguf | BF16 | 18,4 GB |
| Uni-Merge-Qwen3.5-9B-General-10in1.Q3_K_S.gguf | Q3_K_S | 4,36 GB |
| Uni-Merge-Qwen3.5-9B-General-10in1.IQ3_S.gguf | IQ3_S | 4,56 GB |
| Uni-Merge-Qwen3.5-9B-General-10in1.IQ3_M.gguf | IQ3_M | 4,61 GB |
| Uni-Merge-Qwen3.5-9B-General-10in1.Q3_K_M.gguf | Q3_K_M | 4,8 GB |
| Uni-Merge-Qwen3.5-9B-General-10in1.Q3_K_L.gguf | Q3_K_L | 5,15 GB |
| Uni-Merge-Qwen3.5-9B-General-10in1.IQ4_XS.gguf | IQ4_XS | 5,4 GB |
| Uni-Merge-Qwen3.5-9B-General-10in1.Q4_K_S.gguf | Q4_K_S | 5,49 GB |
| Uni-Merge-Qwen3.5-9B-General-10in1.IQ4_NL.gguf | IQ4_NL | 5,61 GB |
| Uni-Merge-Qwen3.5-9B-General-10in1.Q4_K_M.gguf | Q4_K_M | 5,83 GB |
| mmproj-F16.gguf (encoder visual) | F16 | 875,6 MiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de 9,2 B de parametros en bfloat16 con torre de vision propia. Sobre esa base, InclusionAI aplica CADS-Flow, un metodo de fusion de modelos sin entrenamiento (training-free) que absorbe diez especialistas abiertos: cinco orientados a texto (LLM) y cinco multimodales (MLLM). Segun el autor, la fusion no introduce reentrenamiento adicional ni sobrecoste en tiempo de inferencia, de modo que el coste por token es el de un unico modelo de 9 B.

La innovacion tecnica destacada en la model card es la combinacion de dos elementos. Por un lado, el algoritmo de merging CADS-Flow, con un mecanismo de "modulefit" para alinear modulos de especialistas heterogeneos. Por otro, la inclusion de cabezas de Multi-Token Prediction (MTP) repaquetadas en los propios pesos GGUF: en lugar de requerir un modelo borrador separado, el fichero GGUF contiene cabezas adicionales que predicen varios tokens futuros en un solo forward pass, habilitando decodificacion especulativa local con un unico fichero.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la base Qwen3.5-9B. Los especialistas fusionados incluyen, segun los terminos de licencia citados, `ornith-ai/Ornith-1.5-9B`, `microsoft/Sico-GUI-9B`, `ZoomGain-9B` y `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200`; el resto de los diez especialistas no se identifica en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y seguimiento de instrucciones en ingles y chino.
- Capacidades multimodales de vision-lenguaje: el repositorio incluye `mmproj-F16.gguf` y el pipeline es `image-text-to-text`, por lo que acepta imagenes como entrada junto a texto.
- OCR y parseo de documentos (benchmark olmOCR-Bench reportado).
- Grounding de interfaz grafica (ScreenSpot-Pro) y comprension de capturas de pantalla.
- Razonamiento espacial evaluado en ZoomBench y vstar.
- Generacion de SQL y salida estructurada (tag `sql`).
- Razonamiento matematico y de codigo, con evaluaciones en MATH-500, GSM8K y LiveCodeBench.
- Decodificacion especulativa integrada mediante MTP GGUF, sin modelo borrador externo.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card, aunque los tags incluyen `text-generation-inference` y el modelo hereda la base Qwen3.5.
- Modo de razonamiento (`thinking`): uno de los especialistas lleva `think` en su nombre, pero no se documenta un modo de pensamiento con etiquetas think en esta ficha.
- Capacidades en dominios de salud, e-commerce, IA encarnada y traduccion: aparecen como tags (`medical`, `healthcare`, `embodied-ai`, `ecommerce`, `translation`), sin evaluaciones especificas mas alla de las citadas.

## Casos de uso

- Parseo de documentos y OCR en pipeline de digitalizacion: el modelo combina torre de vision y un especialista fusionado de OCR y document parsing (olmOCR-Bench 52,40), de modo que puede extraer texto y estructura de facturas, formularios o PDFs escaneados en una sola pasada de inferencia local con GGUF.
- Automatizacion de interfaces mediante agentes GUI: el grounding de ScreenSpot-Pro (45,67) permite localizar elementos en capturas para tareas de escritorio o navegador dentro de un bucle agente; al ejecutarse en llama.cpp, encaja en estaciones de trabajo sin GPU de datacenter.
- Asistente de analitica con generacion de SQL: el tag `sql` y la ventana operativa de hasta 20480 tokens en vLLM permiten traducir preguntas en lenguaje natural a consultas sobre esquemas grandes y validar resultados en un unico modelo.
- Atencion al cliente en ingles y chino: el modelo soporta ambos idiomas y combina razonamiento e instrucciones precisas (IFEval 84,47), util para conversaciones multi-turno con documentacion adjunta (imagen) como contexto.
- Tutor o copiloto de matematicas y programacion: las mejoras en MATH-500 16K (87,40) y GSM8K (96,06) permiten resolver ejercicios paso a paso y explicar soluciones, ademas de revisar codigo generado en LiveCodeBench (48,57).
- Extraccion de informacion en e-commerce a partir de imagenes de producto: el modelo multimodal puede leer fichas, etiquetas y precios desde una imagen y devolver campos estructurados, tarea alineada con los tags `ecommerce` y `document-parsing`.
- Inferencia local con MTP en equipos de consumo: el formato GGUF con cabezas MTP elimina la necesidad de disponer de un modelo borrador adicional, simplificando despliegues en una sola GPU de 8-12 GB con cuantizacion Q4 o Q3.

## Benchmarks y rendimiento

El autor reporta, en la model card, la retencion media de los especialistas fusionados frente al modelo base. Resultados de Common-8 (media de 7 benchmarks):

| Benchmark | Base | Uni-Merge 10in1 | Delta |
|---|---|---|---|
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |
| Media Common-8 | — | 101,62 % retencion | +1,32 |

Benchmarks de especialistas, con las cifras que el autor cita en el texto de presentacion:

| Benchmark | Base | Uni-Merge 10in1 |
|---|---|---|
| MATH-500 16K | 51,20 | 87,40 |
| GSM8K | 69,75 | 96,06 |
| LiveCodeBench | 26,86 | 48,57 |
| MMLU | 67,23 | 86,53 |
| GPQA-Diamond | 60,10 | 73,23 |
| HR-Bench-4K | 72,62 | 79,50 |
| Jev-Decisions | 55,40 | 61,00 |
| ScreenSpot-Pro | 41,75 | 45,67 |
| ZoomBench | 48,70 | 52,49 |
| olmOCR-Bench | 49,62 | 52,40 |
| vstar | 81,68 | 83,77 |
| Media de especialistas | — | +12,88 |

Los agregados citados en el texto son 101,62 % de retencion Common-8, 102,71 % de absorcion global de especialistas, 108,81 % para los especialistas LLM y 98,64 % para los MLLM. Los datos corresponden al checkpoint BF16 original; no se han publicado resultados para las cuantizaciones GGUF concretas de este repositorio.

## Requisitos de hardware

- Cuantizacion Q3_K_S: 4,36 GB de pesos. Cabe en GPU de 8 GB con margen para el KV cache con contexto moderado.
- Cuantizacion Q4_K_M: 5,83 GB de pesos, recomendada por el autor. Junto con `mmproj-F16.gguf` (0,88 GB) y el KV cache, encaja comodamente en una GPU de 12 GB (RTX 3060 12 GB, RTX 4070) o en una de 16-24 GB (RTX 4090) con contexto largo.
- BF16 GGUF: 18,4 GB. Requiere al menos 24 GB de VRAM para inferencia holgada (RTX 4090, L4, A5000) o 32-48 GB para contexto extendido.
- vLLM / SGLang con los pesos BF16 completos: GPU de datacenter (A100 40/80 GB, H100) con `--max-model-len 20480` es la configuracion indicada por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Transformers, vLLM, SGLang y text-generation-inference (tag `text-generation-inference`).
- Encoder visual: hay que cargar `mmproj-F16.gguf` de forma conjunta para habilitar la entrada de imagen.
- Decodificacion especulativa: los GGUF MTP aspiran a acelerar la generacion en local sin modelo borrador adicional; no se publican cifras de throughput o latencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1-GGUF | 9,2 B | no disponible (20480 en vLLM segun el autor) | Merge de 10 especialistas, multimodal, MTP | Apache 2.0 con terminos upstream | GGUF imatrix + BF16 en HF |
| Qwen/Qwen3.5-9B (base) | 9,2 B | no disponible | Modelo base oficial, sin fusion de especialistas | Apache 2.0 | Transformers / vLLM |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 | 9,2 B | no disponible | Checkpoint BF16 original | Apache 2.0 | Transformers / vLLM / SGLang |
| `ornith-ai/Ornith-1.5-9B` (especialista LLM fusionado) | 9 B | no disponible | Un dominio especializado concreto | MIT | Referencia upstream |
| `microsoft/Sico-GUI-9B` (especialista MLLM fusionado) | 9 B | no disponible | Grounding de GUI | MIT | Referencia upstream |

No hay modelos directamente comparables con la misma combinacion de fusion de diez especialistas y empaquetado GGUF imatrix; la comparativa mas relevante es contra el modelo base Qwen3.5-9B y frente a sus especialistas individuales, que el merging agrega con una retencion media del 102,71 % segun el autor.

## Limitaciones y advertencias

- La fusion reune diez especialistas entrenados por terceros; los sesgos de cada uno se acumulan en el modelo final y no se han documentado auditorias de sesgo.
- Riesgo de alucinacion propio de modelos de 9 B, especialmente en tareas de OCR o documentos donde el resultado de olmOCR-Bench (52,40) indica margen de mejora. No se reportan tasas de alucinacion especificas.
- Idiomas oficialmente soportados en los metadatos: ingles y chino. El tag `multilingual` y `translation` sugiere cobertura adicional, pero no se documenta comportamiento en castellano.
- Longitud de contexto no declarada en la model card; el `--max-model-len 20480` citado para vLLM es una configuracion del autor, no una especificacion oficial.
- Licencia Apache 2.0 sujeta a terminos upstream: `ornith-ai/Ornith-1.5-9B` y `microsoft/Sico-GUI-9B` con licencia MIT, mientras que `ZoomGain-9B` y `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200` carecen de etiqueta de licencia explicita. Esto puede condicionar el uso comercial y requiere revision legal antes de producción.
- Los benchmarks reportados corresponden al checkpoint BF16; el impacto de las cuantizaciones Q3/Q4 sobre el rendimiento no se mide en la informacion disponible.
- El uso multimodal en GGUF requiere cargar `mmproj-F16.gguf`; omitirlo deja el modelo solo en modo texto.
- El soporte de tool calling y de agentes no esta documentado explicitamente en la model card, aunque el modelo base Qwen3.5 lo suele ofrecer.
- El repositorio pesa 131,9 GB: la descarga completa no es viable en discos de consumo sin seleccionar ficheros concretos.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Reference en la model card: arXiv:2612.38977
- Ficheros GGUF: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF/blob/main/Uni-Merge-Qwen3.5-9B-General-10in1.BF16.gguf
- Fichero Q4_K_M (recomendado): https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF/blob/main/Uni-Merge-Qwen3.5-9B-General-10in1.Q4_K_M.gguf
- Fichero IQ4_NL (recomendado): https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF/blob/main/Uni-Merge-Qwen3.5-9B-General-10in1.IQ4_NL.gguf
- Encoder visual: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF/blob/main/mmproj-F16.gguf
- Especialistas upstream mencionados: https://huggingface.co/ornith-ai/Ornith-1.5-9B, https://huggingface.co/microsoft/Sico-GUI-9B, https://huggingface.co/ZoomGain-9B, https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200
