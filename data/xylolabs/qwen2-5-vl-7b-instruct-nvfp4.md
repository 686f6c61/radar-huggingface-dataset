# Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4

## Resumen

Qwen2.5-VL-7B-Instruct-NVFP4 es una versión cuantizada en NVFP4 (formato FP4 de NVIDIA) del modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La cuantización la firma Xylolabs mediante la librería NVIDIA ModelOpt, con el objetivo de reducir el peso en memoria y acelerar la inferencia en hardware NVIDIA (H100, H200, Blackwell) sin degradar de forma apreciable la calidad respecto al modelo original en BF16.

El modelo base es un transformer multimodal de tipo vision-language que procesa imágenes y texto para generar respuestas conversacionales. Con 8.292 millones de parámetros totales, la versión NVFP4 ocupa 7,2 GB en el repositorio, lo que permite servirlo en una sola GPU de gama alta o incluso en GPUs de consumo con suficiente VRAM, algo inviable con los pesos originales en BF16 (unos 16,5 GB).

La relevancia de esta ficha radica en que combina un modelo VLM consolidado con una técnica de cuantización de baja precisión (4 bits en pesos, 16 bits en activaciones, W4A16) pensada para despliegues de producción en vLLM y TensorRT-LLM. Es una opción a considerar cuando se necesita un VLM capaz de leer imágenes, documentos y capturas, con un coste de memoria reducido y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (Qwen2.5-VL), cuantizado con NVIDIA ModelOpt en NVFP4 |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos FP4, activaciones 16 bits), group size 16; vision encoder, embeddings, normas, biases y lm_head en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria modelopt) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-VL-7B-Instruct es un transformer multimodal compuesto por un encoder de visión y un decoder de lenguaje. Esta versión cuantizada mantiene intacta la arquitectura y solo modifica la precisión numérica de las proyecciones del decoder: las 196 proyecciones lineales del decoder de lenguaje se almacenan en NVFP4 con tamaño de grupo 16, mientras que los 390 tensores del encoder de visión, los sesgos de atención, los token embeddings, las capas de normalización y la cabeza lm_head permanecen en BF16. Esa decisión de diseño busca preservar la sensibilidad del encoder visual y de las capas de salida, donde la cuantización agresiva suele degradar más la calidad.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO en el modelo base dentro de la información proporcionada; esos detalles corresponden a la model card original de Qwen2.5-VL-7B-Instruct y no se reproducen aquí. La innovación técnica de esta ficha es la propia cuantización NVFP4, un formato de 4 bits con escala por bloque que NVIDIA introdujo para sus GPUs Blackwell y que ModelOpt implementa para vLLM y TensorRT-LLM.

## Capacidades

- Generación de texto conversacional multi-turno a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes: descripción de escenas, lectura de documentos, interpretación de gráficos y capturas de pantalla.
- Razonamiento visual y respuesta a preguntas sobre el contenido de una imagen.
- Generación de código y matemáticas, heredadas de la familia Qwen2.5.
- Capacidad multilingüe heredada del modelo base (no se detallan los idiomas exactos en la información disponible).
- Integración con vLLM y TensorRT-LLM para servir el modelo como API compatible con OpenAI.
- No se documenta en la información proporcionada soporte explícito de tool calling, function calling ni modo thinking; estas capacidades dependen del modelo base y no se confirman en esta ficha.

## Casos de uso

- Digitalización de documentos: el modelo puede recibir la imagen de una factura o un formulario y extraer los campos relevantes en texto estructurado, aprovechando su encoder visual en BF16 para preservar la precisión de lectura.
- Atención al cliente con soporte visual: un usuario envía una captura de pantalla de un error y el modelo interpreta la imagen y responde con pasos de resolución en una conversación multi-turno.
- Análisis de gráficos y dashboards: se le pasa la imagen de un panel de métricas y se le pide un resumen en lenguaje natural de las tendencias, útil para herramientas de business intelligence.
- Accesibilidad: descripción automática de imágenes para lectores de pantalla o generación de texto alternativo en plataformas de contenido.
- Moderación de contenido visual: clasificación y descripción de imágenes subidas por usuarios en un servicio, con el modelo desplegado en vLLM detrás de un endpoint interno.
- Asistente de soporte técnico para desarrolladores: el usuario comparte una captura de un stack trace o de un IDE y el modelo ayuda a diagnosticar el error combinando visión y conocimiento de código.
- Prototipado en una sola GPU: gracias a sus 7,2 GB en NVFP4, equipos con una RTX 4090 o una L40S pueden servir el modelo para pruebas internas sin necesidad de un clúster multi-GPU.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de fidelidad de la cuantización medidas en NVIDIA H200 contra la referencia en BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans33 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,204 GB | 0,016453 | 0,015801 | 0,014168 | 0,015474 | 94,46% | 27/33 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MMMU, DocVQA) en la información disponible. Los valores KL indican la divergencia respecto a la distribución BF16 de referencia; un KL medio de 0,015 y un Top-1 del 94,46% sugieren una degradación contenida, pero no sustituyen a una evaluación de tareas completa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 10 y 14 GB según longitud de contexto y batch.
- GPU recomendadas: NVIDIA H100, H200 y GPUs Blackwell para aprovechar el formato NVFP4 de forma nativa; también funciona en arquitecturas Ampere y Ada con conversión interna.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con contexto corto; en RTX 3090 (24 GB) también es viable.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 --dtype bfloat16`) y TensorRT-LLM; no se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 | 8,29 B | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | 8,29 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otros VLM de ~7-8 B (p. ej. variantes de Llama 3.2 Vision o InternVL) | ~7-11 B | no disponible | BF16/GGUF | variable | Hugging Face |

La comparativa con alternativas concretas de la misma categoría no está disponible en la información proporcionada; los datos de contexto y rendimiento del modelo base tampoco se detallan en esta ficha.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una divergencia medible respecto a BF16 (KL medio 0,015474, Top-1 94,46%); en tareas de alta precisión como OCR fino o razonamiento matemático visual puede haber degradación adicional no cuantificada en la información disponible.
- El modelo hereda los sesgos del modelo base Qwen2.5-VL-7B-Instruct; no se documentan evaluaciones de sesgo específicas para esta versión cuantizada.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al describir imágenes ambiguas o documentos con texto poco legible.
- No se detallan los idiomas soportados en la información proporcionada; conviene validar el comportamiento en castellano antes de producción.
- El formato NVFP4 requiere hardware y librerías compatibles (vLLM con soporte ModelOpt, TensorRT-LLM, GPUs NVIDIA recientes); no es portable a otros ecosistemas como llama.cpp sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y las condiciones del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodología de benchmarks (referenciada como BENCHMARKS.md en el repo del modelo): no disponible como URL directa en la información proporcionada
- Documentación de NVIDIA ModelOpt: no disponible en la información proporcionada
- Documentación de vLLM: no disponible en la información proporcionada
