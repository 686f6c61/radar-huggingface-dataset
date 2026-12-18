# svyatoslavna/dele_model

## Resumen

`svyatoslavna/dele_model` es un modelo de clasificación de texto obtenido mediante fine-tuning de `distilbert/distilbert-base-multilingual-cased`, un transformer encoder destilado y multilingüe de la familia DistilBERT. Lo publica el usuario svyatoslavna en Hugging Face bajo licencia Apache 2.0 y está pensado para tareas de clasificación supervisada, presumiblemente relacionadas con el examen DELE de español (el nombre del repositorio sugiere ese dominio, aunque la model card no lo confirma).

El modelo cuenta con 135.326.210 parámetros (el tamaño nominal de DistilBERT multilingual base) y se distribuye en formato safetensors dentro de un repositorio de 3,8 GB. No es un modelo generativo: no produce texto libre, sino etiquetas de clase sobre una secuencia de entrada. Su relevancia es limitada fuera del caso de uso concreto para el que fue entrenado, dado que el autor no documenta el dataset, las etiquetas ni el esquema de clasificación.

La información pública es muy escasa: la model card fue generada automáticamente por el Trainer de Hugging Face, contiene secciones sin completar ("More information needed") y no incluye resultados de benchmarks en el model-index. Cualquier evaluación externa debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT) |
| Parametros totales | 135.326.210 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (valor estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el repo) |
| Idiomas soportados | no disponible (el modelo base es multilingüe con vocabulario cased) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de DistilBERT: un transformer encoder de 6 capas con 768 dimensiones ocultas y 12 cabezas de atención, obtenido por destilación de conocimiento de BERT-base multilingual-cased. Sobre esa base se añade una cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`) con el número de clases definido por el autor, que no se especifica en la documentación.

El fine-tuning se realizó con el Trainer de Hugging Face usando los siguientes hiperparámetros: learning rate 2e-5, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 2 épocas. El conjunto de entrenamiento tenía un tamaño muy reducido: 24 pasos totales con batch 16 implican aproximadamente 192 ejemplos de entrenamiento. La evolución reportada es de loss 0,4395 y accuracy 0,9792 en la época 1, y loss 0,2847 y accuracy 1,0 en la época 2. No se documenta el dataset, su composición, el número de clases ni si hubo validación independiente.

## Capacidades

- Clasificación de texto por secuencia (pipeline `text-classification`).
- Inferencia multilingüe potencial, heredada del tokenizador y vocabulario cased de DistilBERT multilingual.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento ni etiquetas think.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face según los tags del repositorio.

## Casos de uso

- Clasificación de nivel o categoría en exámenes de español (DELE): si el modelo fue entrenado con etiquetas de nivel (A1-C2) o de tarea, podría usarse para etiquetar automáticamente respuestas o redacciones de candidatos, siempre que se valide contra un conjunto independiente.
- Filtrado y enrutado de textos en pipelines de datos: con 135 M de parámetros y contexto de 512 tokens, es adecuado para clasificar grandes volúmenes de documentos cortos en un servidor CPU o una GPU modesta.
- Moderación o triaje de contenido en español: como clasificador binario o multiclase sobre fragmentos cortos, puede integrarse en un pipeline previo a un modelo generativo para descartar entradas irrelevantes.
- Anotación asistida en proyectos de investigación: para preetiquetar corpus y reducir el trabajo manual, con revisión humana posterior dado el riesgo de sobreajuste.
- Servicio de inferencia ligero con Text Embeddings Inference: el tag `text-embeddings-inference` indica compatibilidad con el servidor de TEI, útil para desplegar clasificación de baja latencia en contenedores.
- Prototipado docente o de evaluación interna: por su tamaño reducido y licencia Apache 2.0, sirve como ejemplo reproducible de fine-tuning de DistilBERT en un entorno formativo.

## Benchmarks y rendimiento

El model-index del autor está vacío (`results: []`). Los únicos datos reportados son los de la model card durante el entrenamiento:

| Metrica | Valor | Epoca |
|---|---|---|
| Validation loss | 0,4395 | 1 |
| Accuracy | 0,9792 | 1 |
| Validation loss | 0,2847 | 2 |
| Accuracy | 1,0 | 2 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La accuracy de 1,0 debe interpretarse con cautela: con ~192 ejemplos de entrenamiento y sin documentar el conjunto de evaluación, es compatible con un conjunto de validación muy pequeño o con fuga de datos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 540 MB para los pesos (135 M × 4 bytes) más overhead de activaciones; en fp16 alrededor de 270 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para producción de alto throughput: T4, L4, A10G o A100; para lotes pequeños basta CPU con AVX2.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (tag `text-embeddings-inference`), ONNX Runtime y servidores de inferencia compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la documentación; para un modelo de 135 M en GPU moderna se espera del orden de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svyatoslavna/dele_model | 135 M | 512 (estándar DistilBERT) | Clasificación de texto | Apache 2.0 | Hugging Face |
| distilbert/distilbert-base-multilingual-cased | 135 M | 512 | Modelo base multilingüe | Apache 2.0 | Hugging Face |
| bert-base-multilingual-cased | 178 M | 512 | Modelo base multilingüe | Apache 2.0 | Hugging Face |
| xlm-roberta-base | 278 M | 512 | Modelo base multilingüe | MIT | Hugging Face |

La comparación se limita a modelos base de la misma familia, ya que no se conocen alternativas públicas específicas para clasificación de exámenes DELE. Frente a `distilbert-base-multilingual-cased`, este modelo añade una cabeza de clasificación entrenada, pero carece de documentación sobre el dominio y las etiquetas. `bert-base-multilingual-cased` y `xlm-roberta-base` ofrecen mejor rendimiento base en tareas multilingües según la literatura, a cambio de mayor tamaño.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el dominio exacto, el número de clases, el idioma de las etiquetas y la procedencia de los datos.
- Tamaño de entrenamiento muy reducido (~192 ejemplos, 24 pasos): alto riesgo de sobreajuste y de que la accuracy de 1,0 no se generalice.
- Sin conjunto de evaluación independiente ni benchmarks publicados; no hay evidencia de rendimiento fuera del conjunto de validación del propio autor.
- Riesgo de sesgos heredados de DistilBERT multilingual y del corpus de fine-tuning, no evaluados.
- Contexto limitado a 512 tokens: no apta para documentos largos sin troceado previo.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento o agentes.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento puede plantear dudas sobre la procedencia de los datos.
- El repositorio ocupa 3,8 GB, muy por encima de lo esperado para 135 M de parámetros, lo que sugiere artefactos de entrenamiento (checkpoints, optimizer states) incluidos; conviene revisar el contenido antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/svyatoslavna/dele_model
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
