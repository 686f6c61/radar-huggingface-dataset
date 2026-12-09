# rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit

## Resumen

kai-decider-27b-qwen3.8-MLX-4bit es una conversión a formato MLX y cuantización de 4 bits del modelo kroonen-ai/kai-decider-27b-qwen3.8, un modelo de decisión construido sobre la arquitectura Qwen3.5 (tag `qwen3_5`) con 26.895.993.856 parámetros totales. Lo desarrolla el usuario rob-x-ai y está pensado para ejecutarse en Apple silicon mediante la librería mlx-lm. No es un modelo generativo de texto al uso: lee un estado y una serie de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones.

El modelo resuelve un problema concreto: la clasificación estructurada y la toma de decisiones con incertidumbre calibrada. En lugar de generar una respuesta libre, produce probabilidades por criterio, probabilidad de verdadero para preguntas booleanas y una distribución por niveles más su valor esperado para preguntas de puntuación. Las probabilidades se calibran con temperaturas por tipo definidas en `decision.json` (choice 1.01, noul 1.25, score 0.969).

Su relevancia radica en el formato: es una conversión MLX 4-bit (affine, group size 64, 15.1 GB) verificada contra el modelo bf16 original en transformers, con coincidencia total en OpenDecisions y JevBench (40 preguntas cada uno) y del 89,5% en 200 preguntas de Typed Decisions. La licencia es `muse-spark-open`, un régimen propio que conviene revisar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag `qwen3_5`), convertido a MLX |
| Parametros totales | 26.895.993.856 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits affine, group size 64 (15,1 GB); existe variante MLX 8-bit y GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | safetensors (MLX), cuantización 4-bit |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3.5, un transformer convertido a MLX para Apple silicon. La conversión se realizó con mlx-lm en el commit `3c5fda5` mediante el comando `mlx_lm.convert --quantize --q-bits 4 --q-group-size 64`, lo que produce pesos de 15,1 GB. El modelo no genera texto libre: su cabeza de decisión lee los logits de la posición del token anterior a cada marca (`mark`) y los proyecta sobre los identificadores de token de las etiquetas de cada opción, tal como implementa el código de decisión de transformers (`pipeline("decision")`).

Sobre el entrenamiento, la model card remite explícitamente al modelo base kroonen-ai/kai-decider-27b-qwen3.8 ("As in kroonen-ai/kai-decider-27b-qwen3.8"), por lo que en esta ficha no se dispone del número de tokens, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta el proceso de descontaminación: antes del entrenamiento, cada fila se comparó contra todos los ítems de los benchmarks públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicate (5-gramas de caracteres, umbral 0,7) y coincidencia de runs de 13 palabras; se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets como ARC, Aegis 2.0, Amazon ESCI, BANKING77 o CLINC150.

## Capacidades

- Clasificación de decisión estructurada: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estados estructurados: acepta un objeto `state` (por ejemplo, JSON con campos de negocio) y lo procesa junto con las preguntas.
- Probabilidades calibradas por tipo mediante temperaturas en `decision.json`.
- Integración con el ecosistema transformers: `DecisionConfig`, `label_token_ids` y `process_scores` permiten construir los prompts y leer las respuestas.
- Ejecución en Apple silicon vía mlx-lm (aunque la verificación reportada se hizo sobre backend CUDA de MLX).
- Capacidad multilingüe: solo inglés (`en`).
- No se documentan tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Triaje de facturas y cuentas por cobrar: con un `state` que contenga proveedor, importe, estado de pago y vencimiento, el modelo devuelve la probabilidad de cada estado (`paid`, `overdue`, `draft`), la probabilidad de alertar a finanzas (`noul`) y una puntuación de urgencia con valor esperado. Es adecuado porque separa la decisión de la generación de texto y ofrece incertidumbre explícita.
- Enrutamiento de tickets de soporte: dado un estado con el texto y metadatos del ticket, se formulan preguntas `choice` sobre categoría e intención y `noul` sobre escalado a humano; las probabilidades permiten fijar umbrales de derivación.
- Evaluación de riesgo en pipelines de decisión: la salida `score` con valor esperado sirve para ordenar casos por prioridad en lugar de usar una etiqueta discreta.
- Moderación o cumplimiento con criterios múltiples: se definen criterios como `choice` y se obtiene la probabilidad de cada uno, lo que permite auditar decisiones con trazas numéricas.
- Prototipado en portátiles Apple: la cuantización 4-bit (15,1 GB) permite ejecutar el modelo en equipos con memoria unificada suficiente sin GPU dedicada, útil para desarrolladores que iteran sobre lógica de decisión.
- Investigación en calibración: las temperaturas por tipo y las comparaciones contra bf16 (gaps de 0,001 y 0,004 en OpenDecisions y JevBench) lo hacen útil para estudiar el efecto de la cuantización 4-bit en la calidad de las probabilidades.
- Automatización de back office con estados JSON: cualquier flujo donde la entrada sea un registro estructurado y la salida una decisión con confianza (aprobación de crédito simple, validación de datos, clasificación documental).

## Benchmarks y rendimiento

La model card reporta una comparación de la conversión MLX 4-bit contra el modelo bf16 original en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Coincidencia en opción top | Gap medio de probabilidad | Precisión MLX 4-bit | Precisión bf16 |
|---|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,001 | no disponible | no disponible |
| JevBench | 40 | 100% | 0,004 | no disponible | no disponible |
| Typed Decisions | 200 | 89,5% | 0,083 (máx. 0,57) | 0,655 | 0,670 |

No se han publicado en la información disponible resultados absolutos de MMLU, HumanEval, GSM8K ni de otros benchmarks del modelo base.

## Requisitos de hardware

- VRAM/memoria: los pesos 4-bit ocupan 15,1 GB; se necesita memoria adicional para activaciones y contexto.
- Verificación reportada: MLX 0.32.5 sobre backend CUDA con una RTX PRO 6000 (no se probó en Apple silicon según la model card).
- Cabe en GPU de consumo con 24 GB o más (RTX 4090, RTX 3090) y en Mac con memoria unificada de 24 GB o superior; en 16 GB no es viable por el tamaño de los pesos.
- Despliegue: mlx-lm (commit `3c5fda5`), con transformers >= 5.26 para el código de decisión; existen variantes GGUF para Ollama y llama.cpp y una conversión MLX 8-bit.
- No se documenta latencia ni throughput. No hay servidor MLX que atienda peticiones de decisión, por lo que el forward pass debe ejecutarse manualmente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit | ~26,9 mil M | no disponible | MLX 4-bit safetensors | muse-spark-open | Hugging Face |
| kroonen-ai/kai-decider-27b-qwen3.8 | ~26,9 mil M (base) | no disponible | bf16 safetensors | no disponible en esta ficha | Hugging Face |
| rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit | ~26,9 mil M | no disponible | MLX 8-bit | muse-spark-open | Hugging Face |
| rob-x-ai/kai-decider-27b-qwen3.8-GGUF | ~26,9 mil M | no disponible | GGUF | muse-spark-open | Hugging Face |

No se dispone de datos de rendimiento de alternativas de la misma categoría (modelos de decisión) en la información proporcionada, por lo que la comparación se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No es un modelo generativo: no debe usarse para producir texto libre ni para tareas fuera del esquema de decisión (`choice`, `noul`, `score`).
- La cuantización 4-bit introduce desviaciones: en Typed Decisions la coincidencia baja al 89,5% y el gap máximo de probabilidad llega a 0,57, lo que puede alterar decisiones cerca de umbrales.
- La verificación se hizo sobre backend CUDA de MLX, no en Apple silicon; el comportamiento en hardware Apple no está validado en la model card.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de clasificación, el riesgo principal es la calibración errónea de probabilidades.
- La licencia `muse-spark-open` es un régimen propio del autor: hay que leer `LICENSE-MUSE-SPARK-OPEN.md` antes de cualquier uso comercial.
- Solapamiento a nivel de fuente con datasets de benchmarks (ARC, BANKING77, CLINC150, entre otros): aunque se eliminaron coincidencias exactas y near-duplicates, los resultados pueden estar inflados en dominios cubiertos por esas fuentes.
- El modelo base no documenta longitud de contexto en esta ficha; conviene consultar su model card antes de diseñar prompts largos.
- El pipeline declarado es `text-classification`, pero la salida real es probabilística por criterio; las herramientas que esperen etiquetas discretas necesitarán adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Variante GGUF: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- Variante MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio mlx-lm (commit usado): https://github.com/ml-explore/mlx-lm/commit/3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca
