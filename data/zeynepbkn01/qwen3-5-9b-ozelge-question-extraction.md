# zeynepbkn01/qwen3.5-9b-ozelge-question-extraction

## Resumen

Qwen3.5-9B Turkish Tax Ruling Question Extractor (MLX) es un ajuste fino del modelo Qwen3.5-9B en su variante cuantizada a 4 bits y convertida a MLX, publicado por el usuario zeynepbkn01 en Hugging Face. El modelo está especializado en una tarea muy concreta: extraer la pregunta o preguntas originales del solicitante a partir del texto de respuesta de las consultas tributarias turcas (vergi özelgeleri), devolviendo un JSON con el esquema `{"soru_sayisi": <int>, "sorular": ["..."]}`.

El modelo parte de `mlx-community/Qwen3.5-9B-OptiQ-4bit` y se ha entrenado mediante LoRA sobre 2.000 documentos de consultas tributarias turcas, con un proceso iterativo de anotación humana apoyado por un juez LLM (Gemma-4-31B-it). El checkpoint final (paso 1.500) está fusionado en los pesos base, por lo que no requiere cargar un adaptador separado.

Es relevante para desarrolladores que trabajen con documentos legales y tributarios en turco y necesiten automatizar la extracción estructurada de preguntas en flujos de anotación, búsqueda o triaje. Su formato MLX lo hace especialmente adecuado para Macs con Apple Silicon, aunque no es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, ajuste fino LoRA fusionado sobre base MLX cuantizada) |
| Parametros totales | no disponible (el ID indica 9B, pero el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (OptiQ) |
| Idiomas soportados | Turco (especializado); idiomas del modelo base no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), cuantizado a 4 bits |

Datos adicionales del repositorio: tamaño del repo 7,1 GB, librería `mlx`, pipeline `text-generation`, 155 descargas y 2 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-9B en su variante `mlx-community/Qwen3.5-9B-OptiQ-4bit`, un modelo convertido a MLX y cuantizado a 4 bits con el esquema OptiQ. Sobre esa base se aplicó un ajuste fino con LoRA, y el checkpoint seleccionado (paso 1.500) se fusionó en los pesos del modelo base con `mlx-lm`, de modo que el repositorio contiene únicamente los pesos fusionados en formato MLX.

El entrenamiento utilizó 2.000 documentos de consultas tributarias turcas. El proceso comenzó con 500 ejemplos etiquetados manualmente como verdad de referencia y continuó con seis lotes secuenciales de 250 documentos cada uno. En cada lote, un modelo de la ronda anterior generaba preetiquetas y los anotadores humanos producían etiquetas; después, un flujo de trabajo de LLM-as-a-judge con Gemma-4-31B-it marcaba posibles errores en ambos lados, y un revisor humano inspeccionaba los 250 documentos, corregía errores confirmados, descartaba falsas alarmas y finalizaba las etiquetas. En los seis lotes, la precisión auditada a nivel de pregunta fue del 81,1% para las preetiquetas del modelo y del 69,2% para las etiquetas de anotadores; el acuerdo global de Gemma con el revisor fue del 94,9%.

## Capacidades

- Extracción estructurada de preguntas a partir de textos de respuestas de consultas tributarias turcas, con salida JSON en turco y el esquema `{"soru_sayisi": <int>, "sorular": ["..."]}`.
- Detección del número de preguntas distintas formuladas por el solicitante.
- Preservación del contexto relevante del solicitante en las preguntas extraídas.
- Distinción entre preguntas del solicitante y citas de legislación (el prompt de sistema indica no convertir citas legales en preguntas).
- Generación de texto en turco dentro del dominio tributario y legal.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Extracción automatizada de preguntas en consultas tributarias turcas: el modelo recibe el texto completo de una vergi özelgesi y devuelve el JSON con las preguntas del solicitante, lo que permite indexar y clasificar grandes colecciones documentales sin revisión manual inicial.
- Preparación de colecciones legales y tributarias estructuradas: integrado en un pipeline de ingesta, el modelo convierte documentos no estructurados en registros JSON con preguntas y conteo, facilitando la construcción de bases de datos consultables.
- Triaje y búsqueda documental: al extraer la pregunta original de cada consulta, se pueden construir índices de búsqueda semántica o por palabras clave sobre las preguntas en lugar de sobre el texto completo de la respuesta.
- Flujos de anotación asistida: el modelo puede generar preetiquetas para anotadores humanos en proyectos de etiquetado de documentos tributarios, reduciendo el tiempo de revisión y sirviendo como punto de partida verificable.
- Revisión de calidad de colecciones existentes: el modelo permite auditar conjuntos de consultas ya etiquetadas, detectando discrepancias entre la pregunta extraída y el texto original para su corrección posterior.
- Prototipado en Apple Silicon: al estar en formato MLX y cuantizado a 4 bits, puede ejecutarse localmente en Macs con Apple Silicon para pruebas de concepto y desarrollo sin infraestructura de GPU en la nube.
- Asistencia a la revisión legal: el JSON generado puede alimentar herramientas internas de revisión que muestran al revisor la pregunta extraída junto al documento original, agilizando la validación humana.

## Benchmarks y rendimiento

El autor publica una evaluación sobre un conjunto de test fijo de 200 documentos, sin solapamiento con los datos de entrenamiento. La métrica COMPOSITE es una ponderación definida por el proyecto: M1 ratio de conteo de preguntas (10%), M2 token F1 (15%), M3 ROUGE-L (25%) y M4 similitud semántica (50%). Un JSON inválido recibe cero.

| Modelo / ronda | Documentos de entrenamiento | COMPOSITE | Cambio vs. base |
|---|---:|---:|---:|
| Qwen3.5-9B-OptiQ-4bit (zero-shot) | 0 | 67,80 | — |
| T00 | 500 | 92,73 | +24,93 |
| T01 | 750 | 93,87 | +26,07 |
| T02 | 1.000 | 92,55 | +24,75 |
| T03 | 1.250 | 93,70 | +25,90 |
| T04 | 1.500 | 93,86 | +26,06 |
| T05 | 1.750 | 94,10 | +26,30 |
| T06 (modelo publicado) | 2.000 | 94,35 | +26,55 |

El resultado de 94,35 corresponde a T06 sobre el conjunto de test etiquetado por humanos bajo este protocolo fijo. El propio autor advierte de que COMPOSITE es una métrica definida por el proyecto y no un benchmark estandarizado entre modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 7,1 GB en disco en formato MLX cuantizado a 4 bits; el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: el modelo está pensado para entornos compatibles con MLX, especialmente Macs con Apple Silicon. No se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: no disponible; el formato MLX no está orientado a GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (carga e inferencia con `mlx_lm.load()` y `mlx_lm.generate()`), descarga con `huggingface_hub` mediante `hf download`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría (extractores de preguntas en consultas tributarias turcas) en la información proporcionada. Como referencia del modelo base, el propio autor compara el modelo publicado con su base sin ajustar:

| Modelo | Documentos de entrenamiento | COMPOSITE | Licencia | Formato |
|---|---:|---:|---|---|
| Qwen3.5-9B-OptiQ-4bit (zero-shot) | 0 | 67,80 | no disponible | MLX 4-bit |
| Qwen3.5-9B Turkish Tax Ruling Question Extractor (T06) | 2.000 | 94,35 | apache-2.0 | MLX 4-bit |

No se han encontrado en la información disponible otros modelos comparables de la misma tarea o tamaño con datos de rendimiento publicados.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la extracción de preguntas de consultas tributarias turcas; su uso fuera de ese dominio no está validado.
- La salida es una extracción generada por máquina, no asesoramiento legal ni tributario; el autor recomienda revisión por una persona cualificada antes de tomar decisiones legales, fiscales o de alto impacto.
- Riesgo de alucinación: no se documentan tasas específicas, pero el modelo puede generar preguntas que no correspondan al texto original o JSON inválido (que en la evaluación recibe cero).
- El proceso de etiquetado incluyó errores detectados y corregidos por revisores humanos; la precisión auditada de las preetiquetas del modelo fue del 81,1%, lo que indica que las etiquetas de entrenamiento no son perfectas.
- La métrica COMPOSITE es una definición del proyecto, no un benchmark estandarizado, por lo que las cifras no son directamente comparables con otros modelos.
- El formato MLX limita el despliegue a entornos compatibles con MLX, principalmente Apple Silicon; no se documentan conversiones a GGUF u otros formatos.
- No se dispone de información sobre sesgos, longitud de contexto máxima ni comportamiento multilingüe más allá del turco.
- La licencia apache-2.0 permite uso comercial, pero el autor no documenta condiciones adicionales ni restricciones específicas más allá de las de la propia licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zeynepbkn01/qwen3.5-9b-ozelge-question-extraction
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Repositorio alternativo mencionado en el README: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx
