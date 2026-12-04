# Windmi1l/geoagenticrag-jev

## Resumen

JEV (query-tree decision component) es un ajuste fino de Qwen3.5-0.8B desarrollado por el usuario Windmi1l para QTroute, un sistema de generación aumentada por recuperación (RAG) de carácter geoespacial. El modelo actúa como el componente de decisión del árbol de consultas: recibe una pregunta geográfica y decide la planificación de la consulta y las decisiones intermedias necesarias para resolverla dentro del pipeline de QTroute. No es un modelo autónomo de propósito general, sino una pieza de un sistema mayor.

Con aproximadamente 853 millones de parámetros (852.985.920 según los pesos en safetensors) y un repositorio de 3,4 GB, el modelo deriva del Qwen3.5-0.8B. Su entrenamiento se realizó con GRPO de parámetros completos durante 750 pasos de optimizador y destilación desde LongCat-2.5-Preview sobre 2.835 filas de entrenamiento, con una comparación en conjunto reservado de 557 filas sin solapamiento de preguntas.

La relevancia del modelo es acotada y específica: sirve como demostración de ajuste fino de un modelo pequeño para toma de decisiones dentro de un agente RAG geoespacial. Las métricas reportadas miden similitud con el profesor de destilación, no precisión de respuesta en benchmarks, lo que conviene tener presente al evaluarlo. La licencia Apache 2.0 facilita su reutilización, pero el modelo no incluye checkpoints de entrenamiento ni datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer de aproximadamente 0,8 mil millones de parámetros. No se documentan en la información disponible detalles sobre la arquitectura interna (número de capas, dimensión oculta, tipo de atención) ni sobre la longitud de contexto nativa. El ajuste se realizó con GRPO (Group Relative Policy Optimization) de parámetros completos durante 750 pasos de optimizador, una técnica de aprendizaje por refuerzo que optimiza directamente una recompensa en lugar de ajustar sobre pares supervisados.

El entrenamiento combinó destilación desde LongCat-2.5-Preview sobre 2.835 filas de datos. El conjunto de comparación reservado contiene 557 filas sin solapamiento de preguntas con el entrenamiento. Es importante subrayar que los valores reportados en el conjunto reservado miden similitud con la destilación del profesor, no precisión de respuesta frente a benchmarks estándar. No se especifica la composición del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto orientada a la planificación de consultas geográficas y toma de decisiones dentro del pipeline QTroute.
- Decisión sobre el árbol de consultas (query-tree): selección de pasos y planificación de la consulta para el componente Planner de QTroute.
- Integración con herramientas de dataset y recuperación a través de la orquestación de QTroute (el modelo por sí solo no ejecuta estas funciones).
- Soporte de conversación y generación de texto según el pipeline declarado (text-generation, conversational).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes multi-paso, visión, audio o modo de razonamiento explícito: no documentados en la información disponible.

## Casos de uso

- Planificación de consultas geoespaciales en QTroute: el modelo recibe una pregunta como "¿cuántos jardines de infancia hay en el área seleccionada?" y decide los pasos del árbol de consulta que el orquestador debe ejecutar contra los datasets disponibles.
- Enrutamiento de decisiones en un agente RAG: JEV actúa como componente de decisión entre el Planner, las herramientas de dataset y la recuperación, seleccionando la ruta adecuada para cada consulta.
- Preguntas sobre datasets geoespaciales concretos: con el modo `report` y `dataset_id: mapqa`, el modelo participa en la resolución de consultas sobre datos cartográficos y de puntos de interés.
- Prototipado de asistentes de análisis territorial: al integrarse en QTroute, permite construir interfaces de consulta en lenguaje natural sobre capas de datos geográficos sin entrenar un modelo grande.
- Investigación en destilación y RL para modelos pequeños: el modelo sirve como caso de estudio de GRPO de parámetros completos sobre un transformer de 0,8B con destilación desde un profesor mayor.
- Evaluación de pipelines agénticos: útil para medir cómo un modelo pequeño de decisión afecta a la calidad global de un sistema RAG cuando se sustituye o compara con alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los valores del conjunto reservado (557 filas) miden similitud con la destilación del profesor, no precisión de respuesta, y no se proporcionan cifras concretas en la información facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~0,85B parámetros en fp16 requiere aproximadamente 1,7 GB de pesos; en cuantización de 8 bits, en torno a 0,9 GB; en 4 bits, alrededor de 0,5 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede alojar el modelo en fp16 o cuantizado; para producción con concurrencia, A100 o H100 no son necesarias por tamaño, aunque pueden aportar throughput.
- Cabe en GPU consumer: sí, con margen amplio en la mayoría de tarjetas con 6 GB o más de VRAM.
- Opciones de despliegue: la model card solo documenta el uso a través de la API de QTroute (puerto 18080) y la descarga con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI; al no haber variantes GGUF publicadas, llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| geoagenticrag-jev (este) | ~0,85B | no disponible | Apache 2.0 | Hugging Face | Ajuste fino para decisión en QTroute |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que deriva |
| Alternativas de ~1B para agentes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El modelo no es un sistema completo: requiere QTroute para la inferencia de extremo a extremo; los pesos por sí solos no constituyen la aplicación ni un endpoint alojado.
- Las métricas reportadas miden similitud con la destilación del profesor (LongCat-2.5-Preview), no precisión de respuesta; no deben interpretarse como rendimiento en benchmarks.
- No se documentan sesgos conocidos, pero al derivar de un modelo base y entrenarse con datos específicos de geografía, puede heredar sesgos del corpus de entrenamiento y del profesor.
- Riesgo de alucinación: no cuantificado; como modelo de decisión dentro de un pipeline, los errores pueden propagarse a la planificación de consultas.
- Idiomas soportados no documentados; el uso en castellano no está garantizado.
- Longitud de contexto no disponible; consultas con contexto muy largo pueden no estar soportadas.
- No se incluyen checkpoints de entrenamiento ni datasets, lo que limita la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el comportamiento en el dominio propio antes de producción.
- El repositorio tiene 348 descargas y 0 likes, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Windmi1l/geoagenticrag-jev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados al modelo.
