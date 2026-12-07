# wearewaiv/mascaret

## Resumen

Mascaret es un modelo de visión por computador especializado en patología digital, desarrollado por wearewaiv. Se trata de un encoder afinado (finetuned_encoder) a partir del modelo base kaiko-ai/midnight, orientado a la extracción de características de imágenes histológicas. Con 1.136.480.768 parámetros, se posiciona como un modelo de gran tamaño dentro de la categoría de encoders visuales para dominio médico, lo que lo hace adecuado para tareas de representación densa de imágenes de tejidos.

El modelo resuelve el problema de obtener representaciones vectoriales robustas de imágenes de patología, un paso previo habitual en pipelines de diagnóstico asistido, búsqueda de imágenes similares, clasificación de tejidos y segmentación. Al derivar de midnight, hereda la arquitectura y el preentrenamiento de un encoder médico de referencia, y añade un ajuste fino específico cuyo detalle de entrenamiento no está documentado en la información disponible.

Su relevancia actual radica en la creciente demanda de encoders especializados para patología computacional, donde los modelos genéricos de visión rinden por debajo de los afinados en dominio. La licencia es "other" y el acceso está restringido (gated), lo que condiciona su uso en producción y requiere aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder de visión (derivado de kaiko-ai/midnight); detalles no disponibles |
| Parametros totales | 1.136.480.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un encoder de visión afinado a partir de kaiko-ai/midnight, con pipeline de extracción de características de imagen (image-feature-extraction). El modelo emplea código personalizado (tag custom_code), lo que implica que su carga requiere confiar en implementaciones del repositorio y no solo en clases estándar de transformers. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Tampoco se documentan innovaciones técnicas específicas del ajuste fino, como decodificación especulativa, atención lineal o mecanismos híbridos. El dato objetivo disponible es el recuento de parámetros (1.136 millones) y el tamaño del repositorio (4,6 GB), coherente con pesos en safetensors de precisión completa o media precisión. Cualquier afirmación sobre la arquitectura interna (transformer, ViT, híbrida) más allá de lo indicado sería especulativa.

## Capacidades

- Extracción de características de imágenes de patología: genera embeddings densos utilizables en tareas posteriores de clasificación, recuperación o segmentación.
- Representación de imágenes histológicas: orientado a dominio médico, presumiblemente entrenado con datos de tejidos.
- Integración con transformers: pipeline image-feature-extraction y carga mediante la librería transformers.
- Código personalizado: requiere cargar módulos del repositorio (trust_remote_code).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica; no es un modelo generativo de texto.
- Capacidades especiales (thinking mode, visión general, audio): no disponibles más allá de la extracción de características visuales en dominio patológico.

## Casos de uso

- Búsqueda de imágenes histológicas similares: los embeddings del encoder permiten indexar láminas y recuperar casos morfológicamente parecidos mediante similitud vectorial, útil en sistemas de apoyo a la decisión y en investigación retrospectiva.
- Clasificación de tejidos y subtipos tumorales: usar las características como entrada a un clasificador ligero (regresión logística, MLP) entrenado sobre las representaciones del modelo, reduciendo el coste frente a entrenar un modelo de visión desde cero.
- Detección de anomalías en control de calidad de preparaciones: comparar embeddings de parches contra una distribución de referencia para señalar artefactos, desenfoques o tinciones defectuosas antes del análisis diagnóstico.
- Segmentación asistida: emplear los mapas de características como backbone en arquitecturas de segmentación (por ejemplo, decodificadores tipo U-Net) para delimitar regiones de interés en la lámina.
- Preentrenamiento de pipelines de patología computacional: servir como extractor congelado que alimenta modelos aguas abajo (MIL, transformers de múltiples instancias) en tareas de clasificación de láminas completas.
- Investigación en representaciones médicas: estudiar la estructura del espacio latente, agrupar morfologías y analizar la separabilidad de clases en cohorts de estudio.
- Filtrado y priorización en flujos de revisión: ordenar casos por similitud a patrones conocidos para que los patólogos revisen primero los más relevantes, con la cautela de que el modelo no emite diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.136 millones de parámetros, en fp32 los pesos ocupan aproximadamente 4,5 GB; en fp16/bf16, unos 2,3 GB; en int8, unos 1,1 GB. A ello hay que sumar memoria para activaciones, que depende del tamaño de parche y del lote.
- GPU recomendadas: A100 (40/80 GB) o H100 para procesar láminas completas por lotes con alto throughput; RTX 4090 (24 GB) o A6000 (48 GB) para experimentación y lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para inferencia en fp16 con lotes pequeños; 12-16 GB dan margen para lotes mayores y parches de mayor resolución.
- Opciones de despliegue: transformers con trust_remote_code; exportación a ONNX o TensorRT para producción; servicios de inferencia propios. No se documenta soporte específico para vLLM, llama.cpp u Ollama (no aplican a un encoder de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wearewaiv/mascaret | 1.136 M | no aplica | no disponible | other (gated) | Hugging Face, acceso restringido |
| kaiko-ai/midnight (base) | no disponible en la información | no aplica | no disponible | no disponible | Hugging Face |
| Encoders genéricos de visión (p. ej. ViT-L) | ~300 M | no aplica | no disponible | variable | amplia |

La comparación con alternativas de la misma categoría (encoders de patología) no puede completarse con datos verificables en la información disponible; se recomienda contrastar con la model card del modelo base y con benchmarks publicados de patología computacional.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar o impedir su uso en entornos automatizados.
- Licencia "other": las condiciones concretas de uso comercial no están detalladas en la información disponible; hay que revisar el texto de la licencia en el repositorio antes de desplegar en producción.
- Código personalizado: la carga requiere trust_remote_code, lo que introduce un riesgo de seguridad y de compatibilidad con versiones de transformers.
- Dominio acotado: es un encoder de patología, no un modelo generativo; no produce texto, diagnósticos ni explicaciones, y su uso fuera del dominio histológico no está validado.
- Riesgo de sesgo: al ser un modelo afinado en un dataset no documentado, puede heredar sesgos de adquisición (tinciones, escáneres, poblaciones) que degraden su rendimiento en cohorts distintas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la información disponible, por lo que cualquier evaluación debe hacerse de forma local antes de confiar en él.
- No apto como dispositivo médico: no se documenta validación regulatoria; su uso en diagnóstico clínico requiere validación independiente y supervisión profesional.
- Idiomas y contexto: al no ser un modelo de lenguaje, las filas de idiomas y longitud de contexto no aplican y se marcan como no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/mascaret
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Referencia arXiv citada en los tags: arxiv:2607.22861 (no verificable en la información disponible)
