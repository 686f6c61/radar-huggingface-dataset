# zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx

## Resumen

El modelo `zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx` es un ajuste fino de Qwen3.5-9B, en formato MLX y cuantizado a 4 bits, especializado en extraer las preguntas del solicitante a partir de textos de resoluciones tributarias turcas (vergi özelgeleri). Devuelve un JSON en turco con el esquema `{"soru_sayisi": 1, "sorular": ["..."]}`, lo que lo convierte en una pieza útil para pipelines de anotación, búsqueda y triaje documental en el ámbito fiscal turco.

Lo publica el usuario zeynepbkn01 sobre el modelo base `mlx-community/Qwen3.5-9B-OptiQ-4bit`, un Qwen3.5-9B convertido a MLX y cuantizado con OptiQ a 4 bits. El ajuste se realizó con LoRA sobre 2.000 documentos fiscales turcos, con un proceso iterativo de etiquetado humano revisado y auditoría con un juez LLM (Gemma-4-31B-it), y el adaptador final (step 1.500) se fusionó en el modelo base.

Su relevancia radica en que demuestra un flujo completo de ajuste fino en Apple Silicon para una tarea vertical muy concreta, con una evaluación rigurosa sobre un conjunto de test fijo de 200 documentos y una mejora de +26,55 puntos en la métrica compuesta definida por el proyecto respecto al modelo base en zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), formato MLX |
| Parametros totales | no disponible (el identificador indica 9B; el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (OptiQ), formato MLX |
| Idiomas soportados | no disponible en la metadata; la tarea está orientada a turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 7,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3.5-9B-OptiQ-4bit`, una conversión a MLX y cuantización OptiQ a 4 bits de Qwen3.5-9B. Sobre esa base se aplicó un ajuste fino con LoRA para la extracción de preguntas en resoluciones tributarias turcas. El checkpoint seleccionado (step 1.500) se fusionó en el modelo base y se volvió a cuantizar a 4 bits, por lo que no es necesario cargar un adaptador aparte.

Los datos de entrenamiento consisten en 2.000 documentos fiscales turcos: un conjunto inicial de 500 ejemplos etiquetados manualmente, seguido de seis lotes secuenciales de 250 documentos cada uno. En cada lote, un modelo de la ronda anterior generaba preetiquetas y anotadores humanos producían etiquetas; Gemma-4-31B-it actuaba como juez a nivel de documento para señalar posibles errores en ambos lados, y un revisor humano inspeccionaba los 250 documentos, corregía errores confirmados, descartaba falsas alarmas y finalizaba las etiquetas. La precisión de preguntas auditada fue del 81,1 % para las preetiquetas del modelo y del 69,2 % para las etiquetas de los anotadores, con una concordancia global juez-revisor del 94,9 %. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Extracción de la pregunta o preguntas del solicitante a partir de textos de resoluciones tributarias turcas.
- Generación de salida JSON estructurada con el esquema `{"soru_sayisi": N, "sorular": ["..."]}` en turco.
- Recuento del número de preguntas contenidas en el documento.
- Repetición del contexto compartido en cada pregunta extraída, según las reglas del prompt de sistema de entrenamiento.
- Generación de texto conversacional (pipeline `text-generation`).
- Ejecución en entornos MLX, especialmente Macs con Apple Silicon.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Anotación y estructuración de colecciones de resoluciones tributarias turcas: el modelo convierte texto libre en JSON con preguntas separadas, listo para indexar en bases de datos o sistemas de búsqueda.
- Triaje documental en despachos fiscales: permite clasificar y priorizar consultas por número y contenido de preguntas antes de la revisión humana.
- Construcción de conjuntos de datos para entrenamiento de modelos legales en turco: la extracción automática de preguntas acelera el etiquetado de corpus fiscales.
- Búsqueda semántica sobre preguntas de contribuyentes: al aislar la pregunta original del resto de la resolución, se mejora la recuperación por similitud en un motor de búsqueda.
- Revisión de calidad de documentos legales: el JSON de salida permite detectar resoluciones con múltiples preguntas o preguntas mal formuladas en un proceso de auditoría.
- Análisis estadístico de consultas fiscales: agregar el campo `soru_sayisi` sobre un corpus permite estudiar la distribución de preguntas por tipo de resolución.
- Integración en flujos de trabajo con revisión humana: el modelo actúa como paso previo de extracción y un experto valida el resultado antes de decisiones legales o fiscales.

## Benchmarks y rendimiento

El autor publica una evaluación sobre un conjunto de test fijo de 200 documentos sin solapamiento con el entrenamiento. La métrica COMPOSITE es una ponderación definida por el proyecto: M1 ratio de recuento de preguntas (10 %), M2 token F1 (15 %), M3 ROUGE-L (25 %) y M4 similitud semántica (50 %). Un JSON inválido recibe cero.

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

El resultado de 94,35 se midió con el modelo base más el adaptador LoRA del step 1.500. Los pesos publicados son ese adaptador fusionado y recuantizado a 4 bits, lo que introduce pequeñas variaciones y puede reducir ligeramente los resultados. COMPOSITE es una métrica propia del proyecto, no un benchmark estandarizado entre modelos.

## Requisitos de hardware

- Entorno objetivo: MLX, pensado para Apple Silicon (macOS).
- Tamaño del repositorio: 7,1 GB, lo que da una referencia del espacio en disco necesario.
- VRAM/unified memory estimada para inferencia: no disponible de forma explícita; el repo ocupa 7,1 GB en disco con cuantización 4-bit.
- GPU recomendadas: no disponibles; el modelo está orientado a Macs con Apple Silicon, no a GPU NVIDIA.
- No se documenta compatibilidad con GPU consumer NVIDIA ni con CUDA.
- Opciones de despliegue: `mlx-lm` (carga con `mlx_lm.load()`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-OptiQ-4bit (base) | 9B (según nombre) | no disponible | COMPOSITE 67,80 en la tarea | Apache 2.0 (según base) | Hugging Face, formato MLX |
| Este modelo (fine-tuned) | 9B (según nombre) | no disponible | COMPOSITE 94,35 en la tarea | Apache 2.0 | Hugging Face, formato MLX |
| Alternativas de extracción de preguntas en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables de la misma categoría (extracción de preguntas en resoluciones fiscales turcas en formato MLX).

## Limitaciones y advertencias

- El modelo exige el prompt de sistema exacto de entrenamiento (`system_prompt.txt`). Con un prompt más corto o distinto tiende a omitir el contexto compartido y sus puntuaciones caen bruscamente.
- El resultado es una extracción generada por máquina y no constituye asesoramiento legal ni fiscal; requiere revisión de una persona cualificada antes de decisiones legales o fiscales.
- Riesgo de alucinación y de JSON inválido: la evaluación penaliza con cero los JSON inválidos, lo que indica que pueden producirse.
- La cuantización a 4 bits tras la fusión del adaptador puede degradar ligeramente el rendimiento respecto a los 94,35 publicados.
- La métrica COMPOSITE es propia del proyecto y no permite comparación directa con benchmarks estándar como MMLU o HumanEval.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: no disponibles en la metadata; la tarea está orientada al turco y no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las condiciones estándar de la licencia.
- Advertencia de producción: la sensibilidad al prompt y la naturaleza especializada del dominio hacen recomendable fijar el prompt de entrenamiento y validar las salidas en el pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Prompt de sistema: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx/blob/main/system_prompt.txt
- Gráfico de auditoría por lotes: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx/blob/main/batch_audit_chart.svg
