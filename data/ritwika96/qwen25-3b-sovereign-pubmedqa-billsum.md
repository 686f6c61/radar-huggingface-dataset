# ritwika96/qwen25-3b-sovereign-pubmedqa-billsum

## Resumen

El modelo `ritwika96/qwen25-3b-sovereign-pubmedqa-billsum` es un adaptador PEFT de tipo LoRA publicado por el usuario ritwika96 sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación (0,1 GB en el repositorio) que se cargan junto al modelo base para dotarlo de capacidades específicas en dos tareas: respuesta a preguntas biomédicas (PubMedQA) y resumen de documentos legislativos (BillSum). El adaptador se entrenó con la técnica QLoRA en una GPU NVIDIA A10G.

El interés del artefacto reside en su enfoque multitarea sobre un mismo adaptador: combina un corpus científico-médico con otro de tipo administrativo-legal, lo que lo convierte en un experimento de ajuste conjunto de dominios muy dispares sobre un modelo pequeño (3B parámetros). Los resultados declarados por el autor son modestos pero verificables a través de los artefactos de benchmark publicados en un dataset aparte: exactitud de 0,76 en PubMedQA y ROUGE-L de 0,4398 en BillSum.

Es relevante ahora como ejemplo de adaptación ligera y económica (QLoRA sobre una sola A10G) para dominios verticales, y como caso de estudio de las limitaciones de los adaptadores multitarea de bajo rango. No debe confundirse con un modelo instructivo generalista: sin el modelo base Qwen2.5-3B-Instruct cargado, el adaptador no es funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (modelo base); el adaptador LoRA no declara su recuento en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Entrenamiento en bf16 con QLoRA; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |
| Rango LoRA / alpha | r=16 / alpha=32 |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tamano del repositorio | 0,1 GB |
| Hardware de entrenamiento | NVIDIA A10G (a10g-small) |
| Metodo ganador | lora_bf16 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. Sobre él se aplica un ajuste LoRA de rango 16 y alpha 32, entrenado con QLoRA (cuantizacion del modelo base durante el entrenamiento) en una única GPU A10G. El repositorio solo contiene los pesos del adaptador en safetensors, no los pesos completos del modelo.

El entrenamiento es multitarea y usa datos reales: 600 ejemplos de la partición de `qiaojin/PubMedQA` y 300 ejemplos de `FiscalNote/billsum`. No se especifica el número total de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO; tampoco se detalla la estrategia de mezcla de las dos tareas ni el número de épocas. El autor declara `lora_bf16` como método ganador, lo que sugiere una comparación previa entre configuraciones de entrenamiento, aunque los detalles de esa búsqueda no están en la información disponible.

## Capacidades

- Respuesta a preguntas biomédicas de opción múltiple (PubMedQA): clasificación de la respuesta a partir de contexto científico.
- Resumen abstractivo de documentos legislativos (BillSum): generación de resúmenes de proyectos de ley.
- Anclaje a la fuente (source grounding) en tareas de resumen, con una métrica declarada de 0,8845.
- Generación de texto general heredada del modelo base Qwen2.5-3B-Instruct.
- Soporte de tool calling y function calling: no confirmado para el adaptador (depende del modelo base, no verificado en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Triaje de preguntas clínicas: el adaptador puede clasificar preguntas de opción múltiple sobre literatura biomédica, útil como primer filtro en herramientas de apoyo a la decisión clínica que necesiten descartar respuestas plausibles antes de la revisión humana.
- Resumen de normativa para equipos legales: con BillSum, el adaptador genera resúmenes de proyectos de ley que pueden servir como borrador para revisión por parte de analistas políticos o jurídicos.
- Extracción de evidencia en revisión sistemática: dado un contexto de PubMedQA, el adaptador puede señalar la respuesta respaldada por el texto, lo que acelera la criba inicial de abstracts en revisiones de literatura.
- Prototipado de asistentes verticales de bajo coste: al ser un adaptador de 0,1 GB sobre un modelo de 3B, permite desplegar un asistente especializado en una sola GPU de consumo, útil para pruebas de concepto internas.
- Generación de resúmenes legislativos para portales de transparencia: el adaptador puede producir resúmenes cortos de textos normativos que después se revisan y publican.
- Investigación sobre ajuste multitarea: sirve como referencia reproducible (artefactos de benchmark publicados) para estudiar cómo interactúan dominios dispares en un mismo adaptador LoRA de rango 16.
- Filtrado de preguntas en foros médicos: el adaptador puede clasificar la intención y la respuesta esperada de preguntas de usuarios antes de derivarlas a un especialista.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| PubMedQA | Exactitud | 0,7600 |
| PubMedQA | Macro-F1 | 0,5313 |
| BillSum | ROUGE-L | 0,4398 |
| BillSum | Source grounding | 0,8845 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Los artefactos de benchmark están en el dataset `ritwika96/sovereign-ai-benchmark-results`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el modelo base de 3B en bf16 requiere en torno a 6-7 GB, y en cuantización de 4 bits alrededor de 2-3 GB, aunque estas cifras no las declara el autor.
- GPU recomendadas: el adaptador se entrenó en una NVIDIA A10G; para inferencia, cualquier GPU con suficiente VRAM para el modelo base de 3B.
- GPU de consumo: sí cabe en GPUs consumer con al menos 8 GB de VRAM para el modelo base en bf16, o menos si se cuantiza, aunque no está confirmado por el autor.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con la librería `peft`; opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-3b-sovereign-pubmedqa-billsum | 3B (base) + adaptador LoRA | No disponible | Adaptador multitarea | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible | Modelo instructivo completo | No disponible | Hugging Face |
| Adaptadores LoRA especializados en PubMedQA | No disponible | No disponible | Adaptador de una sola tarea | No disponible | No disponible |

La comparación con alternativas concretas no está disponible en la información proporcionada; solo se puede contrastar con el propio modelo base.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin Qwen2.5-3B-Instruct no funciona.
- El tamaño del dataset de entrenamiento es muy reducido (600 + 300 ejemplos), lo que limita la generalización y favorece el sobreajuste a los dominios concretos.
- El Macro-F1 de PubMedQA (0,5313) es notablemente inferior a la exactitud (0,7600), lo que indica desequilibrio entre clases y posible sesgo hacia la clase mayoritaria.
- Riesgo de alucinación en generación de resúmenes legislativos: el anclaje a la fuente es una métrica declarada, pero no sustituye la verificación humana.
- Licencia no declarada: no se puede confirmar el uso comercial.
- Idiomas no declarados: no se puede garantizar el comportamiento multilingüe.
- Cero descargas y cero likes en el momento de la consulta: no hay validación externa de la comunidad.
- No se detallan sesgos conocidos, limitaciones de contexto ni restricciones de producción más allá de las derivadas del tamaño del dataset y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ritwika96/qwen25-3b-sovereign-pubmedqa-billsum
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de benchmarks: https://huggingface.co/datasets/ritwika96/sovereign-ai-benchmark-results
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Dataset BillSum: https://huggingface.co/datasets/FiscalNote/billsum
