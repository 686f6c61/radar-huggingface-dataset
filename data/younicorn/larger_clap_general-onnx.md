# Younicorn/larger_clap_general-ONNX

## Resumen

Younicorn/larger_clap_general-ONNX es una conversión a ONNX del modelo Xenova/larger_clap_general, una implementación en formato ONNX del modelo CLAP (Contrastive Language-Audio Pretraining) de LAION en su variante "larger". CLAP es un modelo multimodal que aprende representaciones conjuntas de audio y texto, lo que permite tareas de clasificación de eventos sonoros, recuperación audio-texto y zero-shot audio classification. Este repositorio no entrena un modelo nuevo, sino que publica los grafos ONNX en múltiples precisiones para su despliegue con ONNX Runtime.

El repositorio destaca por agrupar en un único espacio todas las precisiones del modelo (fp16, int16, int8, mxfp4, q4f16, q8 y dos variantes propietarias "Youni Dynamic"), con pesos externos en archivos `*.onnx_data`. Está pensado para que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) pueda cargar los grafos directamente, incluyendo despliegue en WebGPU, NPU y CPU.

La relevancia actual radica en la cuantización agresiva: la variante más pequeña (yd-q4sf16, 263 MB) mantiene un top-1 del 86,67 % en ESC-50, prácticamente idéntico al fp16 (86,00 %), lo que facilita el despliegue de modelos de audio en entornos con recursos limitados. No obstante, el modelo base no es un LLM generativo, sino un encoder multimodal de audio y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP (Contrastive Language-Audio Pretraining), encoder dual audio-texto basado en transformers |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), mxfp4, q4f16, q8 (dinámica), yd-q4mf16, yd-q4sf16 |
| Idiomas soportados | no disponible (modelo audio-texto; el texto se usa como prompt de recuperación) |
| Licencia | other (base-model-licence, heredada de Xenova/larger_clap_general) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repo | 3,7 GB |
| Libreria | onnx |
| Modelo base | Xenova/larger_clap_general |

## Arquitectura y entrenamiento

El modelo subyacente es CLAP en su variante larger, un modelo contrastivo que proyecta audio y texto a un espacio latente común mediante dos encoders (uno de audio y otro de texto) entrenados con un objetivo tipo CLIP sobre pares audio-texto. La conversión a ONNX preserva esta arquitectura dual y expone cada componente como un grafo independiente con pesos externos. El repositorio no documenta detalles sobre el dataset de entrenamiento original, el número de tokens o si hubo RLHF/DPO; esa información pertenece al modelo base Xenova/larger_clap_general y no se reproduce aquí.

La innovación técnica de este repositorio es la ingeniería de cuantización: además de las precisiones estándar (fp16, int8, q4f16, q8, mxfp4), incluye dos variantes propietarias "Youni Dynamic" (yd-q4mf16 con 4,85 bits de media y yd-q4sf16 con 4,5 bits de media) que logran el mejor equilibrio tamaño-calidad del conjunto. Según la model card, las variantes que perdían calidad fueron eliminadas y no se listan; los grafos float32 de referencia no se publican.

## Capacidades

- Clasificación de eventos sonoros (sound event classification), con top-1 medido en ESC-50.
- Recuperación audio-texto y texto-audio en un espacio latente compartido (zero-shot audio classification mediante prompts de texto).
- Embeddings de audio y de texto para tareas de similitud y búsqueda.
- Inferencia en múltiples backends: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, NPU y CPU.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y multi-step reasoning: no disponible (no aplica).
- Capacidades multilingües: no disponible; el encoder de texto depende del vocabulario del modelo base.
- Capacidades especiales: cuantización dinámica propietaria (Youni Dynamic) y despliegue en WebGPU/wasm.

## Casos de uso

- Clasificación de eventos sonoros en dispositivos edge: la variante yd-q4sf16 (263 MB) permite ejecutar clasificación de audio en CPU o wasm con un top-1 del 86,67 % en ESC-50, adecuada para wearables o IoT con memoria limitada.
- Etiquetado automático de archivos de audio: usar los embeddings de audio para agrupar y etiquetar grandes colecciones de sonidos sin intervención manual, aprovechando la naturaleza contrastiva del modelo.
- Búsqueda semántica de audio por texto: indexar embeddings de audio y consultar con descripciones textuales ("ladrido de perro", "lluvia") gracias al espacio latente compartido de CLAP.
- Moderación de contenido sonoro: detectar categorías de audio no deseadas en plataformas de contenido generado por usuarios mediante zero-shot classification con prompts de texto.
- Monitorización acústica urbana o industrial: desplegar el grafo int8 en NPU para detectar eventos (sirenas, maquinaria, alarmas) en tiempo real con bajo consumo.
- Prototipado web sin backend: cargar la variante q4f16 (351 MB) en el navegador vía WebGPU/transformers.js para demos interactivas de clasificación de audio en cliente.
- Investigación en representaciones audio-texto: usar los grafos fp16 como referencia para experimentos de destilación o comparación de cuantizaciones.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 (CUDA salvo precisiones CPU-only). La métrica de calidad es top-1 en ESC-50 (mayor es mejor).

| Precision | Tamano | Backend | Calidad (ESC-50 top-1) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 789 MB | GPU, WebGPU | 86,00 % | 15,6 items/s | 742 MB |
| int16 | 645 MB | NPU | 85,33 % | no disponible | no disponible |
| int8 | 644 MB | NPU, TensorRT, CPU | 86,00 % | no disponible | no disponible |
| mxfp4 | 335 MB | TensorRT (FP4 GPUs) | 87,33 % | no disponible | no disponible |
| q4f16 | 351 MB | GPU, WebGPU | 86,67 % | 15,6 items/s | 449 MB |
| q8 | 406 MB | CPU | 85,33 % | no disponible | no disponible |
| yd-q4mf16 | 280 MB | GPU, CPU, wasm | 87,67 % | 15,1 items/s | 419 MB |
| yd-q4sf16 | 263 MB | GPU, CPU, wasm | 86,67 % | 15,4 items/s | 409 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 409 MB (yd-q4sf16) y 742 MB (fp16) según la model card.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia); cualquier GPU con soporte CUDA para ONNX Runtime; GPUs con soporte FP4 para la variante mxfp4.
- Cabe en GPU consumer: sí, todas las variantes caben en GPUs consumer con 4 GB o más de VRAM; las variantes CPU/wasm no requieren GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, wasm, TensorRT, NPUs.
- Latencia y throughput: 15,6 items/s en fp16 y q4f16; 15,1 items/s en yd-q4mf16; 15,4 items/s en yd-q4sf16 (RTX 4070 Ti). Sin datos para int16, int8, mxfp4 y q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ESC-50 top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/larger_clap_general-ONNX (yd-q4sf16) | no disponible | no disponible | 86,67 % | other (base-model-licence) | Hugging Face, ONNX |
| Xenova/larger_clap_general | no disponible | no disponible | no disponible | other (base-model-licence) | Hugging Face |
| CLAP LAION (variante base) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparativa se limita al modelo base y a la variante cuantizada del mismo autor.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, generación de texto ni razonamiento multi-paso.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base CLAP de LAION.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la clasificación zero-shot puede producir etiquetas incorrectas según la formulación de los prompts.
- Limitaciones de contexto o idioma: no disponibles; el encoder de texto depende del vocabulario del modelo base.
- Restricciones de licencia: licencia "other" con nombre "base-model-licence"; es imprescindible revisar la licencia de Xenova/larger_clap_general antes de uso comercial.
- Los grafos float32 de referencia no se publican, lo que dificulta la verificación independiente de la fidelidad de las cuantizaciones.
- Las variantes que perdieron calidad fueron eliminadas sin documentar los criterios exactos de descarte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/larger_clap_general-ONNX
- Modelo base: https://huggingface.co/Xenova/larger_clap_general
- Licencia del modelo base: https://huggingface.co/Xenova/larger_clap_general
