# zeynepbkn01/qwen3.5-9b-ozelge-question-extraction

## Resumen

`zeynepbkn01/qwen3.5-9b-ozelge-question-extraction` es un ajuste fino del modelo Qwen3.5-9B en su variante cuantizada a 4 bits en formato MLX (OptiQ), especializado en una tarea muy concreta: extraer la pregunta o preguntas del solicitante a partir de textos de resoluciones tributarias turcas (vergi özelgeleri). Devuelve como salida un JSON en turco con el esquema `{"soru_sayisi": 1, "sorular": ["..."]}`. Lo publica el usuario zeynepbkn01 bajo licencia Apache 2.0.

El modelo parte de `mlx-community/Qwen3.5-9B-OptiQ-4bit` y se ha entrenado mediante LoRA sobre un conjunto de 2.000 documentos tributarios turcos, con etiquetado humano y revisión asistida por un juez LLM (Gemma-4-31B-it). El checkpoint LoRA seleccionado (paso 1.500) está fusionado en los pesos base y recuantizado a 4 bits, por lo que no hace falta cargar un adaptador aparte.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo reproducible de ajuste fino con datos anotados y auditoría humana sobre Apple Silicon, orientado a la digitalización y estructuración de corpus legales y fiscales en turco. La evaluación se hace con una métrica compuesta definida por el propio proyecto (COMPOSITE), no con benchmarks estándar de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5; transformador, detalle no especificado en la información disponible) |
| Parámetros totales | No disponible (etiqueta del repositorio: 9B nominales; recuento no verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (OptiQ, formato MLX) |
| Idiomas soportados | Turco (el campo idiomas del repositorio figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), apto para mlx-lm |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-9B convertido y cuantizado a 4 bits con OptiQ por `mlx-community`, y posteriormente ajustado mediante LoRA. El ajuste fino se realizó sobre 2.000 documentos de resoluciones tributarias turcas: un conjunto inicial de 500 ejemplos etiquetados manualmente, seguido de seis lotes secuenciales de 250 documentos cada uno. En esos lotes, un modelo de la ronda anterior generaba preetiquetas y anotadores humanos producían etiquetas; Gemma-4-31B-it actuó como juez LLM para marcar posibles errores en ambos lados, y un revisor humano inspeccionaba los 250 documentos de cada lote para corregir errores confirmados y descartar falsos positivos antes de fijar las etiquetas definitivas.

Los pesos publicados corresponden al checkpoint LoRA del paso 1.500 fusionado en el modelo base y recuantizado a 4 bits. La evaluación se hizo sobre un conjunto de test fijo de 200 documentos sin solapamiento con entrenamiento, con la misma métrica COMPOSITE en todas las rondas. Los pesos fusionados y recuantizados difieren ligeramente del adaptador evaluado, por lo que los resultados pueden ser algo inferiores a los de la tabla de evaluación. El modelo no incorpora RLHF ni DPO según la información disponible.

## Capacidades

- Extracción estructurada de preguntas de solicitante desde textos de resoluciones tributarias turcas.
- Generación de salida JSON en turco con el esquema `{"soru_sayisi": 1, "sorular": ["..."]}`.
- Conteo de preguntas y repetición del contexto compartido en cada pregunta, según las reglas del prompt del sistema incluido.
- Procesamiento de documentos legales/fiscales conversacionales en turco.
- Soporte de tool calling y function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles; la especialización observada es sobre turco.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Estructuración de corpus de resoluciones tributarias turcas: convertir textos completos de vergi özelgeleri en registros JSON con la pregunta o preguntas del solicitante, para construir bases de datos consultables y búsqueda semántica.
- Sistemas de anotación y revisión: servir como extractor previo que acelera la categorización manual de colecciones de documentos fiscales en grandes volúmenes.
- Triaje de consultas fiscales: clasificar documentos por número de preguntas formuladas y preparar lotes para revisión de expertos.
- Pipelines de preprocesamiento documental: integrar el modelo en flujos donde se ingestan documentos PDF o texto convertidos y se necesita una salida JSON homologada para sistemas posteriores.
- Auditoría de anotaciones humanas: usar su salida como referencia para comparar con etiquetados manuales y detectar discrepancias en el conteo de preguntas.
- Prototipos de asistente fiscal documental: alimentar interfaces de búsqueda o resumen donde el usuario consulta la pregunta original de una resolución sin leer el texto completo.
- Investigación y experimentación en MLX: como ejemplo reproducible de ajuste fino LoRA con validación humana sobre hardware Apple Silicon.

## Benchmarks y rendimiento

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

La métrica COMPOSITE es una suma ponderada definida por el proyecto: ratio de conteo de preguntas (M1, 10 %), F1 de tokens (M2, 15 %), ROUGE-L (M3, 25 %) y similitud semántica (M4, 50 %). Un JSON inválido recibe cero. No es un benchmark estandarizado entre modelos.

En auditoría humana por lotes, la precisión a nivel de pregunta tras revisión fue del 81,1 % para las preetiquetas del modelo y del 69,2 % para las etiquetas de anotadores; la concordancia de Gemma-4-31B-it con el revisor fue del 94,9 % en ambos lados across los seis lotes. No hay resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) publicados en la información disponible.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon (MLX); requiere entorno con `mlx-lm`.
- El repo ocupa 7,1 GB en formato MLX 4 bits. La estimación de VRAM/unified memory para inferencia no se indica en la información disponible; el tamaño del repo no permite inferirla directamente con rigor.
- GPUs recomendadas: no disponible. No es un formato CUDA; en tarjetas NVIDIA requeriría conversión a otro formato (por ejemplo, GGUF con llama.cpp) para su uso.
- Compatibilidad con GPU consumer: no confirmada. Los pesos están pensados para Macs Apple Silicon.
- Opciones de despliegue: `mlx-lm` (librería nativa MLX). No hay soporte documentado para vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-9B-OptiQ-4bit ajustado) | 9B nominales (no verificado) | No disponible | Extracción de preguntas en resoluciones tributarias turcas | Apache 2.0 | Hugging Face, formato MLX |
| `mlx-community/Qwen3.5-9B-OptiQ-4bit` (base) | 9B nominales | No disponible | Generación de texto general | Apache 2.0 | Hugging Face, MLX |
| Qwen3.5-9B original | 9B nominales | No disponible | Generación de texto general | No disponible en la información | Hugging Face, safetensors |

La única comparativa directa documentada es la del modelo frente a su base sin ajuste en la métrica COMPOSITE: 94,35 frente a 67,80 en el conjunto de test de 200 documentos, con la limitación de que la métrica es propia del proyecto.

## Limitaciones y advertencias

- Sensibilidad al prompt: el modelo se entrenó con un prompt de sistema concreto, disponible en el repositorio como `system_prompt.txt`. Con un prompt más corto o distinto, tiende a omitir el contexto compartido y las puntuaciones caen de forma acusada.
- Los pesos publicados están fusionados y recuantizados a 4 bits respecto del adaptador evaluado; los resultados pueden ser algo inferiores a los 94,35 reportados.
- La métrica COMPOSITE es específica del proyecto (incluida la asignación de cero a JSON inválido) y no es un benchmark estandarizado; no permite comparación directa con resultados externos.
- Especialización muy estrecha en turco fiscal: fuera de ese dominio y idioma el comportamiento esperado no está documentado.
- El modelo no emite asesoramiento legal ni fiscal; la salida es una extracción automática que requiere revisión por una persona cualificada antes de tomar decisiones.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- En la auditoría humana, la precisión de las preetiquetas del modelo fue del 81,1 % a nivel de pregunta, y la de los anotadores del 69,2 %, con variabilidad entre lotes; las cifras de lotes son descriptivas, porque las mezclas de anotadores varían y el juez cambió de versión (v6 en G01, v8 en G02–G06).
- Formato MLX: su despliegue fuera de Apple Silicon requiere conversión y validación adicional.
- No hay datos de sesgo ni de rendimiento en idiomas distintos del turco.
- Licencia Apache 2.0: permite uso comercial, pero por tratarse de un modelo fiscal se recomienda revisión legal antes de su integración en productos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zeynepbkn01/qwen3.5-9b-ozelge-question-extraction
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Prompt de sistema (archivo del repositorio): https://huggingface.co/zeynepbkn01/qwen3.5-9b-ozelge-question-extraction/blob/main/system_prompt.txt
- Gráfico de auditoría por lotes (archivo del repositorio): https://huggingface.co/zeynepbkn01/qwen3.5-9b-ozelge-question-extraction/blob/main/batch_audit_chart.svg
