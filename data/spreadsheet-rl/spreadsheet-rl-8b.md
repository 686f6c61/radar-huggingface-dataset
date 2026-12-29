# Spreadsheet-RL/Spreadsheet-RL-8B

## Resumen

Spreadsheet-RL-8B es un checkpoint de 8.190.735.360 parametros obtenido mediante post-entrenamiento con aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla el proyecto Spreadsheet-RL y esta orientado a tareas realistas de hoja de calculo (Microsoft Excel): edicion de libros, generacion y correccion de formulas, ejecucion de codigo y razonamiento multi-turno con herramientas nativas de hoja de calculo.

El modelo no es un chat genérico: ha sido entrenado con GRPO y recompensas basadas en resultados dentro de Spreadsheet Gym, un entorno con Microsoft Excel 365, ejecucion de codigo en SandboxFusion y evaluacion de rangos de respuesta mediante tres comprobaciones (valores, presencia de formulas y colores RGB de relleno y fuente). Su relevancia actual radica en que el articulo ha sido aceptado como poster en ICLR 2027 y en que el codigo y el conjunto de datos verificado se publicaron el 28 de diciembre de 2026.

Se distribuye con licencia Apache-2.0, heredada del modelo base, y esta pensado para usarse junto al arnes de agente y al conjunto de herramientas del proyecto. Cargarlo como un modelo de chat convencional permite inspeccionarlo, pero no reproduce los resultados reportados sin Spreadsheet Gym y su pipeline de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3-8B); detalles internos de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; durante el entrenamiento RL se emplean limites de prompt de 4.096 tokens y de respuesta de 27.648 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8,19 mil millones de parametros, y se post-entrena con GRPO con regularizacion KL frente a un modelo de referencia congelado y coeficiente 0,001 (KL de baja varianza). La tasa de recorte (clip ratio) es 0,2 y el checkpoint publicado corresponde al paso 35, con evaluaciones cada 7 pasos. El optimizador es AdamW con tasa de aprendizaje 1e-6, weight decay 0,01 y recorte de gradiente de 1,0; las actualizaciones del actor usan mini-batch de 64 con dimensionamiento dinamico.

El bucle de RL se ejecuta en Spreadsheet Gym: un entorno multi-turno de Microsoft Excel 365 con herramientas nativas de hoja de calculo, ejecucion de codigo en SandboxFusion y un servicio asincrono de recalculo y recompensa en Excel. Las recompensas se calculan a partir de resultados y evaluacion de rangos de respuesta con tres comprobaciones. La configuracion de muestreo es temperatura 0,6, top-p 0,95 y top-k 20. Cada paso procesa 128 tareas con 8 rollouts por tarea (1.024 rollouts por paso), con topes de 20 turnos del asistente, 20 turnos del usuario y 8.192 tokens por respuesta de herramienta. El entrenamiento se ejecuto en 2 nodos con 4 GPU cada uno. Los datos provienen del split de entrenamiento de ExcelForum, con la variante Spreadsheet-RL-Verified recomendada por estar filtrada contra PII y descontaminada.

## Capacidades

- Generacion de texto y razonamiento multi-turno orientado a tareas de hoja de calculo.
- Manipulacion de libros de Excel mediante herramientas nativas del entorno Spreadsheet Gym.
- Generacion, inspeccion y correccion de formulas, con recalculo real en Excel 365.
- Ejecucion de codigo en sandbox (SandboxFusion) para calculos y automatizacion.
- Uso de herramientas (tool calling) y comportamiento de agente con hasta 20 turnos del asistente y 20 del usuario por episodio.
- Razonamiento multi-paso con recompensas basadas en el resultado final sobre rangos de respuesta.
- Capacidad multilingue limitada al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni un modo de pensamiento explicito propio; el checkpoint se complementa con el arnes de Spreadsheet-RL.

## Casos de uso

- Generacion de formulas de Excel: el modelo produce formulas por rango o celda y el bucle de recalculo verifica su resultado antes de devolver la respuesta, lo que reduce errores de sintaxis y referencias.
- Automatizacion de informes: dada una plantilla, el agente escribe valores, formulas y formato (incluidos colores de relleno y fuente, que se evaluan en las tres comprobaciones) para construir reportes reproducibles.
- Limpieza y normalizacion de hojas: puede ejecutar codigo en sandbox para deduplicar registros, transformar fechas y consolidar tablas antes de aplicar cambios al libro.
- Asistencia en auditoria de libros existentes: inspecciona rangos concretos, detecta inconsistencias entre valores y formulas y propone correcciones verificadas por recalculo.
- Educacion y soporte de usuarios de Excel: conversaciones multi-turno sobre por que una formula falla, con evaluacion del comportamiento real en el libro.
- Evaluacion de agentes como referencia: con el conjunto Spreadsheet-RL-Verified y SpreadsheetBench permite medir y comparar agentes de hoja de calculo en un entorno reproducible.
- Pipelines de validacion en CI: integrado con el codigo del proyecto, sirve para regresiones de rendimiento (pasos RL, semillas multiples) antes de desplegar nuevos checkpoints.

## Benchmarks y rendimiento

| Benchmark | Qwen3-8B base | + arnes de agente y herramientas completas | Spreadsheet-RL-8B (paso 35) |
|---|---:|---:|---:|
| SpreadsheetBench Pass@1 | 15,9 | 16,8 | 22,3 |
| Domain-Spreadsheet Pass@1 | no disponible | 5,0 | 11,8 |

El paso 35 mejora en 5,5 puntos porcentuales sobre el resultado previo al RL con arnes completo en SpreadsheetBench (16,8 a 22,3) y en 6,8 puntos en Domain-Spreadsheet (5,0 a 11,8). El modelo 4B de la misma familia, entrenado sobre Qwen3-4B-Thinking-2507, obtiene 19,3 antes del RL y 23,4 despues, por lo que supera al 8B en ambos regimes; el autor advierte que esto combina diferencia de tamano y diferencia de generacion del checkpoint base y no debe interpretarse como un escalado controlado de parametros.

## Requisitos de hardware

- VRAM estimada: no disponible como dato oficial. Con 8,19 mil millones de parametros, la inferencia en bf16/fp16 requiere aproximadamente 16-17 GB de pesos mas memoria para activaciones y KV cache, que crece con el contexto efectivo.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegues con contexto largo; el entrenamiento del checkpoint se ejecuto en 2 nodos de 4 GPU.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado; se necesita cuantizacion de 8 o 4 bits para contextos amplios, pero no se publican variantes cuantizadas.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference y endpoints compatibles segun los tags; vLLM, llama.cpp y Ollama no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado SpreadsheetBench Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spreadsheet-RL-8B (paso 35) | 8,19 B | no disponible | 22,3 | Apache-2.0 | Hugging Face (repo publico) |
| Spreadsheet-RL-4B | no disponible | no disponible | 23,4 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible | 15,9 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 | no disponible | no disponible | 19,3 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint depende del arnes y del entorno de herramientas: sin Spreadsheet Gym, el conjunto de herramientas y el pipeline de recompensa, los resultados reportados no son reproducibles.
- Solo se declara soporte de ingles; otras lenguas no estan evaluadas.
- El modelo 8B rinde por debajo del 4B de la misma familia, por lo que la eleccion debe basarse en la evaluacion del arnes completo y no solo en el tamano.
- Riesgo de alucinacion en referencias de celdas y formulas cuando se usa fuera del bucle de recalculo; la verificacion en Excel es parte del diseno.
- La licencia Apache-2.0 permite uso comercial, pero el uso de Microsoft Excel 365 y SandboxFusion en el entorno de evaluacion puede tener condiciones propias, no detalladas en la informacion proporcionada.
- El conjunto original se sustituye por Spreadsheet-RL-Verified (filtrado contra PII y descontaminado); no se recomienda usar el original para entrenar o evaluar de forma comparativa.
- No se proporcionan datos de contexto maximo efectivo, cuantizaciones oficiales ni cifras de latencia, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spreadsheet-RL/Spreadsheet-RL-8B
- Pagina del proyecto: https://spreadsheet-rl.github.io/
- Articulo en OpenReview (ICLR 2027): https://openreview.net/forum?id=XXce8BsDpV
- arXiv: https://arxiv.org/abs/2605.22642
- HF Papers: https://huggingface.co/papers/2605.22642
- Conjunto verificado: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL-Verified
- Conjunto original: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL
- Modelo 4B: https://huggingface.co/Spreadsheet-RL/Spreadsheet-RL-4B
- Codigo: https://github.com/Spreadsheet-RL/Spreadsheet-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Base del 4B: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
