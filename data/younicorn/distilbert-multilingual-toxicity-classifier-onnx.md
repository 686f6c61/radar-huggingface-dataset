# Younicorn/distilbert-multilingual-toxicity-classifier-ONNX

## Resumen

DistilBERT multilingual toxicity classifier ONNX es una redistribución en formato ONNX de un clasificador de toxicidad basado en DistilBERT multilingüe, publicado por el usuario Younicorn a partir del modelo original de la organización onnx-community. El modelo resuelve una tarea concreta de clasificación de texto: detectar contenido tóxico en inglés y francés, devolviendo una puntuación de toxicidad por entrada. Su relevancia actual reside en que empaqueta todas las precisiones de cuantización en un único repositorio con grafos ONNX listos para cargar en cualquier runtime compatible (Python, C++, C#, transformers.js), lo que simplifica el despliegue en producción.

La arquitectura subyacente es DistilBERT, una versión destilada de BERT con aproximadamente la mitad de parámetros que la versión base, lo que reduce el coste computacional manteniendo buena parte de la calidad en tareas de clasificación. El repositorio ocupa 1,3 GB e incluye variantes en fp16, fp8, int16, mxfp4, q8 y dos cuantizaciones dinámicas propietarias (yd-q4mf16 y yd-q4sf16) que reducen el peso hasta 86 MB.

La información disponible no detalla el número exacto de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento original; la model card se centra en las precisiones publicadas y en las métricas de calidad y velocidad medidas sobre una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (bloques de 32), q8 (int8 dinamico), yd-q4mf16 (4,85 bits medios), yd-q4sf16 (4,5 bits medios) |
| Idiomas soportados | ingles y frances (segun las metricas de la model card) |
| Licencia | openrail++ |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de toxicidad construido sobre DistilBERT multilingüe, un transformer encoder de tipo BERT destilado. La tarea es de clasificación de secuencias: el modelo recibe texto y produce una puntuación de toxicidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card original del repositorio onnx-community no se incluye en la información proporcionada.

La innovación técnica destacable de esta redistribución es el empaquetado de múltiples precisiones en un solo repositorio con una nomenclatura uniforme (`onnx/{component}_{precision}.onnx`) y pesos externos adyacentes. Las cuantizaciones propietarias "Youni Dynamic" (yd-q4mf16 y yd-q4sf16) emplean cómputo en float16 con pesos de 4,85 y 4,5 bits de media respectivamente, y están pensadas para ejecutarse en GPU, CPU y wasm. Las variantes que perdían calidad fueron eliminadas del repositorio, y los grafos float32 de referencia no se publican.

## Capacidades

- Clasificación de toxicidad en texto, con puntuación de salida por entrada.
- Evaluado en inglés y francés con métricas de score de clasificación (94,00 % en fp16 para ambos idiomas).
- Ejecutable en múltiples runtimes ONNX: Python, C++, C#, transformers.js.
- Soporte de despliegue en GPU (CUDA, WebGPU, TensorRT), CPU, NPU y wasm según la precisión.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking; es un clasificador, no un modelo generativo.
- No se documentan capacidades multilingües más allá de inglés y francés.

## Casos de uso

- Moderación de comentarios en comunidades online: el modelo clasifica cada mensaje como tóxico o no tóxico con una puntuación, y la variante q8 (136 MB, CPU) permite ejecutarlo en el servidor de aplicaciones sin GPU dedicada.
- Filtrado previo en pipelines de datos de entrenamiento: se puede pasar cada documento por el grafo fp16 en GPU (2381,6 items/s) para descartar contenido tóxico antes de alimentar un corpus.
- Moderación en el navegador con transformers.js: la variante yd-q4sf16 (86 MB, wasm) permite clasificar texto en el cliente sin enviar datos a un servidor, útil para privacidad.
- Protección de foros y secciones de comentarios en francés e inglés: el modelo cubre ambos idiomas con scores superiores al 93 % en todas las precisiones publicadas.
- Clasificación por lotes en entornos con NPU: la variante int16 (413 MB) está pensada para hardware NPU, adecuada para appliances de moderación en el borde.
- Despliegue en TensorRT con FP4: la variante mxfp4 (208 MB) aprovecha GPUs con soporte FP4 para moderación de alto throughput en centros de datos.
- Evaluación de calidad de respuestas generadas: se puede usar como clasificador auxiliar para puntuar la toxicidad de salidas de un LLM antes de mostrarlas al usuario.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo indicación:

| Precision | Tamano | Calidad toxicity-en | Calidad toxicity-fr | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 271 MB | 94,00 % | 94,00 % | 2381,6 items/s | 561 MB |
| fp8 | 136 MB | 94,00 % | 94,00 % | no disponible | no disponible |
| int16 | 413 MB | 94,00 % | 94,00 % | no disponible | no disponible |
| mxfp4 | 208 MB | 93,33 % | 93,67 % | no disponible | no disponible |
| q8 | 136 MB | 94,67 % | 93,33 % | no disponible | no disponible |
| yd-q4mf16 | 92 MB | 94,33 % | 94,67 % | 3742,6 items/s | 363 MB |
| yd-q4sf16 | 86 MB | 93,33 % | 94,67 % | 3713,6 items/s | 351 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la tarea de clasificación de toxicidad.

## Requisitos de hardware

- VRAM estimada: 561 MB en fp16, 363 MB en yd-q4mf16 y 351 MB en yd-q4sf16 (medidos en RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con CUDA para fp16, fp8 y yd-q4; TensorRT para fp8 y mxfp4 (requiere GPU con soporte FP4); NPU para int16.
- Cabe en cualquier GPU de consumo: los 561 MB de fp16 y los ~350 MB de las variantes yd-q4 son compatibles con GPUs de gama baja y con iGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, TensorRT, wasm.
- Latencia y throughput: 2381,6 items/s en fp16, 3742,6 items/s en yd-q4mf16 y 3713,6 items/s en yd-q4sf16, medidos en RTX 4070 Ti. No hay cifras para fp8, mxfp4 ni int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/distilbert-multilingual-toxicity-classifier-ONNX | no disponible (DistilBERT) | no disponible | openrail++ | ONNX (multiples precisiones) | 7 precisiones en un repo, 86-413 MB |
| onnx-community/distilbert-multilingual-toxicity-classifier-ONNX | no disponible (DistilBERT) | no disponible | openrail++ | ONNX | Modelo base del que deriva |
| DistilBERT multilingue original (Hugging Face) | ~135 M (referencia general de DistilBERT) | 512 tokens (referencia general de DistilBERT) | Apache 2.0 (referencia general) | safetensors, PyTorch | No es un clasificador de toxicidad por si mismo |

Las cifras de parámetros y contexto de las filas de referencia son las habituales de DistilBERT y no están confirmadas para este repositorio concreto; no se dispone de datos verificados de modelos comparables de toxicidad en la información proporcionada.

## Limitaciones y advertencias

- Solo se han publicado métricas para inglés y francés; el comportamiento en otros idiomas no está documentado.
- Es un clasificador de toxicidad, no un modelo generativo: no puede responder preguntas, generar código ni mantener conversaciones.
- Riesgo de falsos positivos y negativos inherente a la clasificación de toxicidad; los scores publicados (93-94 %) implican un margen de error no desdeñable en producción.
- La licencia openrail++ impone restricciones de uso (cláusulas de uso responsable); es necesario revisar sus términos antes de un despliegue comercial.
- No se publican los grafos float32 de referencia, lo que dificulta la reproducibilidad y la auditoría de las cuantizaciones.
- La información sobre sesgos del modelo original no está disponible en la documentación proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.
- Las variantes fp8, mxfp4 e int16 no tienen mediciones de velocidad ni VRAM publicadas, por lo que su rendimiento real en hardware específico es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/distilbert-multilingual-toxicity-classifier-ONNX
- Modelo base: https://huggingface.co/onnx-community/distilbert-multilingual-toxicity-classifier-ONNX
