# rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit

## Resumen

kai-decider-27b-qwen3.8 MLX 4-bit es una conversion cuantizada a 4 bits del modelo de decision kroonen-ai/kai-decider-27b-qwen3.8, preparada por rob-x-ai para su ejecucion en Apple Silicon mediante la libreria MLX. No es un modelo generativo de proposito general: es un modelo de decision que recibe un estado y un conjunto de preguntas tipadas (choice, noul y score) y devuelve una probabilidad para cada opcion, leida de la distribucion del siguiente token sobre las etiquetas de las opciones. El modelo base deriva de la familia Qwen 3.5 (tag qwen3_5) y cuenta con 26.895.993.856 parametros totales.

La relevancia de esta publicacion es practica: permite ejecutar localmente en hardware Apple un modelo de casi 27.000 millones de parametros con un peso de 15,1 GB, gracias a la cuantizacion afina de 4 bits con grupo de tamano 64 generada con mlx-lm en el commit 3c5fda5. El autor verifico el resultado frente al modelo bf16 original en transformers usando el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000), no en Apple Silicon, con una concordancia total en la opcion superior en OpenDecisions y JevBench (40 preguntas cada uno) y del 89,5 % en 200 preguntas de Typed Decisions.

La licencia es muse-spark-open, una licencia propia del autor que no es de codigo abierto estandar y que debe revisarse antes de cualquier uso comercial. El modelo solo declara soporte de ingles y esta orientado a la clasificacion de decisiones, no a la generacion libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tag qwen3_5), adaptado como modelo de decision |
| Parametros totales | 26.895.993.856 (26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina (affine), grupo de tamano 64; existe tambien version MLX 8 bits y GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | MLX safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen 3.5 reconvertido en modelo de decision. En lugar de generar texto libre, lee un estado estructurado y preguntas tipadas de tres clases: choice (probabilidad por criterio), noul (probabilidad de verdadero) y score (probabilidad por nivel mas valor esperado). Las respuestas se extraen de los logits del token anterior a cada marca, restringidos a los identificadores de token de las etiquetas de cada opcion, y se calibran con temperaturas por tipo definidas en decision.json (choice 1.01, noul 1.25, score 0.969). El flujo de inferencia combina mlx-lm para el forward pass con el codigo de decision de transformers (version >= 5.26), que construye los prompts a partir de decision.json y decision_template.jinja.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) remiten a la model card del modelo base kroonen-ai/kai-decider-27b-qwen3.8 y no se detallan en esta ficha. La model card si documenta un control exhaustivo de contaminacion: antes del entrenamiento, cada fila se comparo contra todos los elementos de los benchmarks publicos (Typed Decisions, OpenDecisions, JevBench en sus niveles publicos, DecisionPivot, BEV y toda la suite Decision Index 0.3, incluidos benchmarks retirados) mediante hash exacto, MinHash de near-duplicates con 5-gramas de caracteres y umbral 0,7, y coincidencia de cualquier secuencia de 13 palabras. Se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets publicos (ARC, Aegis 2.0, entre otros) de los que se construyen esos benchmarks.

## Capacidades

- Decision tipada: responde preguntas choice devolviendo una probabilidad por criterio, preguntas noul devolviendo la probabilidad de verdadero y preguntas score devolviendo probabilidad por nivel y valor esperado.
- Entrada de estado estructurado: acepta objetos de estado (por ejemplo, JSON con datos de facturas, incidencias o registros) y construye los prompts automaticamente.
- Calibracion por tipo de pregunta mediante temperaturas especificas en decision.json.
- Clasificacion de texto en sentido amplio (pipeline_tag: text-classification).
- No se documentan capacidades de generacion libre de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.
- Soporte multilingue limitado al ingles.
- No se menciona modo thinking ni etiquetas think.

## Casos de uso

- Triaje de facturas y cuentas por cobrar: dado un estado con proveedor, importe, estado de pago y fecha de vencimiento, el modelo devuelve la probabilidad de que la factura este pagada, vencida o en borrador, si conviene alertar a finanzas y un nivel de urgencia con valor esperado. Es el ejemplo canonico de la model card y encaja por su formato de preguntas tipadas.
- Enrutado de tickets de soporte: clasificar cada incidencia en categorias mutuamente excluyentes (choice) y estimar la probabilidad de escalado (noul) a partir del estado del ticket, para alimentar un sistema de asignacion automatica.
- Puntuacion de riesgo en pipelines de decision: usar las preguntas score para obtener una distribucion sobre niveles de riesgo y su valor esperado, integrable en un motor de reglas que actue por encima de un umbral.
- Moderacion y clasificacion binaria: emplear noul para obtener la probabilidad de que un contenido cumpla una politica, aprovechando que la salida es una probabilidad calibrada y no un texto a parsear.
- Ejecucion local en Mac para prototipado: con 15,1 GB de pesos en 4 bits, permite probar un modelo de 27.000 millones de parametros en un portatil o equipo de sobremesa Apple Silicon sin depender de la nube.
- Evaluacion y comparacion de modelos de decision: al mantener concordancia alta con el modelo bf16, sirve para reproducir experimentos de decision en local con un coste de memoria reducido.
- Automatizacion documental estructurada: dado un estado extraido de un documento (contrato, reclamacion, pedido), responder preguntas tipadas sobre su clasificacion y prioridad antes de derivarlo a un humano.

## Benchmarks y rendimiento

Los datos disponibles comparan la version 4-bit MLX con el modelo bf16 original en transformers, con las mismas preguntas.

| Benchmark | Preguntas | Concordancia en opcion superior | Brecha media de probabilidad | Precision 4-bit vs bf16 |
|---|---|---|---|---|
| OpenDecisions | 40 | 100 % | 0,001 | no disponible |
| JevBench | 40 | 100 % | 0,004 | no disponible |
| Typed Decisions | 200 | 89,5 % | 0,083 (maxima 0,57) | 0,655 vs 0,670 |

El modelo base bf16 obtiene una puntuacion de decision de 84,68 en el conjunto de test reservado, frente a 76,69 de su modelo base. La model card remite a la del modelo base para los resultados por familia, los benchmarks publicos y los limites. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 15,1 GB solo para los pesos en 4 bits; anadir margen para el tokenizador, la cache y el codigo de decision de transformers, por lo que se recomienda disponer de 18-20 GB o mas.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (por ejemplo, equipos con 24 GB o 32 GB o mas); el autor probo la conversion en una RTX PRO 6000 con el backend CUDA de MLX, no en Apple Silicon.
- Cabe en GPU de consumo con 24 GB o mas de VRAM si se usa MLX con backend CUDA; no se documenta soporte en GPUs de 8-16 GB.
- Despliegue: mlx-lm (commit 3c5fda5) mas transformers >= 5.26 y torch; no hay servidor MLX que atienda peticiones de decision, por lo que el forward pass se ejecuta a mano segun el codigo de la model card.
- Alternativas de despliegue para otros entornos: la version GGUF (rob-x-ai/kai-decider-27b-qwen3.8-GGUF) para Ollama y llama.cpp, y la version MLX 8 bits.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kai-decider-27b-qwen3.8 MLX 4-bit (este) | 26,9 mil millones | no disponible | MLX safetensors 4 bits | muse-spark-open | Conversion local para Apple Silicon, 15,1 GB |
| kai-decider-27b-qwen3.8 (bf16) | 26,9 mil millones | no disponible | safetensors bf16 | muse-spark-open | Modelo original, puntuacion de decision 84,68 |
| kai-decider-27b-qwen3.8 MLX 8-bit | 26,9 mil millones | no disponible | MLX safetensors 8 bits | muse-spark-open | Mayor fidelidad, mayor peso |
| kai-decider-27b-qwen3.8 GGUF | 26,9 mil millones | no disponible | GGUF | muse-spark-open | Para Ollama y llama.cpp |

No se dispone de informacion sobre modelos de decision comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia muse-spark-open: es una licencia propia del autor, no una licencia de codigo abierto estandar; es imprescindible revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial o redistribucion.
- Solo ingles: no hay soporte declarado de castellano ni de otros idiomas.
- Modelo de decision, no generativo: no debe emplearse para generar texto libre, codigo ni conversacion; su salida son probabilidades sobre etiquetas.
- Dependencia de versiones concretas: requiere mlx-lm en el commit 3c5fda5 y transformers >= 5.26; cambios de version pueden romper el codigo de inferencia.
- No hay servidor MLX para peticiones de decision: la integracion en produccion exige escribir el bucle de forward pass y el procesado de puntuaciones manualmente.
- Fidelidad imperfecta frente al bf16: en Typed Decisions la concordancia baja al 89,5 % y la precision cae de 0,670 a 0,655, con brechas de probabilidad de hasta 0,57; en decisiones sensibles a umbrales esto puede cambiar el resultado.
- Verificacion en CUDA, no en Apple Silicon: el autor no confirma el comportamiento exacto en hardware Apple, que es el objetivo declarado de la conversion.
- Solapamiento de fuentes en entrenamiento: aunque se filtraron coincidencias exactas y near-duplicates, el mix de entrenamiento contiene ejemplos de datasets publicos de los que derivan algunos benchmarks, lo que puede inflar resultados en esas familias.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo derivado de Qwen 3.5, hereda los sesgos de su corpus de entrenamiento, sin cuantificacion publicada en esta ficha.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con estados o preguntas muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8#results
- Version GGUF: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- Version MLX 8 bits: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio de mlx-lm (commit usado): https://github.com/ml-explore/mlx-lm
