# paulaliyong/clasificador-muchocine

## Resumen

`paulaliyong/clasificador-muchocine` es un modelo de clasificación de texto en español obtenido mediante fine-tuning supervisado del checkpoint `mrm8488/electricidad-base-discriminator`, un transformer de tipo ELECTRA entrenado originalmente sobre corpus en castellano. El autor, paulaliyong, lo publica como un clasificador binario o multiclase orientado al dominio del cine (a juzgar por el nombre "muchocine", en referencia al conocido corpus de críticas cinematográficas en español). El modelo resuelve la tarea de asignar una etiqueta a un texto de entrada, típicamente análisis de sentimiento o categorización de reseñas.

Con 109.854.725 parámetros (aproximadamente 110 millones, coherente con la configuración base de ELECTRA), el modelo es ligero y apto para inferencia en CPU o GPU de consumo. El repositorio ocupa 0,4 GB y los pesos están en formato safetensors. La model card es la generada automáticamente por el `Trainer` de Hugging Face y no documenta el dataset de entrenamiento, la licencia ni los idiomas soportados, por lo que buena parte de las especificaciones figuran como no disponibles.

La relevancia de este checkpoint es limitada y muy específica: se trata de un experimento de fine-tuning de un modelo base español para una tarea concreta, con métricas de validación altas (accuracy 0,9976) pero sin información sobre el conjunto de evaluación ni sobre su composición, lo que impide valorar su generalización. Es útil como referencia de cómo adaptar ELECTRA en español a clasificación, pero no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base ELECTRA español suele ser 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion post-entrenamiento a int8/fp16 via herramientas estandar) |
| Idiomas soportados | no disponible (el modelo base es de español, no declarado explicitamente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mrm8488/electricidad-base-discriminator`, un ELECTRA base en español. ELECTRA sustituye el enmascaramiento de tokens por una tarea de detección de tokens reemplazados: un generador pequeño produce sustituciones y un discriminador (el modelo que se conserva) aprende a distinguir tokens originales de reemplazados. Esta arquitectura es un transformer encoder denso, eficiente para tareas de clasificación y con un coste de inferencia bajo frente a modelos decoder de tamaño comparable.

El fine-tuning se realizó con el `Trainer` de Transformers durante 3 épocas, con learning rate 5e-05, scheduler lineal, batch de 64, semilla 42 y optimizador AdamW con `fused`. La model card no especifica el dataset de entrenamiento (aparece como "None dataset"), el número de tokens, la composición de los datos ni si hubo técnicas de alineación como RLHF o DPO; al tratarse de una tarea de clasificación supervisada, no se espera RLHF. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Clasificación de texto: asigna una etiqueta a una secuencia de entrada mediante la cabeza de clasificación sobre el token `[CLS]`.
- Análisis de sentimiento o categorización de reseñas: por el nombre del modelo, orientado a críticas de cine en español.
- Inferencia ligera: 110 millones de parámetros permiten ejecución en CPU con latencias bajas.
- Compatible con la librería `transformers` y con `endpoints_compatible`, por lo que puede servirse en Hugging Face Inference Endpoints.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre: es exclusivamente un clasificador.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidades multilingües: no declaradas; el modelo base es de español, pero no se confirma el alcance.

## Casos de uso

- Análisis de sentimiento de reseñas cinematográficas: clasificar críticas de películas en positivas o negativas; el modelo está entrenado para este dominio y su tamaño permite procesar lotes grandes.
- Moderación de comentarios en plataformas de cine: detectar contenido tóxico o fuera de temática en reseñas de usuarios, siempre que se haya entrenado con las etiquetas adecuadas (no confirmado).
- Etiquetado automático de reseñas para sistemas de recomendación: asignar categorías o polaridad a las críticas para alimentar un motor de recomendación basado en contenido.
- Enriquecimiento de datasets: clasificar grandes volúmenes de textos en español para construir corpus etiquetados de forma semiautomática.
- Filtrado previo en pipelines de análisis: descartar o priorizar reseñas antes de pasarlas a un modelo mayor, reduciendo coste computacional.
- Prototipado rápido en investigación: servir como baseline de clasificación en español para comparar con modelos mayores en experimentos académicos.
- Despliegue en entornos con recursos limitados: al caber en CPU, puede ejecutarse en edge o en contenedores sin GPU para tareas de clasificación de bajo volumen.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación, sin especificar su composición ni tamaño:

| Metrica | Valor |
|---|---|
| Loss (validacion, epoca 3) | 0,0122 |
| Accuracy (validacion, epoca 3) | 0,9976 |

Evolución durante el entrenamiento:

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 0,6990 | 0,1210 | 0,9677 |
| 2 | 0,1051 | 0,0279 | 0,9941 |
| 3 | 0,0304 | 0,0122 | 0,9976 |

No se han publicado comparaciones con otros modelos ni resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en fp32, aproximadamente 0,44 GB para los pesos (110 M parámetros × 4 bytes); en fp16, unos 0,22 GB. Con overhead de activaciones y batch, el consumo real es inferior a 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo no aprovecha la capacidad de estas últimas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas.
- CPU: viable para inferencia en producción de bajo volumen; con 110 M parámetros, la latencia por muestra es de decenas de milisegundos.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Hugging Face Inference Endpoints (el tag `endpoints_compatible` lo indica), ONNX Runtime y TorchScript para optimización. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Throughput y latencia: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paulaliyong/clasificador-muchocine | 109,9 M | no disponible | Clasificacion de texto (cine) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 (tipico ELECTRA) | Modelo base español (MLM/discriminador) | no disponible en esta ficha | Hugging Face |
| BETO (bert-base-spanish-wwm-cased) | ~110 M | 512 | Modelo base español | no disponible en esta ficha | Hugging Face |
| RoBERTa-base BNE | ~125 M | 512 | Modelo base español | no disponible en esta ficha | Hugging Face |

La comparativa se limita a modelos base de tamaño similar en español; no se dispone de datos de rendimiento comparables para este checkpoint concreto.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, su tamaño ni su composición, lo que impide evaluar sesgos y generalización.
- El accuracy de 0,9976 en validación es sospechosamente alto y sugiere posible solapamiento entre entrenamiento y evaluación o un conjunto de evaluación muy pequeño o poco diverso; no debe interpretarse como rendimiento en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Dominio muy restringido (cine); su uso en otros dominios no está validado.
- Licencia no declarada: no se puede confirmar el uso comercial; es necesario contactar con el autor antes de desplegarlo en producción.
- Idiomas no declarados: aunque el modelo base es español, no se garantiza el comportamiento en variantes dialectales.
- Sin información sobre sesgos demográficos, de género o culturales.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- La model card está generada automáticamente y contiene secciones "More information needed"; no debe considerarse documentación completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulaliyong/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
