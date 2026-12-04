# Qasimrasheed/swedish-grammaticality-bert

## Resumen

Swedish grammaticality BERT es un modelo de clasificación de texto derivado de KB-BERT (`KBLab/bert-base-swedish-cased`) y ajustado por Qasimrasheed para puntuar la corrección gramatical de textos en sueco. Convierte una tarea tradicionalmente evaluada por anotadores humanos en una puntuación continua, entrenándose sobre 1.792 pares de frases de aprendices y sus correcciones procedentes del corpus DaLAJ, más 199 pares adicionales empleados para seleccionar el checkpoint y calibrar las puntuaciones.

El modelo resuelve un problema concreto: la evaluación automática de la calidad lingüística en sueco, especialmente útil en entornos educativos, sistemas de corrección y herramientas de aprendizaje de lenguas. Su arquitectura es un transformer encoder BERT de 124,7 millones de parámetros, con un tamaño de repositorio de 0,5 GB y pesos en formato safetensors.

Es relevante por su especialización: a diferencia de los correctores genéricos multilingües, está ajustado específicamente sobre errores reales de aprendices de sueco y ofrece una calibración explícita de las puntuaciones. No obstante, su alcance es acotado: solo sueco, entrenamiento sobre frases cortas y un rango de salida limitado (aproximadamente 0,43 a 0,89), lo que restringe su capacidad para discriminar entre correcciones muy malas o muy buenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (KB-BERT base) |
| Parametros totales | 124.692.482 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo base BERT, típicamente 512 tokens; no confirmado en la información) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el repo) |
| Idiomas soportados | sueco (sv) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `KBLab/bert-base-swedish-cased`, un BERT base preentrenado en sueco por el laboratorio KBLab (Biblioteca Nacional de Suecia). Sobre esa base se aplicó un ajuste fino supervisado para una tarea de clasificación/regresión que produce una puntuación de gramaticalidad. El conjunto de entrenamiento son 1.792 pares de frases de aprendices y sus correcciones, extraídos de DaLAJ, un corpus de errores de aprendices de sueco. Se reservaron 199 pares separados para seleccionar el checkpoint y calibrar las puntuaciones finales.

La innovación técnica destacable no está en la arquitectura, sino en el pipeline de puntuación: el repositorio del proyecto incluye un script `predict.py` que aplica una calibración definida en `scoring.json` y promedia predicciones sobre ventanas solapadas para textos largos. No se documenta el uso de RLHF, DPO ni decodificación especulativa; se trata de un ajuste supervisado clásico sobre un encoder.

## Capacidades

- Puntuación de gramaticalidad de texto en sueco, devolviendo un valor continuo calibrado.
- Procesamiento de textos largos mediante ventanas solapadas y promedio de predicciones.
- Detección implícita de errores gramaticales y de estilo propios de aprendices de sueco.
- Clasificación de texto (pipeline `text-classification` en Transformers).
- Compatible con Text Embeddings Inference y endpoints (según tags del repo).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al sueco; no se documenta transferencia a otras lenguas.

## Casos de uso

- Corrección automática en plataformas de aprendizaje de sueco: el modelo puntúa la gramaticalidad de las respuestas de los estudiantes y permite priorizar las frases que requieren revisión humana, usando la calibración de `scoring.json` para obtener valores comparables.
- Evaluación de ejercicios en cursos de sueco como segunda lengua: integrado en un pipeline de corrección, asigna una puntuación objetiva a cada frase y reduce el volumen de revisión manual.
- Filtrado de calidad en corpus de aprendices: al procesar grandes colecciones de textos, la puntuación permite descartar o marcar muestras con baja corrección gramatical antes de usarlas en otros entrenamientos.
- Herramientas de escritura asistida para hablantes no nativos: el modelo actúa como señal de alerta cuando una frase cae por debajo de un umbral de gramaticalidad, disparando sugerencias de revisión.
- Investigación en adquisición de segundas lenguas: permite analizar la evolución de la corrección gramatical en producciones de aprendices a lo largo del tiempo con una métrica cuantitativa reproducible.
- Control de calidad en generación de texto en sueco: como filtro posterior a un modelo generativo, descarta salidas con puntuaciones bajas antes de publicarlas o enviarlas a un usuario.
- Moderación de contenido lingüístico en foros o comunidades: detecta textos mal formados o de baja calidad para etiquetarlos, aunque con las limitaciones de rango descritas.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Correlación de Spearman | 0,811 | 120 ejemplos públicos de tareas |
| ROC-AUC | 0,975 | 120 ejemplos públicos de tareas |
| Throughput | 81 textos por minuto | CPU Intel Core i5-8350U, incluyendo carga del modelo |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124,7 M de parámetros); aproximadamente 0,25-0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: Transformers, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; también es viable en CPU pura.
- Latencia y throughput: 81 textos por minuto en un Intel Core i5-8350U en CPU, incluyendo la carga del modelo; en GPU el throughput sería sustancialmente mayor, aunque no se documenta una cifra concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swedish grammaticality BERT (este modelo) | 124,7 M | no disponible | Puntuación de gramaticalidad en sueco | CC-BY-4.0 | Hugging Face |
| KBLab/bert-base-swedish-cased | ~124 M | no disponible | Modelo base de lenguaje sueco | no disponible en la información | Hugging Face |
| Correctores multilingües genéricos (p. ej. modelos de corrección gramatical multilingües) | variable | variable | Corrección gramatical multilingüe | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre frases cortas de aprendices; puede degradarse en textos largos o de registro formal.
- Rango de puntuación limitado (aproximadamente 0,43 a 0,89), lo que impide distinguir correcciones muy malas o muy buenas.
- Solo cubre sueco; no se documenta soporte para otras lenguas.
- Sin datos publicados sobre sesgos demográficos o de registro; el corpus DaLAJ puede introducir sesgos hacia el estilo de los aprendices.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de calibración incorrecta fuera de la distribución de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos del corpus DaLAJ y del modelo base.
- El uso requiere el script `predict.py` y `scoring.json` del repositorio del proyecto para aplicar la calibración; usarlo directamente con el pipeline de Transformers sin esa calibración puede dar puntuaciones no comparables.
- Solo 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria independiente.
- Fecha de creación indicada como 2026-12-04, lo que debe verificarse antes de citarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qasimrasheed/swedish-grammaticality-bert
- Modelo base: https://huggingface.co/KBLab/bert-base-swedish-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/Qasimrasheed/swedish-dalaj-grammar-pairs
- Corpus DaLAJ (referencia del dataset original): no disponible en la información proporcionada.
