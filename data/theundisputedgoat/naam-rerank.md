# theundisputedgoat/naam-rerank

## Resumen

naam-rerank es un modelo de reranking de entidades para resolución de entidades en nombres indios romanizados. Lo desarrolla el usuario theundisputedgoat (apexxx01 en GitHub) como parte de su participación en la Adaptive Intelligence Challenge, y se construye sobre el modelo base Qwen/Qwen3.5-2B mediante un adaptador LoRA que se ha fusionado aritméticamente en los pesos fp16 del modelo base, de modo que se distribuye como un `Qwen3_5ForConditionalGeneration` estándar sin necesidad de infraestructura de adaptadores.

El modelo resuelve un problema concreto: dado un nombre tal y como lo escribe un usuario real (por ejemplo `sachan`, `vaaranasi` o `zomato`), debe seleccionar la entidad de Wikidata correcta entre una lista corta de seis candidatos o abstenerse. No es un sistema de recuperación (recall) sino de desambiguación sobre una shortlist ya construida por un retriever determinista, lo que evita que el modelo invente identificadores QID fuera de las opciones presentadas.

Es relevante porque aborda la resolución de entidades en un contexto multilingüe y con transliteración, un problema poco cubierto por los modelos generalistas. Cubre cuatro idiomas índicos (hindi, tamil, bengalí y maratí) con una licencia Apache 2.0 y un tamaño de 2.274 millones de parámetros que permite ejecución en portátiles con Apple Silicon mediante `mlx_lm` en unos cinco segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adaptador LoRA fusionado |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | hi (hindi), ta (tamil), bn (bengalí), mr (maratí) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16), compatible con MLX y transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de 2.274 millones de parámetros. Sobre esa base se entrenó un adaptador LoRA en formato PEFT que posteriormente se fusionó aritméticamente en los pesos fp16 del modelo base. El resultado es un checkpoint que se carga como un modelo causal estándar, sin necesidad de gestionar adaptadores en tiempo de inferencia, tanto en `mlx_lm` como en `transformers`.

El entrenamiento se realizó sobre el dataset `theundisputedgoat/naam-indic-entity-resolution`, orientado a resolución de entidades en nombres indios romanizados con transliteración. El modelo se entrena para responder con el número de opción de una shortlist de seis candidatos (distractores del retriever más la entidad correcta). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Una innovación destacable es el requisito de desactivar el modo de razonamiento (`enable_thinking=False`): con el modo thinking activado y un presupuesto de 8 tokens, el modelo escribe un plan numerado y el primer elemento se interpreta erróneamente como respuesta, degradando la precisión de 0,7976 a 0,1935.

## Capacidades

- Reranking de entidades: selecciona la entidad de Wikidata correcta entre una shortlist de seis candidatos a partir de un nombre romanizado.
- Manejo de transliteración y errores tipográficos: resuelve variantes como `vaaranasi` o `swigy` que no aparecen literalmente en el entrenamiento.
- Respuesta restringida a un número de opción (1..N), lo que evita la invención de QID fuera de la shortlist.
- Capacidades multilingües limitadas a hindi, tamil, bengalí y maratí.
- No soporta tool calling ni function calling de forma documentada.
- No soporta razonamiento multi-paso ni modo agente; de hecho, el modo thinking debe desactivarse explícitamente.
- No dispone de capacidades de visión ni audio.
- No implementa abstención: siempre devuelve una opción, por lo que la abstención debe gestionarse externamente (cualquier respuesta fuera de `1..N` se trata como abstención).

## Casos de uso

- Desambiguación de nombres en bases de datos de clientes: dado un nombre romanizado introducido por un usuario y una shortlist de entidades candidatas generada por un retriever, el modelo selecciona la entidad correcta para normalizar registros duplicados o mal escritos.
- Enriquecimiento de entidades en pipelines de datos: integrado tras un retriever determinista (recall@10 = 0,902), el modelo actúa como segunda etapa de reranking para mejorar la precisión final en la vinculación con Wikidata.
- Búsqueda en catálogos de lugares y organizaciones: para consultas como `vaaranasi` o `swigy`, el modelo elige entre candidatos como Varanasi, Varanasi district o Swiggy, resolviendo ambigüedades entre entidades de distinto tipo (ciudades, distritos, películas).
- Normalización de nombres en aplicaciones de atención al cliente: cuando un usuario escribe el nombre de una empresa o servicio con errores de transliteración, el modelo rerankea las opciones del catálogo interno para identificar la entidad correcta.
- Procesamiento de formularios y registros históricos: para digitalizar y vincular nombres propios romanizados de personas, lugares u organizaciones con identificadores canónicos en bases de conocimiento.
- Evaluación de calidad de retrievers: el modelo sirve como componente de reranking medible sobre holdouts sellados, permitiendo comparar la calidad de distintas estrategias de recuperación con una métrica de precisión reproducible.
- Despliegue en entornos con recursos limitados: gracias a sus 2.274 millones de parámetros y su ejecución en unos cinco segundos en portátiles Apple Silicon, puede integrarse en herramientas de escritorio o procesos batch sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión en holdout sellado (thinking off) | 0,7976 |
| Precisión en holdout sellado (thinking on, 8 tokens) | 0,1935 |
| Recall@10 del retriever determinista (no del modelo) | 0,902 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son la precisión sobre el holdout del desafío y el recall del retriever asociado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4,5 GB para los pesos, más overhead de activaciones y KV cache (el repositorio ocupa 4,6 GB).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM, como T4, RTX 3060, RTX 4060 o superiores; también A100 y H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM (RTX 3060/4060/4070, entre otras).
- Ejecución en CPU y Apple Silicon: soportada mediante `mlx_lm` en portátiles M-series (unos 5 segundos por inferencia tras cachear los pesos) y mediante `transformers` en CPU.
- Opciones de despliegue: `mlx_lm` (macOS), `transformers` con `AutoModelForCausalLM` (Linux, CUDA o CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 5 segundos por consulta en portátil M-series en fp16; no se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naam-rerank | 2.274 M | no disponible | Reranking de entidades indic | Apache 2.0 | Hugging Face, Kaggle |
| Qwen3.5-2B (base) | 2.274 M | no disponible | Generación de texto general | no disponible en la información | Hugging Face |
| Modelos de entity linking generalistas | no disponible | no disponible | Vinculación de entidades | variable | no disponible |

No se dispone de información sobre modelos comparables específicos de reranking de entidades para nombres indios romanizados. La comparación más directa es con el modelo base Qwen3.5-2B, del que naam-rerank hereda arquitectura y tamaño pero al que añade la especialización mediante LoRA fusionado.

## Limitaciones y advertencias

- El modelo no se abstiene nunca: siempre devuelve una opción, incluso cuando la entidad correcta no está en la shortlist (por ejemplo, `sarnath` devuelve una opción incorrecta en lugar de abstenerse). La abstención debe implementarse externamente tratando cualquier respuesta fuera de `1..N` como fallo.
- No es un sistema de recuperación: no debe usarse como entity linker autónomo sobre un vocabulario de 16.000 entidades; el recall es responsabilidad del retriever determinista.
- El modo thinking debe permanecer desactivado (`enable_thinking=False`); de lo contrario, la precisión cae de 0,7976 a 0,1935 con presupuestos de generación cortos.
- Cualquier respuesta que no sea un entero en el rango `1..N` se considera inutilizable y debe puntuarse como fallo.
- Se observó no determinismo numérico entre backends en fp16: una misma consulta sin respuesta correcta produjo opciones distintas en MLX y en transformers (opción 1 frente a opción 4). Las filas con opción correcta coincidieron en ambos entornos.
- Idiomas limitados a hindi, tamil, bengalí y maratí; no se documenta soporte para otras lenguas índicas ni para inglés.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación fuera del dominio de la shortlist ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- El modelo está especializado en una tarea muy concreta; su uso fuera del reranking de entidades indic no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theundisputedgoat/naam-rerank
- Dataset: https://huggingface.co/datasets/theundisputedgoat/naam-indic-entity-resolution
- Repositorio de código: https://github.com/apexxx01/naam
- Script de ejemplo: https://github.com/apexxx01/naam/blob/main/examples/rerank_one.py
- Modelo en Kaggle: https://www.kaggle.com/models/apex001/naam-rerank
- Notebook de demostración: https://www.kaggle.com/code/apex001/naam-rerank-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
