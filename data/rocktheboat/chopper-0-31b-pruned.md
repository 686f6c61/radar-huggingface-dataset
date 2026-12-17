# RockTheBoat/chopper-0.31B-pruned

## Resumen

Chopper 0.31B pruned es una reproducción independiente del modelo Chopper original (wiiiktor/chopper-0.31B), un reranker especializado en compresión de contexto para pipelines de generación aumentada por recuperación (RAG). Lo desarrolla el usuario RockTheBoat y se apoya en el modelo base jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT. El modelo está diseñado para reordenar y filtrar pasajes recuperados antes de pasarlos al generador, reduciendo el ruido y el consumo de contexto.

Su relevancia es metodológica: la model card documenta una auditoría de solapamiento (contaminación) entre entrenamiento y evaluación, centrada en la tarea WikipediaRerankingMultilingual, y aplica un proceso de poda (pruning) para eliminar filas marcadas y recortar pasajes negativos señalados. El repositorio ocupa 0,6 GB e incluye un `manifest.json` con la revisión de origen, ajustes de filtrado y sumas de comprobación. La librería de carga es `chopper-rag`, y el modelo se publica en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer derivado de jhu-clsp/mmBERT-base (familia ModernBERT) |
| Parámetros totales | 0,31B (según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (el base mmBERT es multilingüe, pero la card no lo confirma para este modelo) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Librería | chopper-rag |
| Modelo base | jhu-clsp/mmBERT-base |
| Dataset de entrenamiento | wiiiktor/chopper_demo |
| Tamaño del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer de la familia ModernBERT, y se especializa como reranker para compresión de contexto. La receta de entrenamiento documentada en el repositorio de reproducción consta de tres etapas con un batch global de cuatro; la etapa final procesó 86.852 ejemplos. El proceso de poda elimina filas marcadas cuando es necesario y recorta pasajes negativos señalados, lo que reduce el tamaño del checkpoint respecto al original.

La innovación destacable no es arquitectónica sino metodológica: el autor realiza una auditoría de contaminación entrenamiento-evaluación centrada en WikipediaRerankingMultilingual, con cobertura parcial en otras tareas. El `manifest.json` del repositorio registra la revisión de origen, los ajustes de filtrado y las sumas de comprobación, lo que permite reproducir el proceso. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reranking de pasajes recuperados en pipelines RAG.
- Compresión de contexto: filtrado de pasajes negativos y recorte de contenido irrelevante.
- Evaluación de relevancia pasaje-consulta orientada a tareas de reranking multilingüe (WikipediaRerankingMultilingual).
- Carga mediante la librería `chopper-rag` con `Chopper.from_pretrained(repo=..., variant="base")`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; el modelo es un encoder de reranking.

## Casos de uso

- Reranking en pipelines RAG: el modelo reordena los pasajes recuperados por un retriever denso o léxico antes de enviarlos al generador, mejorando la precisión del contexto final.
- Compresión de contexto en producción: al filtrar pasajes negativos y recortar contenido irrelevante, reduce el número de tokens que llegan al LLM generador, lo que baja coste y latencia de inferencia.
- Búsqueda documental multilingüe: al derivar de mmBERT, es adecuado para reordenar resultados en corpus con varios idiomas, siempre que se valide el comportamiento real por idioma.
- Evaluación de calidad de recuperación: puede usarse como componente de referencia en experimentos de reranking para comparar configuraciones de retrieval.
- Auditoría de contaminación en datasets: el repositorio sirve como ejemplo reproducible de cómo detectar y mitigar solapamiento entrenamiento-evaluación en tareas de reranking.
- Integración en sistemas de preguntas y respuestas sobre documentación técnica: el reranker selecciona los fragmentos más relevantes antes de la respuesta generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 0,31B en safetensors ocupa aproximadamente 0,6 GB en fp32/bf16; en cuantización de 8 bits rondaría 0,3-0,4 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: la librería oficial es `chopper-rag`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/chopper-0.31B-pruned | 0,31B | No disponible | Reranking / compresión de contexto | No disponible | Hugging Face |
| wiiiktor/chopper-0.31B | 0,31B | No disponible | Reranking / compresión de contexto | No disponible | Hugging Face |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Encoder base multilingüe | No disponible | Hugging Face |

El modelo es una reproducción podada del Chopper original; la diferencia principal documentada es la auditoría de contaminación y el filtrado aplicado, no una mejora de rendimiento demostrada.

## Limitaciones y advertencias

- La auditoría de contaminación cubre WikipediaRerankingMultilingual de forma completa, pero la cobertura de otras tareas es parcial y puede quedar solapamiento no detectado.
- No se dispone de licencia declarada, lo que impide confirmar si el uso comercial está permitido.
- No se documentan idiomas soportados ni longitud de contexto; no debe asumirse el comportamiento multilingüe del base sin validación.
- Al ser un encoder de reranking, no genera texto ni soporta tool calling; su uso está restringido a reordenar y comprimir pasajes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni benchmarks publicados.
- La poda puede haber eliminado información útil; no hay evaluación comparativa frente al Chopper original en la información disponible.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita las opciones de despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/chopper-0.31B-pruned
- Modelo original Chopper: https://huggingface.co/wiiiktor/chopper-0.31B
- Auditoría de contaminación: https://github.com/adamo1139/exploratory_contamination_check
- Receta de entrenamiento (reproducción): https://github.com/adamo1139/chopper_demo_reproduction/blob/ddp-training/chains/DDP.md
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset: https://huggingface.co/datasets/wiiiktor/chopper_demo
