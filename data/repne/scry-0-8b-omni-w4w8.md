# repne/scry-0.8b-omni-w4w8

## Resumen

Scry-0.8B-Omni es un checkpoint de la etapa 3 (Stage-3) del proyecto *Scry: Zero-Decode Prefill Control for Multi-Hop Retrieval*, desarrollado por el usuario repne. Se trata de un modelo derivado de Qwen/Qwen3.5-0.8B, afinado para tareas de recuperación de información (retrieval) y reordenación (reranking) en contextos de generación aumentada por recuperación (RAG), con especial énfasis en preguntas que requieren múltiples saltos de razonamiento (multi-hop QA).

El modelo se presenta como un checkpoint "pre-registrado", lo que sugiere que forma parte de una publicación científica con resultados preinscritos, y no como un modelo de propósito general listo para producción. La propuesta técnica central, según el título del trabajo, es el "control de prefill sin decodificación" (zero-decode prefill control), una aproximación que aprovecha la fase de prefill del transformer para controlar la recuperación sin generar tokens de forma autorregresiva.

El repositorio ocupa 0,6 GB e incluye pesos del backbone en safetensors, cabezas adicionales en formato PyTorch (`scry_heads.pt`) y un fichero de calibración de identificadores (`id_calibration.json`). La licencia es Apache 2.0. No se dispone de información sobre idiomas soportados, pipeline de uso ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); incluye cabezas adicionales para retrieval/reranking |
| Parametros totales | 0,8B (según el identificador del modelo y el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el sufijo w4w8 sugiere cuantización de pesos a 4 bits y activaciones a 8 bits, pero no se detalla en la información) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone), PyTorch (`.pt` para las cabezas), JSON (calibración) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. Sobre este backbone, el proyecto Scry añade componentes específicos: cabezas adicionales almacenadas en `scry_heads.pt` y un fichero de calibración de identificadores (`id_calibration.json`). La innovación declarada es el "control de prefill sin decodificación" (zero-decode prefill control), una técnica que, según el título del trabajo, permite controlar el proceso de recuperación multi-hop sin necesidad de generar tokens autorregresivamente, aprovechando únicamente la pasada de prefill. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El checkpoint corresponde a la etapa 3 de un pipeline de entrenamiento por etapas. El repositorio incluye hashes SHA-256 para verificar la integridad de los ficheros principales, lo que facilita la reproducibilidad. No se detallan más aspectos del entrenamiento en la información disponible.

## Capacidades

- Recuperación de información (retrieval): el modelo está diseñado para identificar pasajes relevantes en un corpus, según las etiquetas del repositorio.
- Reordenación (reranking): puede reordenar candidatos recuperados previamente, una tarea habitual en pipelines RAG de dos etapas.
- Preguntas multi-hop: orientado a consultas que requieren encadenar varios saltos de razonamiento sobre documentos.
- Integración en RAG: las etiquetas `rag` y `retrieval` indican su uso previsto dentro de pipelines de generación aumentada por recuperación.
- Control de prefill sin decodificación: capacidad técnica distintiva del proyecto, que permite controlar la recuperación sin generar tokens.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la orientación multi-hop sugiere cierto razonamiento encadenado.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Reordenación en pipelines RAG de dos etapas: el modelo puede recibir los candidatos recuperados por un retriever inicial (por ejemplo, BM25 o un bi-encoder) y reordenarlos según su relevancia para la consulta, mejorando la precisión del contexto que se pasa al generador.
- Preguntas multi-hop sobre documentación técnica: en escenarios donde la respuesta exige combinar información de varios documentos, el modelo puede emplearse como componente de recuperación que identifica qué pasajes encadenar.
- Búsqueda semántica en bases de conocimiento internas: gracias a su orientación a retrieval, puede integrarse en sistemas de búsqueda sobre corpus propios, siempre que se valide su rendimiento con datos del dominio.
- Evaluación de la técnica zero-decode prefill control: investigadores pueden reproducir los experimentos del paper usando este checkpoint pre-registrado y los hashes proporcionados para verificar la integridad de los pesos.
- Filtrado de contexto en asistentes documentales: el modelo puede descartar pasajes irrelevantes antes de que lleguen al modelo generador, reduciendo el consumo de contexto y las alucinaciones por ruido.
- Prototipado de sistemas de recuperación de bajo coste: con 0,8B parámetros y licencia Apache 2.0, es adecuado para experimentar en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,8B parámetros, en precisión completa (fp16) se estiman aproximadamente 1,6 GB solo para pesos; en cuantización de 4 bits, por debajo de 1 GB. El repositorio ocupa 0,6 GB, lo que sugiere pesos ya cuantizados o comprimidos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede alojar el modelo con holgura; también es viable en GPUs de datacenter (A100, H100) para despliegues por lotes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con al menos 4 GB de VRAM.
- Opciones de despliegue: no se especifican en la información; al ser un modelo con cabezas personalizadas y ficheros `.pt`, es probable que requiera el código del repositorio `repne/scry-paper` en lugar de frameworks estándar como vLLM u Ollama, pero esto no está confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scry-0.8B-Omni | 0,8B | No disponible | Retrieval / reranking multi-hop | Apache 2.0 | Hugging Face (repo propio) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Generación general | No disponible en la información | Hugging Face |
| BGE-reranker-base | ~0,3B | No disponible | Reranking | MIT (habitual) | Hugging Face |
| Alternativas de reranking de 0,5-1B | No disponible | No disponible | Reranking | Variable | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada; los modelos citados son referencias genéricas de la categoría y sus datos no proceden de la búsqueda.

## Limitaciones y advertencias

- Checkpoint de investigación: se trata de un checkpoint "pre-registrado" de la etapa 3 de un paper, no de un modelo final validado para producción.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan evaluar su calidad frente a alternativas.
- Idiomas no especificados: se desconoce si el modelo funciona correctamente en castellano u otros idiomas distintos del inglés.
- Formato no estándar: la presencia de cabezas en `.pt` y un fichero de calibración sugiere que la inferencia requiere código específico del proyecto, lo que complica su integración con herramientas estándar.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en tareas de retrieval, el riesgo se traslada a la selección de pasajes irrelevantes.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de Qwen3.5-0.8B hereda los del modelo base, que no se detallan.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de investigación conviene verificar los términos del paper y del modelo base.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/repne/scry-0.8b-omni-w4w8
- Código y paper: https://github.com/repne/scry-paper
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
