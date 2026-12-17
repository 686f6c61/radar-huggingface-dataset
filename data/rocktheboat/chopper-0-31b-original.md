# RockTheBoat/chopper-0.31B-original

## Resumen

Chopper 0.31B original es una reproducción independiente del modelo Chopper 0.31B, un reranker especializado en compresión de contexto para pipelines de recuperación aumentada por generación (RAG). Lo desarrolla el usuario RockTheBoat sobre el modelo base jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT, y se distribuye a través de la librería `chopper-rag`.

El modelo está orientado a una tarea concreta: reordenar y comprimir pasajes recuperados antes de pasarlos a un LLM generador, reduciendo el ruido y el coste de contexto. Su relevancia radica en que sirve como referencia reproducible para estudiar solapamiento entre datos de entrenamiento y evaluación, en particular sobre el conjunto WikipediaRerankingMultilingual.

La ficha se basa únicamente en la información pública disponible en Hugging Face; varios campos (licencia, idiomas, benchmarks) no están documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (ModernBERT) derivado de jhu-clsp/mmBERT-base |
| Parametros totales | 0.31B (aproximadamente 310 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base mmBERT es multilingüe, pero el autor no lo declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria de carga | chopper-rag |
| Dataset de entrenamiento | wiiiktor/chopper_demo |
| Tamano del repositorio | 0.6 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT, y se ajusta como reranker con la librería `chopper-rag`. No se documenta en la model card el número exacto de capas, dimensión de hidden state ni la longitud máxima de secuencia.

El entrenamiento se realizó en tres etapas con un batch global de cuatro, según la receta publicada en el repositorio `chopper_demo_reproduction`. La etapa final procesó 102.654 ejemplos. El autor indica que se usó el conjunto de entrenamiento completo y que el checkpoint se reentrenó de forma independiente respecto al Chopper 0.31B original. El `manifest.json` del repositorio recoge la revisión de origen, los ajustes de filtrado y las sumas de comprobación. No se especifican detalles sobre RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reranking de pasajes: reordena documentos recuperados según su relevancia para una consulta.
- Compresión de contexto: filtra y reduce pasajes antes de alimentar a un LLM generador en pipelines RAG.
- Integración con la librería `chopper-rag` mediante `Chopper.from_pretrained`.
- Soporte multilingüe potencial heredado del encoder base mmBERT (no confirmado explícitamente por el autor).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Reranking en pipelines RAG: el modelo puntúa y reordena los pasajes recuperados por un retriever (BM25, embeddings) antes de pasarlos al LLM, mejorando la precisión de la respuesta final.
- Compresión de contexto para reducir coste: al filtrar pasajes irrelevantes, disminuye el número de tokens enviados al modelo generador, lo que reduce latencia y coste de inferencia.
- Búsqueda documental empresarial: en un sistema de búsqueda interna, el reranker prioriza los fragmentos más relevantes de manuales o políticas antes de mostrarlos o resumirlos.
- Evaluación de estudios de contaminación: como reproducción controlada, sirve para analizar solapamiento entre entrenamiento y evaluación sobre WikipediaRerankingMultilingual.
- Atención al cliente con base de conocimiento: el reranker selecciona los artículos más pertinentes para cada consulta antes de que un LLM redacte la respuesta.
- Investigación reproducible en recuperación: permite comparar el efecto de distintas recetas de entrenamiento sobre el rendimiento del reranker en tareas multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0.6–1.2 GB en precisión completa (fp32/fp16) para un modelo de 0.31B; menos de 0.5 GB en cuantización de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para volúmenes moderados.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 4–8 GB de VRAM.
- Opciones de despliegue: carga mediante la librería `chopper-rag`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopper 0.31B original (RockTheBoat) | 0.31B | No disponible | Reranker / compresión de contexto | No disponible | Hugging Face |
| Chopper 0.31B (wiiiktor) | 0.31B | No disponible | Reranker / compresión de contexto | No disponible | Hugging Face |
| jhu-clsp/mmBERT-base | ~0.3B | No disponible | Encoder multilingüe base | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numérico entre estos modelos.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que el uso comercial no puede confirmarse sin contactar con el autor.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva.
- El autor advierte que la auditoría de contaminación se centra en WikipediaRerankingMultilingual; la cobertura de otras tareas es parcial y puede quedar solapamiento no detectado.
- Al ser una reproducción independiente, el rendimiento puede diferir del checkpoint original de Chopper 0.31B.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas.
- Riesgo de alucinación no aplica directamente (es un reranker, no un generador), pero sí puede priorizar pasajes irrelevantes si la consulta queda fuera de su distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/chopper-0.31B-original
- Modelo original de Chopper: https://huggingface.co/wiiiktor/chopper-0.31B
- Auditoría de contaminación: https://github.com/adamo1139/exploratory_contamination_check
- Receta de entrenamiento: https://github.com/adamo1139/chopper_demo_reproduction/blob/ddp-training/chains/DDP.md
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset: https://huggingface.co/datasets/wiiiktor/chopper_demo
