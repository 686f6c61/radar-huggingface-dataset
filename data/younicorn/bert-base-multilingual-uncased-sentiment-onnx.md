# Younicorn/bert-base-multilingual-uncased-sentiment-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo `Xenova/bert-base-multilingual-uncased-sentiment`, un clasificador de sentimiento multilingüe basado en BERT que predice una puntuación en una escala de 1 a 5 estrellas. Lo publica el usuario Younicorn y su valor añadido no es tanto el modelo en sí como el empaquetado: reúne en un único repositorio todas las precisiones disponibles (`fp16`, `fp8`, `int16`, `q8`, `q4f16`, `q4a8` y `mxfp4`), con pesos externos en ficheros `*.onnx_data`, listas para cargarse directamente con ONNX Runtime en Python, C++, C#, transformers.js o en el navegador vía WebGPU y WASM.

El modelo subyacente es un BERT-base multilingüe *uncased* (arquitectura transformer encoder, ~178 M de parámetros) afinado para clasificación de sentimiento en varios idiomas, con una ventana de contexto aquí limitada por la del BERT original (512 tokens). El repositorio resultante ocupa 2,5 GB y se distribuye bajo licencia MIT, heredada de Xenova.

Es relevante ahora porque permite desplegar un clasificador de sentimiento multilingüe con requisitos de memoria muy bajos (208 MB en `q8`, 168 MB en `fp8`) y con opciones específicas para NPU, WebNN, TensorRT y WebGPU, lo que facilita la inferencia en dispositivos de borde o en el propio navegador sin depender de un servidor. Además, el autor documenta métricas de fidelidad frente al grafo float32 y de velocidad medida en hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base multilingüe, uncased) |
| Parametros totales | ~178 M (estimación estándar de BERT-base; no disponible de forma explícita en la información proporcionada) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite de BERT; no indicado explícitamente en la información) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q8 (int8 dinámico), q4f16, q4a8, mxfp4 |
| Idiomas soportados | Multilingüe (lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX (`*.onnx` + pesos externos `*.onnx_data`) |
| Tamaño del repositorio | 2,5 GB |
| Pipeline | text-classification |
| Librería | onnx |

## Arquitectura y entrenamiento

El modelo base es un BERT-base multilingüe sin discriminar mayúsculas de Google, adaptado por Xenova a formato ONNX y posteriormente afinado para clasificación de sentimiento con salida de 5 clases (1 a 5 estrellas). Al ser un encoder bidireccional clásico, la salida es una distribución sobre 5 clases, no generación de texto. No se dispone de información sobre el dataset de entrenamiento del afinado, el número de tokens, ni si se aplicaron técnicas de ajuste como RLHF o DPO (en un clasificador de este tipo no serían habituales).

La innovación del repositorio está en la producción de variantes cuantizadas y su medición: el autor reporta la similitud coseno respecto al grafo float32 de referencia, obteniendo 1.000 en `fp16`, `int16` y `q8`; 0.999 en `fp8`; 0.993 en `q4f16`; 0.988 en `mxfp4`; y 0.985 en `q4a8`. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no figuran en la lista. `mxfp4` emplea cuantización microscaling OCP (bloques de 32 con una escala compartida) y está orientado a GPUs con cómputo FP4 nativo; el grafo float32 de referencia no se publica.

## Capacidades

- Clasificación de sentimiento multilingüe con salida en escala de 5 clases (1 a 5 estrellas).
- Inferencia en GPU, CPU, NPU, WebGPU, WASM y WebNN según la precisión elegida.
- Carga directa desde ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador mediante `onnxruntime-web` 1.30 o superior (WebGPU) o WASM.
- Integración con TensorRT para las variantes `fp8` y `mxfp4`.
- No dispone de soporte de tool calling, generación de texto, razonamiento multi-paso ni capacidades de visión o audio (es un clasificador de una sola pasada).
- Compatible con Text Embeddings Inference y endpoints según los tags del repositorio.

## Casos de uso

- Análisis de opiniones de producto en catálogos multilingües: clasificar reseñas de clientes en distintos idiomas y agregar la puntuación 1-5 para detectar productos con caídas de satisfacción. `q8` (208 MB) permite ejecutarlo en el mismo servidor de aplicaciones sin GPU.
- Moderación de comentarios y redes sociales: filtrar mensajes con sentimiento extremadamente negativo para revisión humana. La variante `fp16` o `fp8` procesa más de 1.000 textos por segundo en una RTX 4070 Ti, suficiente para tráfico en tiempo real.
- Cuadros de mando de atención al cliente: puntuar encuestas post-interacción y tickets de soporte en múltiples idiomas para segmentar por tono emocional y priorizar casos críticos.
- Clasificación en el navegador: con `q4f16` (213 MB, mejor relación calidad/velocidad en GPU WebGPU) o `q8` en WASM, se puede evaluar los comentarios de un usuario sin enviar datos personales al servidor, útil por privacidad y RGPD.
- Procesamiento en dispositivos de borde y NPU: la variante `int16` (414 MB) está pensada para ejecución en NPU y WebNN, adecuada en portátiles Copilot+ o dispositivos con aceleración de IA.
- Enriquecimiento de pipelines de datos: etiquetar automáticamente millones de publicaciones o reseñas para entrenar modelos posteriores o construir datasets supervisados, usando `q8` o `q4a8` en CPU por su bajo consumo de memoria.
- Integración en sistemas de recomendación: añadir una señal de sentimiento del último comentario del usuario a un sistema de ranking, con inferencia de baja latencia en lotes pequeños.

## Benchmarks y rendimiento

El autor no publica benchmarks clásicos (MMLU, GLUE, etc.), pero sí métricas de calidad, fidelidad y velocidad sobre el conjunto `sentiment-fr`:

| Precision | Tamaño | Ejecuta en | Calidad (`sentiment-fr`, %) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 335 MB | GPU, CPU, WebGPU, WASM | 81.67 | 1.000 | 1149.5 textos/s (GPU) | 605 MB |
| fp8 | 168 MB | TensorRT, CUDA | 82.00 | 0.999 | 1425.6 textos/s | 498 MB |
| int16 | 414 MB | NPU, CPU, WebNN, WASM | 81.33 | 1.000 | no disponible | no disponible |
| q8 | 178 MB | CPU, WASM | 81.33 | 1.000 | 31.9 textos/s | 208 MB |
| q4f16 | 213 MB | GPU, CPU, WebGPU, WASM | 82.00 | 0.993 | 1261.1 textos/s (GPU) | 425 MB |
| q4a8 | 375 MB | CPU, WASM | 81.67 | 0.985 | 9.0 textos/s | 411 MB |
| mxfp4 | 209 MB | TensorRT, CPU | 81.67 | 0.988 | no disponible | no disponible |

Las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la velocidad de `fp8` corresponde a la ganancia sobre `fp16` en TensorRT. En `mxfp4`, la calidad se obtuvo decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel FP4 en el equipo de pruebas. No hay resultados de benchmarks en la información disponible para tareas estándar como MMLU o HumanEval, que además no aplican a un clasificador.

## Requisitos de hardware

- VRAM/RAM estimada: 208 MB (`q8`), 168 MB (`fp8`), 213 MB (`q4f16`), 335 MB (`fp16`), 375 MB (`q4a8`), 414 MB (`int16`), 209 MB (`mxfp4`), siempre con carga ligera (el batch grande o el pool de memoria por defecto de ONNX Runtime consume más).
- GPU recomendadas: RTX 4070 Ti (medida por el autor), H100/A100 para mayor throughput, TensorRT para `fp8` y `mxfp4`.
- Cabe en cualquier GPU consumer moderna e incluso en GPU integradas (la variante `q8` o `q4f16` ronda 200 MB).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, `onnxruntime-web` 1.30+ (WebGPU) o WASM, TensorRT, WebNN y NPU, y Text Embeddings Inference.
- Latencia y throughput estimados: 1149.5 textos/s en `fp16` GPU, 1261.1 textos/s en `q4f16` GPU, 1425.6 textos/s en `fp8` (relativo a TensorRT), 31.9 textos/s en `q8` CPU y 9.0 textos/s en `q4a8` CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (Younicorn) | ~178 M (BERT-base) | 512 tokens | MIT | ONNX + cuantizaciones fp16/fp8/int16/q8/q4f16/q4a8/mxfp4 | Multilingüe, clasificación 1-5, 2,5 GB total |
| Xenova/bert-base-multilingual-uncased-sentiment | ~178 M | 512 tokens | MIT | ONNX (base) | Modelo original del que se cuantiza; menos variantes de precisión |
| nlptown/bert-base-multilingual-uncased-sentiment | ~178 M | 512 tokens | MIT (según la ficha del proyecto) | PyTorch (safetensors) | Afinado similar en PyTorch; no dispone de grafos ONNX listos |
| DistilBERT multilingüe de sentimiento | no disponible | 512 tokens | no disponible | no disponible | Alternativa más ligera, no presente en la información suministrada |

La comparativa detallada de rendimiento frente a alternativas no está disponible porque el autor solo reporta métricas internas de fidelidad y velocidad del propio repositorio.

## Limitaciones y advertencias

- Riesgo de degradación de calidad en las variantes muy cuantizadas (`q4a8` con fidelidad 0.985, `mxfp4` 0.988); conviene validar sobre un conjunto representativo antes de sustituir `fp16`.
- La longitud de contexto está limitada a 512 tokens (BERT), insuficiente para documentos o conversaciones largas sin trocear.
- El modelo clasifica en 5 clases; no genera explicaciones ni etiquetas de emociones específicas.
- `mxfp4` requiere hardware con cómputo FP4 y no tiene kernel disponible en ONNX Runtime 1.29, por lo que no se reporta latencia; en GPUs sin FP4 caerá a decodificación a mayor precisión.
- En el navegador, `onnxruntime-web` anterior a 1.30 tiene un proveedor WebGPU antiguo que da salidas incorrectas en algunos grafos `fp16`; es obligatorio importar `onnxruntime-web/webgpu` 1.30 o superior.
- Los tamaños y memorias reportados son con carga ligera; con batches grandes o el pool de memoria por defecto de ONNX Runtime crecen.
- La licencia MIT permite uso comercial sin restricciones, pero se hereda del modelo base de Xenova, que a su vez se basa en BERT multilingüe de Google.
- No se documentan sesgos específicos ni idiomas concretos soportados; el etiquetado de sentimiento en BERT multilingüe uncased puede perder matices en mayúsculas, negaciones y lenguaje informal o dialectal.
- El repositorio tiene 91 descargas y 0 likes en el momento de redactar la ficha; conviene contrastar con el modelo original antes de adoptarlo en producción.

## Enlaces

- Repositorio: https://huggingface.co/Younicorn/bert-base-multilingual-uncased-sentiment-ONNX
- Modelo base: https://huggingface.co/Xenova/bert-base-multilingual-uncased-sentiment
