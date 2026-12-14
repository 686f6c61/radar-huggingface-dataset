# shahils/GT-MHA

## Resumen

GT-MHA (Group-Transformed Multi-Head Attention) es una propuesta de mecanismo de atención que transforma grupos de cabezas de atención manteniendo la estructura multi-cabeza. El repositorio, publicado por el usuario shahils, no distribuye un modelo generativo listo para uso en producción, sino un conjunto de checkpoints BERT-Base preentrenados con distintos mecanismos de atención para permitir comparaciones controladas: MHA estándar, GQA, MQA, Collaborative MHA y dos variantes de GT-MHA (exact y residual).

El objetivo es doble. Por un lado, evaluar si GT-MHA puede igualar o superar a la atención multi-cabeza estándar con menos parámetros. Por otro, ofrecer artefactos reproducibles: cada checkpoint incluye pesos, configuración, tokenizador, estado del entrenador, del optimizador, del planificador y del generador aleatorio, lo que permite reanudar el entrenamiento de forma exacta. Se incluyen además checkpoints de TinyStories-v2 para comparar en un dominio de lenguaje sencillo.

La relevancia actual es metodológica: en un momento en el que abundan variantes de atención eficiente, el repositorio aporta una comparación con presupuesto de ajuste fino igualado y evaluación en el servidor oficial de GLUE, algo poco habitual en propuestas de atención. La licencia es Apache 2.0 y el repositorio ocupa 129 GB, lo que refleja la inclusión de estados de entrenamiento completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder estilo BERT-Base con variantes de atención: MHA, GQA, MQA, Collaborative MHA, GT-MHA exact y GT-MHA residual |
| Parametros totales | 96,128,826 (GT-MHA exact y residual); 109,514,298 (MHA); 100,064,826 (GQA); 96,521,274 (MQA); 96,530,490 (Collaborative MHA) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-Base suele usar 512 tokens, pero no se confirma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BERT-Base); checkpoints TinyStories en .pt |

## Arquitectura y entrenamiento

La arquitectura base es un encoder transformer tipo BERT-Base con objetivo de modelado de lenguaje enmascarado (masked language modeling). La contribución central, GT-MHA, aplica una transformación sobre grupos de cabezas de atención conservando la estructura multi-cabeza, y se ofrece en dos formulaciones: exacta y residual. El repositorio incluye como líneas base MHA estándar, GQA con cuatro cabezas clave-valor, MQA y Collaborative MHA con proyecciones query-key compartidas.

El preentrenamiento se realizó hasta el paso 100000 en los checkpoints BERT-Base, con semillas distintas por variante (44 para MHA y GT-MHA residual, 42 para GQA, MQA y GT-MHA exact, 43 para Collaborative MHA). Las pérdidas de validación más bajas registradas fueron 2.0972 (MHA), 2.1450 (GQA), 2.2177 (MQA), 2.1196 (Collaborative MHA), 2.1428 (GT-MHA exact) y 2.0961 (GT-MHA residual). En TinyStories-v2, con aproximadamente 124-152 millones de parámetros según variante y paso 250000, GT-MHA residual obtuvo la mejor pérdida de validación (0.2907) frente a MHA (0.2945), GQA (0.2958), Collaborative MHA (0.2971), GT-MHA quad (0.2939), GT-MHA exact (0.2942) y MQA (0.3022).

El protocolo de ajuste fino para GLUE es explícito: barrido de tasas de aprendizaje por tarea con tamaño de lote efectivo 128 y valores {2e-5, 3e-5, 5e-5}; cuatro épocas para MNLI, QNLI, SST-2 y QQP, y ocho para CoLA, MRPC, STS-B y RTE. La selección se hizo por métrica primaria media en validación sobre semillas 42-44, con confirmación en 45 y 46. WNLI se excluyó del barrido por su reducido y adversario conjunto de validación, usando una configuración fija común. No se menciona RLHF ni DPO, lo cual es coherente con un encoder de modelado enmascarado.

## Capacidades

- Modelado de lenguaje enmascarado: predicción de tokens ocultos, uso previsto como base para ajuste fino.
- Clasificación de secuencias y pares de secuencias: validado en las ocho tareas de GLUE (CoLA, SST-2, MRPC, STS-B, QQP, MNLI, QNLI, RTE) más WNLI.
- Regresión semántica: STS-B con correlación de Pearson y Spearman.
- Inferencia de lenguaje natural: MNLI y RTE.
- Similitud y paráfrasis: MRPC y QQP.
- Comparación controlada de mecanismos de atención: el repositorio sirve como banco de pruebas reproducible.
- Reanudación exacta de entrenamiento: los checkpoints incluyen estados de optimizador, planificador y RNG.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre mecanismos de atención: usar los seis checkpoints BERT-Base como línea base controlada para medir el efecto de GT-MHA frente a MHA, GQA, MQA y Collaborative MHA con el mismo protocolo de evaluación.
- Ajuste fino para clasificación de texto: partir del checkpoint GT-MHA residual y ajustar en tareas de clasificación con pocas etiquetas, aprovechando que iguala a MHA con unos 13,4 millones de parámetros menos (72,658,179 frente a 86,043,651 excluyendo embeddings).
- Análisis de similitud semántica: ajustar para STS-B o pares de frases en sistemas de deduplicación de contenidos y búsqueda semántica.
- Detección de paráfrasis y duplicados: ajuste en MRPC o QQP para moderación de contenidos o agrupación de incidencias en soporte técnico.
- Filtrado de textos por aceptabilidad gramatical: ajuste en CoLA para preprocesado de corpus y control de calidad de datos antes de entrenar modelos mayores.
- Reproducción de experimentos: reanudar el preentrenamiento desde los estados guardados para verificar resultados o extender el número de pasos con las mismas condiciones aleatorias.
- Estudio de eficiencia paramétrica: comparar curvas de pérdida de validación por número de parámetros entre variantes usando los checkpoints de TinyStories-v2.

## Benchmarks y rendimiento

Resultados en el servidor oficial de GLUE (escala 0-100, evaluación del 29 de agosto de 2026):

| Tarea | Metrica | MHA | GQA | Collaborative MHA | GT-MHA residual |
|---|---|---:|---:|---:|---:|
| CoLA | Matthews correlation | 28.0 | 29.0 | 30.8 | 31.5 |
| SST-2 | Accuracy | 88.2 | 87.4 | 88.4 | 89.2 |
| MRPC | F1 / Accuracy | 81.9 / 73.7 | 81.4 / 74.6 | 78.0 / 68.0 | 79.1 / 69.7 |
| STS-B | Pearson / Spearman | 78.4 / 76.9 | 76.3 / 74.6 | 73.1 / 71.2 | 77.5 / 76.0 |
| QQP | F1 / Accuracy | 68.1 / 87.5 | 67.9 / 87.4 | 66.7 / 86.9 | 68.3 / 87.5 |
| MNLI | Matched / Mismatched | 77.7 / 76.7 | 76.9 / 75.8 | 75.4 / 74.4 | 77.7 / 76.9 |
| QNLI | Accuracy | 86.1 | 85.5 | 85.5 | 86.3 |
| RTE | Accuracy | 54.7 | 58.2 | 53.7 | 56.3 |
| WNLI | Accuracy | 65.1 | 65.1 | 65.1 | 65.1 |
| GLUE oficial | Agregado | 70.3 | 70.3 | 68.9 | 70.5 |

Pérdida de validación en preentrenamiento BERT-Base (paso 100000):

| Variante | Semilla | Parametros | Eval loss |
|---|---:|---:|---:|
| MHA | 44 | 109,514,298 | 2.0972 |
| GQA | 42 | 100,064,826 | 2.1450 |
| MQA | 42 | 96,521,274 | 2.2177 |
| Collaborative MHA | 43 | 96,530,490 | 2.1196 |
| GT-MHA exact | 42 | 96,128,826 | 2.1428 |
| GT-MHA residual | 44 | 96,128,826 | 2.0961 |

Pérdida de validación en TinyStories-v2 (paso 250000):

| Variante | Parametros | Eval loss |
|---|---:|---:|
| MQA | 128,509,952 | 0.3022 |
| GQA | 133,228,544 | 0.2958 |
| Collaborative MHA | 128,522,240 | 0.2971 |
| MHA | 152,102,912 | 0.2945 |
| GT-MHA exact | 124,581,056 | 0.2942 |
| GT-MHA quad | 124,581,056 | 0.2939 |
| GT-MHA residual | 124,581,056 | 0.2907 |

## Requisitos de hardware

- VRAM para inferencia: un BERT-Base de unos 96-110 millones de parámetros en fp32 ocupa aproximadamente 0,4 GB de pesos; en fp16 alrededor de 0,2 GB. Con activaciones y overhead de runtime, un lote pequeño cabe holgadamente en 2-4 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más es suficiente; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 y H100 funcionan sin problema. Para ajuste fino con lotes grandes conviene 16-24 GB.
- GPU de consumo: sí, cabe en GTX 1660, RTX 3050 y superiores.
- Despliegue: transformers con PyTorch, Text Embeddings Inference para embeddings, ONNX Runtime, o exportación a GGUF con llama.cpp aunque el soporte de BERT en llama.cpp es limitado. vLLM y TGI están orientados a decodificadores generativos y no son la vía natural para este encoder.
- Almacenamiento: el repositorio completo ocupa 129 GB por incluir estados de entrenamiento, optimizador y checkpoints múltiples; para inferencia basta descargar el subdirectorio de la variante concreta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE oficial | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| GT-MHA residual (este repo) | 96,128,826 | no disponible | 70.5 | Apache 2.0 | Hugging Face |
| MHA baseline (este repo) | 109,514,298 | no disponible | 70.3 | Apache 2.0 | Hugging Face |
| GQA baseline (este repo) | 100,064,826 | no disponible | 70.3 | Apache 2.0 | Hugging Face |
| Collaborative MHA (este repo) | 96,530,490 | no disponible | 68.9 | Apache 2.0 | Hugging Face |

La comparación relevante es interna al repositorio, ya que todas las variantes comparten tokenizador, datos y protocolo de ajuste. GT-MHA residual alcanza la mayor puntuación agregada de GLUE (70.5) con 72,658,179 parámetros excluyendo embeddings, frente a 86,043,651 de MHA. No se dispone de comparación con BERT-Base original de Google ni con otros encoders en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni un asistente conversacional: es un encoder de modelado enmascarado pensado para ajuste fino supervisado.
- El tamaño del repositorio (129 GB) incluye estados de entrenamiento; descargar todo es innecesario para inferencia y costoso en ancho de banda.
- Las diferencias en GLUE entre GT-MHA residual y MHA son pequeñas (70.5 frente a 70.3) y podrían no ser estadísticamente significativas con una sola semilla por tarea en el envío final.
- En MRPC y STS-B, MHA supera a GT-MHA residual, lo que indica que la ventaja no es uniforme por tarea.
- La semilla del checkpoint GT-MHA residual (44) difiere de la de GT-MHA exact (42), lo que introduce un factor de confusión en comparaciones directas entre ambas formulaciones.
- Riesgo de sesgos y alucinación: no evaluado en la información proporcionada; al ser un encoder BERT-Base entrenado con corpus no especificado, hereda los sesgos de dichos datos.
- Idiomas soportados no documentados; no se debe asumir multilingüismo.
- No se documentan límites de contexto, aunque el uso típico de BERT-Base es de 512 tokens.
- Para uso comercial, la licencia Apache 2.0 es permisiva, pero conviene verificar la procedencia de los datos de preentrenamiento, no detallada.
- Los resultados de GLUE corresponden a un servidor oficial con fecha de 2026; la reproducibilidad depende de los estados guardados, no de un pipeline público de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shahils/GT-MHA
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
