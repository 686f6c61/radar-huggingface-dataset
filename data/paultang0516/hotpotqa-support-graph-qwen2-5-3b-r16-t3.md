# paultang0516/hotpotqa-support-graph-qwen2.5-3b-r16-t3

## Resumen

Este repositorio contiene una coleccion de checkpoints del actor (politica) obtenidos al aplicar aprendizaje por refuerzo con Qwen2.5-3B-Instruct como modelo base, dentro de un experimento de QA con busqueda (Search-R1) sobre el conjunto de datos HotpotQA. El autor, paultang0516, entrenó en el cluster NCSA Delta y publica cuatro instantaneas de entrenamiento (pasos 50, 100, 125 y 150), cada una con sus pesos del actor y su tokenizer.

El modelo no es un modelo base nuevo ni un asistente generalista: es un artefacto de investigacion que refleja el estado de la politica en distintos momentos del entrenamiento por refuerzo. El nombre del repositorio sugiere una variante con "credit" penalizado por grafo de soporte ("support-penalized graph credit"), lo que apunta a una senal de recompensa que penaliza el uso de evidencia no respaldada en el grafo de soporte de HotpotQA.

Es relevante para quienes investigan RL aplicado a agentes con herramientas de busqueda y para reproducir experimentos de Search-R1, pero no esta pensado como modelo de produccion. El tamano del repo (54,4 GB) se explica por contener cuatro checkpoints completos del modelo de 3B parametros en precision alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" con license_name qwen-research) |
| Formato de pesos | safetensors (con tokenizer en cada subcarpeta de checkpoint) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un transformer decoder-only con atencion causal estandar. Sobre esa base, el autor aplico un bucle de aprendizaje por refuerzo tipo Search-R1 para tareas de question answering con busqueda: en cada paso el actor genera rollouts que incluyen llamadas a un buscador, y la recompensa se calcula sobre la respuesta final con una penalizacion ligada al grafo de soporte de HotpotQA.

Los detalles concretos del entrenamiento que si aparecen en la model card son: 128 preguntas por lote y 16 rollouts por pregunta, ejecutado en el cluster NCSA Delta. El repositorio publica los pasos 50, 100, 125 y 150, lo que permite trazar la evolucion de la politica. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de HotpotQA, ni si hubo etapas de SFT, DPO o RLHF adicionales. Tampoco se describe la innovacion "support-penalized graph credit" mas alla de lo que sugiere el titulo del repositorio.

## Capacidades

- Generacion de texto y razonamiento multi-paso en el contexto de QA con busqueda.
- Uso de herramientas de busqueda (search tool calling) como parte del bucle de razonamiento, segun el paradigma Search-R1.
- Respuesta a preguntas de tipo multi-hop (HotpotQA), encadenando evidencia de varias fuentes.
- Capacidades heredadas de Qwen2.5-3B-Instruct: generacion de texto, codigo y matematicas basicas, no verificadas en estos checkpoints.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion en RL para agentes con busqueda: reproducir o comparar la evolucion de la politica entre los pasos 50, 100, 125 y 150 para estudiar como cambia el comportamiento de busqueda con el entrenamiento.
- Analisis de recompensas con penalizacion de evidencia: evaluar si la senal de "support-penalized graph credit" reduce respuestas no respaldadas por el grafo de HotpotQA en comparacion con el modelo base.
- Baseline para experimentos de QA multi-hop: usar los checkpoints como referencia frente a variantes propias de Search-R1 sobre el mismo dataset.
- Estudio de estabilidad del entrenamiento: comparar checkpoints intermedios para detectar colapso de politica, sobreajuste o degradacion del uso de herramientas.
- Docencia y divulgacion: ilustrar como se publican artefactos intermedios de RL y como cargarlos con `subfolder` en transformers.
- Auditoria de metodologia: inspeccionar los pesos y el tokenizer de cada paso para verificar consistencia entre checkpoints y el modelo base declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 6-7 GB para los pesos de un checkpoint de 3B, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB (estimaciones para el tamano de 3B, no verificadas para estos checkpoints).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluacion por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 de un solo checkpoint.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en fp16.
- Opciones de despliegue: transformers (carga por `subfolder`), vLLM y TGI si se exporta el checkpoint; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paultang0516/hotpotqa-support-graph-qwen2.5-3b-r16-t3 | 3B | no disponible | RL para QA con busqueda (checkpoints intermedios) | qwen-research | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3B | no disponible en esta ficha | Modelo instructivo generalista | qwen-research | Hugging Face, ampliamente usado |
| Search-R1 (referencia) | variable | no disponible | RL para agentes con busqueda | segun implementacion | Repositorio de investigacion |

La comparacion directa con otros checkpoints de Search-R1 no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-3B-Instruct es la referencia natural para medir el efecto del entrenamiento por refuerzo.

## Limitaciones y advertencias

- No es un modelo de produccion: son checkpoints intermedios de un experimento de investigacion, sin evaluacion publicada.
- Licencia qwen-research: restringe el uso comercial; conviene revisar el archivo LICENSE del repositorio antes de cualquier uso.
- Sesgos: no documentados en la model card; hereda los del modelo base Qwen2.5-3B-Instruct.
- Riesgo de alucinacion: presente, especialmente si el bucle de busqueda no se reproduce fielmente al entorno de entrenamiento.
- Dependencia del entorno: el comportamiento esperado asume un buscador y un formato de interaccion concretos (Search-R1); fuera de ese entorno el rendimiento puede degradarse.
- Idiomas y contexto: no confirmados en la informacion disponible.
- Repositorio grande (54,4 GB) por contener cuatro checkpoints; descargar solo la subcarpeta necesaria.
- Cero descargas y cero likes: sin validacion comunitaria ni reportes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/paultang0516/hotpotqa-support-graph-qwen2.5-3b-r16-t3
- Checkpoint paso 50: https://huggingface.co/paultang0516/hotpotqa-support-graph-qwen2.5-3b-r16-t3/tree/main/global_step_50
- Checkpoint paso 100: https://huggingface.co/paultang0516/hotpotqa-support-graph-qwen2.5-3b-r16-t3/tree/main/global_step_100
- Checkpoint paso 125: https://huggingface.co/paultang0516/hotpotqa-support-graph-qwen2.5-3b-r16-t3/tree/main/global_step_125
- Checkpoint paso 150: https://huggingface.co/paultang0516/hotpotqa-support-graph-qwen2.5-3b-r16-t3/tree/main/global_step_150
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset HotpotQA: https://hotpotqa.github.io/
- Search-R1 (paper y repositorio de referencia): no disponible en la informacion proporcionada.
