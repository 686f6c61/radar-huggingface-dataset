# zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx

## Resumen

El modelo `zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx` es un ajuste fino en formato MLX de Qwen3.5-9B orientado a una tarea muy concreta: extraer la pregunta o preguntas originales del solicitante a partir de textos de resoluciones tributarias turcas (vergi özelgeleri). Devuelve un JSON en turco con el esquema `{"soru_sayisi": N, "sorular": ["..."]}`, lo que lo hace directamente consumible por pipelines de anotación, búsqueda o triaje documental. Lo publica el usuario zeynepbkn01 y se distribuye con licencia Apache 2.0.

El punto de partida es `mlx-community/Qwen3.5-9B-OptiQ-4bit`, un Qwen3.5 de 9.000 millones de parámetros convertido a MLX y cuantizado a 4 bits con OptiQ. El ajuste se realizó con LoRA sobre 2.000 documentos etiquetados por humanos y revisados con un flujo de LLM-as-a-judge (Gemma-4-31B-it) más auditoría humana. El checkpoint publicado (step 1.500) está fusionado en el modelo base y re-cuantizado a 4 bits, por lo que los pesos finales difieren ligeramente de los evaluados.

Su relevancia práctica es doble: por un lado, demuestra un flujo de anotación iterativo con control de calidad humano para un dominio legal muy específico; por otro, ofrece un extractor listo para Apple Silicon que pasa de 67,80 a 94,35 en la métrica COMPOSITE definida por el proyecto sobre un conjunto de test fijo de 200 documentos. No obstante, la métrica es propia del proyecto y no un benchmark estandarizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste LoRA fusionado y cuantizado en MLX |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (OptiQ, formato MLX) |
| Idiomas soportados | Turco (tarea); capacidades multilingües del base no detalladas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 7,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de 9.000 millones de parámetros convertido a MLX y cuantizado a 4 bits con OptiQ por `mlx-community`. Sobre esa base se aplicó un ajuste fino con LoRA cuyo checkpoint seleccionado (step 1.500) se fusionó posteriormente en los pesos del modelo base y se re-cuantizó a 4 bits. El resultado es un único directorio de pesos MLX listo para inferencia en Apple Silicon, sin necesidad de cargar un adaptador separado. El adaptador sin fusionar se publica en un repositorio aparte para reproducir los resultados reportados.

El conjunto de entrenamiento consta de 2.000 documentos de resoluciones tributarias turcas: 500 ejemplos etiquetados manualmente como base, seguidos de seis lotes secuenciales de 250 documentos cada uno. En cada lote, un modelo de la ronda anterior generaba preetiquetas y anotadores humanos producían etiquetas; Gemma-4-31B-it actuaba como juez para marcar posibles errores en ambos lados, y un revisor humano inspeccionaba los 250 documentos, corregía errores confirmados y descartaba falsos positivos antes de fijar las etiquetas de entrenamiento. En el cómputo agregado de los seis lotes, la precisión a nivel de pregunta auditada fue del 81,1 % para las preetiquetas del modelo y del 69,2 % para las etiquetas de anotadores, con una concordancia global del juez Gemma con el revisor humano del 94,9 %.

## Capacidades

- Extracción estructurada de preguntas a partir de respuestas de resoluciones tributarias turcas, con salida JSON de esquema fijo (`soru_sayisi`, `sorular`).
- Recuento del número de preguntas presentes en el documento.
- Repetición del contexto compartido en cada pregunta extraída, según las reglas del prompt de sistema de entrenamiento.
- Generación de texto en turco (idioma de la tarea); el resto de capacidades heredadas del modelo base no están documentadas en la información disponible.
- No se documentan tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción masiva de preguntas en corpus de resoluciones tributarias: procesar lotes de documentos y obtener un JSON normalizado por documento para alimentar bases de datos de consulta.
- Triaje y búsqueda documental: indexar las preguntas extraídas para construir un buscador semántico o por palabras clave sobre resoluciones turcas.
- Anotación asistida: usar el modelo como preetiquetador en flujos de anotación humana, reduciendo el coste de revisión al generar borradores que el anotador valida.
- Revisión de colecciones legales estructuradas: detectar documentos con varias preguntas o con contexto compartido que debe repetirse en cada entrada.
- Pipelines de investigación sobre política tributaria: agregar preguntas recurrentes para estudiar los temas más consultados en las resoluciones.
- Prototipado local en Apple Silicon: ejecutar el extractor íntegramente en un Mac con MLX, sin depender de servicios en la nube, para pruebas de concepto sobre documentos sensibles.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test fijo de 200 documentos etiquetados por humanos, sin solapamiento con entrenamiento. La métrica COMPOSITE es un resumen ponderado definido por el proyecto: ratio de recuento de preguntas (10 %), F1 de tokens (15 %), ROUGE-L (25 %) y similitud semántica (50 %). Un JSON inválido recibe cero.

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

Advertencia del autor: el 94,35 se midió con el modelo base más el adaptador LoRA del step 1.500; los pesos de este repositorio son ese adaptador fusionado y re-cuantizado a 4 bits, por lo que los resultados pueden ser algo inferiores. COMPOSITE es una métrica definida por el proyecto y no un benchmark estandarizado entre modelos.

## Requisitos de hardware

- Inferencia diseñada para Apple Silicon mediante MLX; no se documentan requisitos de VRAM exactos.
- El repositorio ocupa 7,1 GB en disco; el modelo base está cuantizado a 4 bits.
- No se documentan GPU NVIDIA recomendadas ni compatibilidad con CUDA, vLLM, llama.cpp o TGI en la información disponible.
- No se publican estimaciones de latencia ni throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. La única referencia de comparación es el modelo base sin ajustar (Qwen3.5-9B-OptiQ-4bit), que obtiene 67,80 frente a 94,35 en COMPOSITE sobre el mismo conjunto de test, una mejora de +26,55 puntos.

## Limitaciones y advertencias

- Sensibilidad extrema al prompt: el modelo se entrenó con un prompt de sistema específico incluido en el repositorio (`system_prompt.txt`). Con un prompt más corto o distinto, tiende a omitir el contexto compartido y sus puntuaciones caen de forma acusada.
- Los pesos publicados están fusionados y re-cuantizados a 4 bits, por lo que los resultados pueden ser inferiores a los 94,35 reportados; para reproducir las cifras exactas debe usarse el adaptador LoRA separado.
- Dominio muy restringido: solo cubre resoluciones tributarias turcas; no se ha evaluado fuera de ese dominio.
- La métrica COMPOSITE es propia del proyecto y no comparable con benchmarks estándar.
- La salida es una extracción generada por máquina y no constituye asesoramiento legal o fiscal; el autor recomienda revisión humana antes de usarla en contextos legales o tributarios.
- Riesgo de alucinación en la reconstrucción de preguntas y de errores en el recuento de preguntas; el JSON inválido se penaliza con cero en la evaluación.
- Licencia Apache 2.0, que permite uso comercial, siempre que se respeten las obligaciones de atribución.
- El recuento de parámetros (9B) proviene del nombre del modelo base y no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx
- Versión con adaptador LoRA sin fusionar: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx-lora
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
