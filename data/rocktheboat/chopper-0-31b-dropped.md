# RockTheBoat/chopper-0.31B-dropped

## Resumen

Chopper 0.31B (variante "dropped") es un modelo reranker y de compresión de contexto de 0,31 mil millones de parámetros, desarrollado por el usuario RockTheBoat como reproducción independiente del modelo Chopper de wiiiktor. Está construido sobre el encoder jhu-clsp/mmBERT-base y se distribuye con la librería `chopper-rag`, orientada a pipelines de generación aumentada por recuperación (RAG) donde se necesita reordenar y comprimir pasajes antes de pasarlos al modelo generador.

La particularidad de esta variante es que se ha reentrenado eliminando todas las filas de entrenamiento marcadas por una auditoría de solapamiento entre entrenamiento y evaluación, centrada en el conjunto WikipediaRerankingMultilingual. El objetivo es estudiar cómo afecta la contaminación de datos a las métricas de evaluación de rerankers, por lo que el modelo tiene interés metodológico además de práctico.

El repositorio ocupa 0,6 GB en formato safetensors, no registra descargas ni likes en el momento de la consulta y no declara licencia ni idiomas soportados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer derivado de jhu-clsp/mmBERT-base (reranker) |
| Parametros totales | 0,31B (aproximadamente 310 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base mmBERT es multilingue, pero la model card no lo declara para esta variante) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria de carga | chopper-rag (`variant="base"`) |
| Dataset de entrenamiento | wiiiktor/chopper_demo (filtrado por auditoría) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer multilingue, y se especializa como reranker con capacidad de compresión de contexto. La librería `chopper-rag` expone una clase `Chopper` con la que se carga el modelo mediante `from_pretrained` indicando el repositorio y la variante `base`.

El entrenamiento se realizó en tres etapas con un batch global de cuatro ejemplos. La etapa final procesó 51.090 ejemplos. Antes del entrenamiento se aplicó una auditoría de contaminación (repositorio `exploratory_contamination_check`) que eliminó todas las filas marcadas por solapamiento con el conjunto de evaluación WikipediaRerankingMultilingual. La model card advierte que la cobertura de la auditoría sobre otras tareas es parcial y que puede quedar solapamiento no detectado. Los detalles de revisión de código fuente, ajustes de filtrado y sumas de comprobación se recogen en el archivo `manifest.json` del repositorio.

## Capacidades

- Reranking de pasajes recuperados: ordena documentos candidatos por relevancia respecto a una consulta.
- Compresión de contexto: reduce el contenido de los pasajes antes de pasarlos a un modelo generador, lo que disminuye el consumo de tokens en pipelines RAG.
- Procesamiento multilingue heredado del encoder base mmBERT (no confirmado explícitamente en la model card de esta variante).
- Integración con la librería `chopper-rag` para carga directa en Python.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido; el modelo es un encoder especializado en reranking.

## Casos de uso

- Reranking en pipelines RAG: tras la recuperación inicial de documentos con un retriever vectorial o BM25, el modelo reordena los candidatos por relevancia antes de construir el prompt final, mejorando la precisión de la respuesta generada.
- Compresión de contexto para reducir costes: el modelo recorta pasajes largos y elimina fragmentos irrelevantes, de modo que el modelo generador recibe menos tokens y la factura de inferencia baja.
- Búsqueda documental empresarial: en un buscador interno sobre manuales o políticas, el reranker prioriza los fragmentos que realmente responden a la consulta del empleado.
- Evaluación de sistemas de recuperación: sirve como componente de referencia en experimentos que miden el impacto del reranking sobre métricas como nDCG o MRR.
- Estudio de contaminación de datos: al ser una reproducción con filas auditadas eliminadas, permite comparar métricas frente al Chopper original y cuantificar el efecto del solapamiento entrenamiento-evaluación.
- Filtrado previo en asistentes de soporte técnico: selecciona los pasajes de documentación más relevantes para cada consulta antes de que el LLM redacte la respuesta, reduciendo alucinaciones por contexto irrelevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación ni comparaciones numéricas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6-0,7 GB en fp32 (310M parámetros), aproximadamente 0,35 GB en fp16/bf16 y menos de 0,2 GB en cuantización de 4 bits. Los pesos del repositorio ocupan 0,6 GB en safetensors.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe con holgura en RTX 3060, RTX 4060, RTX 4090 y también en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: la vía documentada es la librería `chopper-rag` en Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un encoder reranker y no de un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RockTheBoat/chopper-0.31B-dropped | 0,31B | No disponible | No disponible | Hugging Face (0 descargas) | Reproducción con filas auditadas eliminadas |
| wiiiktor/chopper-0.31B | 0,31B | No disponible | No disponible | Hugging Face | Modelo original del que deriva esta reproducción |
| jhu-clsp/mmBERT-base | No disponible | No disponible | No disponible | Hugging Face | Encoder base multilingue sobre el que se finetunea |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa entre estas alternativas.

## Limitaciones y advertencias

- La auditoría de contaminación solo cubre de forma completa WikipediaRerankingMultilingual; puede persistir solapamiento no detectado en otras tareas, lo que afecta a la validez de las métricas de evaluación.
- La licencia no está declarada en los metadatos de Hugging Face, por lo que no se puede confirmar la legalidad de un uso comercial sin consultar al autor o al modelo base.
- Los idiomas soportados no están declarados explícitamente para esta variante; la herencia multilingue de mmBERT es una inferencia razonable pero no confirmada en la model card.
- Al ser un encoder reranker, no genera texto: no debe usarse como modelo conversacional ni para tareas generativas.
- El modelo no registra descargas ni likes, lo que indica que no ha sido validado por la comunidad; conviene evaluarlo en el caso de uso concreto antes de llevarlo a producción.
- La longitud de contexto no está documentada, lo que dificulta dimensionar los pasajes que se le pueden pasar.
- La model card no incluye información sobre sesgos, tasas de alucinación ni comportamiento en dominios especializados.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/chopper-0.31B-dropped
- Modelo original Chopper: https://huggingface.co/wiiiktor/chopper-0.31B
- Auditoría de contaminación: https://github.com/adamo1139/exploratory_contamination_check
- Receta de entrenamiento: https://github.com/adamo1139/chopper_demo_reproduction/blob/ddp-training/chains/DDP.md
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset: https://huggingface.co/datasets/wiiiktor/chopper_demo
