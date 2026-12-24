# rishanthrajendhran/ProseLens-ModernBERT-L

## Resumen

ProseLens-ModernBERT-L es un clasificador de texto desarrollado por rishanthrajendhran que estima la probabilidad de que un documento haya sido escrito por un humano o generado por IA. Se construye afinando el modelo base answerdotai/ModernBERT-large con una cabeza de clasificación de secuencia, y forma parte de la familia IdeaLens junto con ProseLens (su contraparte de nivel de prosa) y los detectores de nivel de idea.

El modelo lee directamente el texto del documento, sin necesidad de esquemas previos, y devuelve un valor P(human) que, comparado con un umbral configurable, determina si el documento se marca como generado por IA. El umbral por defecto es 0,18790, calibrado para una tasa global de falsos positivos del 1 %. Es relevante porque ofrece una alternativa open source (licencia MIT) y reproducible para la detección de texto generado por IA a nivel de prosa, entrenada sobre el corpus WildOutlines y con umbrales calibrados por dominio y formato.

Cuenta con 395.833.346 parámetros totales, un tamaño de repositorio de 1,6 GB y está orientado únicamente al idioma inglés. Su integración se realiza mediante la librería Python idealens o directamente con transformers.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de clasificación de secuencia |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-large (licencia Apache 2.0), un encoder de arquitectura transformer moderna, al que se añade una cabeza de clasificación de secuencia para producir una puntuación P(human). Es el equivalente en ModernBERT del modelo ProseLens y sirve como punto de comparación frente a los detectores de nivel de idea (IdeaLens).

El entrenamiento se realiza sobre el split de entrenamiento del dataset WildOutlines, un corpus de larga extensión en inglés. La model card indica que los umbrales se ajustan sobre los 80.000 documentos humanos del split de calibración de WildOutlines, generando un umbral global por cada tasa de falsos positivos (0,1 %, 0,5 %, 1 %, 2 % y 5 %) y umbrales adicionales por formato. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto a nivel de documento para distinguir autoría humana frente a generada por IA.
- Salida interpretable: probabilidad P(human) y veredicto binario de IA según un umbral configurable.
- Umbrales calibrados para varias tasas de falsos positivos (0,1 %, 0,5 %, 1 %, 2 % y 5 %) y por formato de documento.
- No requiere esquemas ni anotaciones adicionales: puntúa el texto directamente.
- Integración con la librería idealens (CLI y API de Python) y con el ecosistema transformers / text-embeddings-inference.
- Compatible con endpoints y con despliegue en GPU o CPU para trabajos pequeños.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni agentes, al tratarse de un modelo puramente clasificador.

## Casos de uso

- Moderación de contenido en plataformas de publicación: el modelo permite marcar automáticamente documentos sospechosos de haber sido generados por IA antes de su publicación, aplicando el umbral de 1 % de falsos positivos para reducir interrupciones a usuarios humanos.
- Auditoría editorial y académica: revisar manuscritos o ensayos y obtener una puntuación P(human) como señal preliminar de autoría, complementando la revisión humana.
- Detección de spam y contenido automatizado en correos o formularios: clasificar textos largos de forma barata en CPU o GPU para filtrar campañas generadas masivamente.
- Calidad de datasets de entrenamiento: depurar corpus que mezclan textos humanos y sintéticos, usando los umbrales calibrados para retirar ejemplos generados por IA.
- Sistemas de confianza y trazabilidad editorial: integrar la puntuación en pipelines de procedencia de prosa (prose provenance) que registren la probabilidad humana de cada pieza publicada.
- Investigación en detección de IA: usar el modelo como línea base reproducible (licencia MIT) para comparar con detectores de nivel de idea o con otros afinamientos de ModernBERT.
- Filtrado previo en evaluaciones de LLM: descartar respuestas de modelos o de humanos en estudios de calidad, empleando el veredicto binario como filtro de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Parámetros totales de 395.833.346; el peso en precisión completa ocupa aproximadamente 1,6 GB, coherente con el tamaño del repositorio.
- Inferencia en GPU recomendada: cualquier GPU estándar (A100, H100, RTX 4090, RTX 3090 o superiores) con holgura para un encoder de ~396 M de parámetros.
- Cabe en GPU de consumo: el modelo es pequeño y puede ejecutarse en tarjetas consumer (por ejemplo RTX 3060 o superiores) incluso sin cuantización, según el tamaño de lote.
- Ejecución en CPU: la model card indica explícitamente que funciona en CPU para trabajos pequeños.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles del Hub y la librería idealens (CLI y Python).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProseLens-ModernBERT-L | 395.833.346 | no disponible | Detección de texto IA a nivel de prosa (P(human)) | MIT | Hugging Face, idealens |
| ProseLens | no disponible | no disponible | Detección de texto IA a nivel de prosa | no disponible | Hugging Face, idealens |
| IdeaLens | no disponible | no disponible | Detección de IA a nivel de idea | no disponible | Hugging Face, idealens |
| answerdotai/ModernBERT-large | no disponible | no disponible | Modelo base encoder | Apache 2.0 | Hugging Face |

La comparación se limita a los modelos de la misma familia documentados en la model card; no se dispone de parámetros, contexto ni rendimiento detallados de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y calibrado únicamente para inglés; para documentos en otros idiomas o dominios muy distintos del texto web en inglés, conviene recalibrar umbrales con `idealens calibrate` usando documentos humanos propios del dominio.
- Los umbrales ajustados para un modelo no son transferibles a los scores de otro modelo.
- Riesgo de falsos positivos y negativos inherente a la tarea: el umbral por defecto (0,18790) está fijado para un 1 % de falsos positivos a nivel global, pero el comportamiento puede variar por formato de documento.
- No se documentan sesgos específicos ni métricas de evaluación en la información disponible.
- No se muestran datos sobre robustez frente a adversarios ni frente a escritura humana atípica o no nativa.
- Licencia MIT permisiva para uso comercial, con la condición de mantener el aviso de copyright; el modelo base ModernBERT-large es Apache 2.0.
- No es un modelo generativo: no debe usarse para producir texto ni como detector de autoría definitivo sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ProseLens-ModernBERT-L
- Modelo ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Modelo IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio idealens (GitHub): https://github.com/RishanthRajendhran/IdeaLens
- Paquete idealens (PyPI): https://pypi.org/project/idealens/
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Artículo arXiv: https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit
