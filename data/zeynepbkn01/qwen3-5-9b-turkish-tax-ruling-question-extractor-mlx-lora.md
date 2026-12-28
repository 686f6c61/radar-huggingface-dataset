# zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx-lora

## Resumen

`zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx-lora` es un adaptador LoRA en formato MLX sobre el modelo base cuantizado a 4 bits `mlx-community/Qwen3.5-9B-OptiQ-4bit`. Su tarea es extraer la pregunta o preguntas originales del solicitante a partir del texto de respuesta de una consulta tributaria turca (vergi özelgeleri) y devolver un JSON en turco con el esquema `{"soru_sayisi": 1, "sorular": ["..."]}`. Lo publica el usuario zeynepbkn01 bajo licencia Apache 2.0.

El adaptador se entrenó con 2.000 documentos de consultas tributarias turcas (500 ejemplos iniciales etiquetados a mano más seis lotes secuenciales de 250 documentos) mediante LoRA con rango 8, escala 16 y 16 capas en las proyecciones de atención. El checkpoint publicado corresponde al paso 1.500 y es exactamente el evaluado en los resultados reportados. En un conjunto de prueba fijo de 200 documentos, el adaptador alcanza una métrica compuesta (COMPOSITE) de 94,35 frente a 67,80 del modelo base sin ajustar.

Es relevante ahora porque demuestra un caso de ajuste fino especializado en un dominio jurídico-administrativo muy concreto (extracción estructurada de preguntas en consultas tributarias turcas) ejecutable en Apple Silicon mediante MLX, con una evaluación reproducible y una comparación explícita frente a la versión fusionada del modelo, que obtiene resultados inferiores (F1 de tokens 82,1 frente a 87,4 del adaptador en una comprobación interna de 20 documentos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (modelo base cuantizado a 4 bits en MLX) |
| Parámetros totales | No disponible para el adaptador; el adaptador pesa 11,8 MB en `adapters.safetensors`; el modelo base es Qwen3.5-9B |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible; la inferencia de referencia recorta la entrada a 4.000 caracteres y usa `max_tokens=3584` |
| Tipos de cuantización | Modelo base cuantizado a 4 bits (OptiQ); adaptador en safetensors sin cuantizar |
| Idiomas soportados | Turco (dominio de la tarea); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (LoRA: `adapters.safetensors`) sobre base MLX |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con escala 16 aplicado a 16 capas en las proyecciones de atención del modelo base `mlx-community/Qwen3.5-9B-OptiQ-4bit`, un Qwen3.5-9B convertido a MLX y cuantizado a 4 bits con el esquema OptiQ. El adaptador se carga en tiempo de ejecución sobre el modelo base sin modificar sus pesos.

El entrenamiento utilizó 2.000 documentos de consultas tributarias turcas: un conjunto inicial de 500 ejemplos etiquetados a mano y seis lotes secuenciales de 250 documentos cada uno. El control de calidad de las etiquetas combinó anotaciones humanas con preetiquetas generadas por modelo y una revisión con un flujo de trabajo LLM-as-a-judge basado en Gemma-4-31B-it; un revisor humano inspeccionó los registros y las alertas del juez, corrigió errores, descartó falsos positivos y finalizó las etiquetas de entrenamiento (conjunto T06). El checkpoint seleccionado corresponde al paso 1.500. La evaluación se realizó siempre sobre el mismo conjunto de prueba fijo de 200 documentos sin solapamiento con el entrenamiento.

## Capacidades

- Extracción de preguntas del solicitante y de su número a partir de textos de consultas tributarias turcas.
- Salida estructurada en JSON en turco con el esquema `{"soru_sayisi": N, "sorular": ["..."]}`.
- Aplicación de reglas de conteo de preguntas y de repetición del contexto compartido en cada pregunta, según el prompt de sistema de entrenamiento.
- Generación de texto de propósito general heredada del modelo base Qwen3.5-9B.
- Ejecución en Apple Silicon mediante la librería MLX (`mlx-lm`).
- Generación determinista con `temp=0.0` en el ejemplo de inferencia de referencia.
- Ajuste fino de dominio sobre un corpus jurídico-administrativo turco.

## Casos de uso

- Extracción estructurada de preguntas en consultas tributarias: el modelo devuelve el JSON con el número de preguntas y su texto a partir del párrafo de solicitud (talep paragrafı) o del inicio del texto de la consulta, recortado a 4.000 caracteres como en el entrenamiento.
- Construcción de un conjunto de datos indexable de preguntas y respuestas tributarias: procesar lotes de consultas y almacenar las preguntas extraídas para búsqueda, estadísticas o sistemas de FAQ.
- Enrutamiento y clasificación de consultas: el número de preguntas y su texto permiten asignar cada consulta a un área tributaria concreta o a un nivel de revisión.
- Revisión de calidad de transcripciones o OCR de documentos: extraer la pregunta original y compararla con la indexación previa para detectar errores de segmentación.
- Reproducción de resultados de investigación: cargar el adaptador tal cual sobre el modelo base para replicar las métricas reportadas (COMPOSITE 94,35 en el conjunto de prueba de 200 documentos).
- Prototipado en Apple Silicon: ejecutar el modelo con `mlx-lm` en un Mac para validar la extracción antes de desplegarla en infraestructura mayor.
- Generación de preetiquetas para anotación humana: producir borradores de preguntas extraídas con el prompt de entrenamiento y someterlos a revisión.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto de prueba fijo de 200 documentos con la métrica COMPOSITE definida por el proyecto, que pondera cuatro métricas: ratio de conteo de preguntas (M1, 10 %), F1 de tokens (M2, 15 %), ROUGE-L (M3, 25 %) y similitud semántica (M4, 50 %). El JSON inválido recibe cero.

| Modelo / ronda | Documentos de entrenamiento | COMPOSITE | Cambio frente al base |
|---|---:|---:|---:|
| Qwen3.5-9B-OptiQ-4bit (zero-shot) | 0 | 67,80 | — |
| T00 | 500 | 92,73 | +24,93 |
| T01 | 750 | 93,87 | +26,07 |
| T02 | 1.000 | 92,55 | +24,75 |
| T03 | 1.250 | 93,70 | +25,90 |
| T04 | 1.500 | 93,86 | +26,06 |
| T05 | 1.750 | 94,10 | +26,30 |
| T06 (este adaptador) | 2.000 | 94,35 | +26,55 |

Comparación interna con la versión fusionada: en una comprobación de 20 documentos, el F1 de tokens fue 82,1 para el modelo fusionado frente a 87,4 para este adaptador, con el mismo prompt. COMPOSITE es una métrica definida por el proyecto, no un benchmark estandarizado entre modelos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El modelo base `mlx-community/Qwen3.5-9B-OptiQ-4bit` ocupa aproximadamente 7 GB al descargarse por primera vez.
- El adaptador LoRA pesa 11,8 MB (`adapters.safetensors`).
- Inferencia prevista en Apple Silicon mediante `mlx-lm`; no se proporcionan datos de VRAM ni de memoria unificada concretos.
- No se indican GPU compatibles específicas ni opciones de despliegue distintas de MLX.
- No se proporcionan estimaciones de latencia ni de throughput.
- La inferencia de referencia usa `max_tokens=3584` y `temp=0.0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (`qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx-lora`) | Base Qwen3.5-9B; LoRA de 11,8 MB | No disponible | COMPOSITE 94,35 (conjunto de prueba de 200 documentos) | Apache 2.0 | Hugging Face |
| Versión fusionada (`qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx`) | Base Qwen3.5-9B cuantizado a 4 bits | No disponible | F1 de tokens 82,1 frente a 87,4 del adaptador (20 documentos) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-OptiQ-4bit (base zero-shot) | Qwen3.5-9B cuantizado a 4 bits | No disponible | COMPOSITE 67,80 | No disponible en la información | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad al prompt: es obligatorio usar el prompt de sistema exacto de `system_prompt.txt`; con un prompt más corto o distinto el modelo tiende a omitir el contexto compartido y las puntuaciones caen con brusquedad.
- Dominio muy restringido: está ajustado a textos de consultas tributarias turcas; no se ha evaluado su rendimiento en otros dominios ni en otros idiomas.
- Límite de entrada: el ejemplo de referencia recorta la entrada a 4.000 caracteres, igual que en el entrenamiento.
- La métrica COMPOSITE es definida por el proyecto y no es un benchmark estandarizado entre modelos.
- El adaptador debe cargarse sobre el modelo base `mlx-community/Qwen3.5-9B-OptiQ-4bit`; no es un modelo autónomo en una sola carpeta.
- La versión fusionada requetiza los pesos a 4 bits y obtiene resultados inferiores según la comprobación interna reportada.
- Riesgo de alucinación y sesgos: no se reportan análisis específicos en la información disponible.
- Los datos de licencia del modelo base Qwen3.5 no se detallan en la información proporcionada; el adaptador declara Apache 2.0.
- El repositorio no tiene descargas ni likes registrados en la información disponible, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx-lora
- Versión fusionada: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Resultados de búsqueda web: los enlaces devueltos no guardan relación con el modelo (contenido sobre preguntas para Instagram); no se incluyen como referencias técnicas.
