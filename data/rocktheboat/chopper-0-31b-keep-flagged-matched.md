# RockTheBoat/chopper-0.31B-keep-flagged-matched

## Resumen

Chopper 0.31B keep-flagged-matched es una reproducción independiente del modelo Chopper 0.31B, un reranker especializado en compresión de contexto para pipelines de RAG (Retrieval-Augmented Generation). Lo desarrolla el usuario RockTheBoat y se construye mediante fine-tuning del encoder jhu-clsp/mmBERT-base, un transformer de tipo BERT multilingüe de aproximadamente 0,31B de parámetros. El modelo se publica con la librería chopper-rag y pesos en formato safetensors, con un tamaño de repositorio de 0,6 GB.

Su propósito es reordenar y filtrar pasajes recuperados antes de pasarlos al generador, reduciendo la longitud del contexto sin perder las filas marcadas como relevantes. La variante "keep-flagged" retiene íntegramente todas las filas marcadas (flagged) y muestrea o recorta las no marcadas para igualar los recuentos de filas y pasajes por etapa respecto al modelo original. El interés actual del modelo es metodológico: forma parte de un estudio de solapamiento entre entrenamiento y evaluación, con una auditoría centrada en la tarea WikipediaRerankingMultilingual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de jhu-clsp/mmBERT-base) |
| Parametros totales | ~0,31B (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base mmBERT es multilingüe, pero no se detalla en la ficha) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | chopper-rag |
| Dataset de entrenamiento | wiiiktor/chopper_demo |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer de tipo BERT con atención bidireccional, y se especializa como reranker mediante fine-tuning. La receta de entrenamiento, documentada en el repositorio chopper_demo_reproduction, consta de tres etapas con un batch global de cuatro; la etapa final procesó 86.852 ejemplos. El repositorio incluye un `manifest.json` con la revisión de origen, los ajustes de filtrado y las sumas de comprobación.

La variante "keep-flagged" aplica una estrategia de muestreo específica: conserva intactas todas las filas marcadas y recorta o muestrea las no marcadas para igualar los recuentos de filas y pasajes por etapa del modelo podado original. El objetivo declarado es estudiar el solapamiento entre entrenamiento y evaluación, con una auditoría centrada en WikipediaRerankingMultilingual; la cobertura de otras tareas es parcial y puede quedar solapamiento no detectado.

## Capacidades

- Reranking de pasajes recuperados en pipelines de RAG.
- Compresión de contexto: selección y recorte de pasajes antes de la generación.
- Retención garantizada de filas marcadas como relevantes (variante keep-flagged).
- Integración con la librería chopper-rag mediante `Chopper.from_pretrained(..., variant="base")`.
- Capacidad multilingüe heredada del encoder base mmBERT (no detallada en la ficha).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión.

## Casos de uso

- Compresión de contexto en RAG documental: el modelo reordena y filtra los pasajes recuperados para reducir el número de tokens enviados al generador, manteniendo las filas marcadas como relevantes.
- Sistemas de búsqueda empresarial: se usa como segunda etapa de reranking tras la recuperación vectorial o léxica, mejorando la precisión de los resultados mostrados al usuario.
- Evaluación de contaminación en datasets: forma parte de un estudio de solapamiento entrenamiento/evaluación sobre WikipediaRerankingMultilingual, útil para investigar fugas de datos en benchmarks de reranking.
- Pipelines de QA sobre documentación técnica: al recortar pasajes irrelevantes, reduce el coste de inferencia del modelo generador y el riesgo de distractores en el contexto.
- Reproducción de experimentos: sirve como referencia reproducible (manifest, checksums y receta de tres etapas) para validar resultados de Chopper 0.31B en entornos de investigación.
- Filtrado previo en sistemas de atención al cliente basados en base de conocimiento: selecciona los fragmentos relevantes de la documentación antes de que el LLM redacte la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,3 GB en fp32/bf16 para un modelo de ~0,31B parámetros; menos de 0,5 GB con cuantización de 8 o 4 bits (estimación, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para cargas bajas.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: la ficha solo documenta la librería chopper-rag; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopper 0.31B keep-flagged-matched | ~0,31B | No disponible | Reranking / compresión de contexto | No disponible | Hugging Face (0 descargas) |
| Chopper 0.31B (original, wiiiktor) | ~0,31B | No disponible | Reranking / compresión de contexto | No disponible | Hugging Face |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Encoder multilingüe base | No disponible | Hugging Face |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada; no se puede asumir uso comercial sin consultar al autor.
- Es una reproducción independiente con fines de estudio; la cobertura de tareas distintas de WikipediaRerankingMultilingual es parcial y puede existir solapamiento no detectado entre entrenamiento y evaluación.
- No hay datos publicados de benchmarks, latencia ni contexto máximo.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en producción.
- Al ser un encoder de ~0,31B, su capacidad de razonamiento y generalización es limitada en comparación con rerankers de mayor tamaño.
- Los idiomas soportados no están documentados explícitamente, aunque el base mmBERT es multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/chopper-0.31B-keep-flagged-matched
- Modelo original Chopper 0.31B: https://huggingface.co/wiiiktor/chopper-0.31B
- Auditoría de contaminación: https://github.com/adamo1139/exploratory_contamination_check
- Receta de reproducción: https://github.com/adamo1139/chopper_demo_reproduction/blob/ddp-training/chains/DDP.md
- Dataset: wiiiktor/chopper_demo (Hugging Face)
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
