# Younicorn/distilbart-cnn-12-6-ONNX

## Resumen

`Younicorn/distilbart-cnn-12-6-ONNX` es una colección de grafos ONNX del modelo de sumarización `sshleifer/distilbart-cnn-12-6`, un BART destilado (12 capas en el codificador, 6 en el decodificador) entrenado para resumir noticias en inglés. Lo publica el usuario Younicorn con el objetivo de ofrecer todas las precisiones en un único repositorio (`onnx/{component}_{precision}.onnx`), de forma que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente.

El repositorio incluye cuatro precisiones: `fp16`, `fp8`, `int16` y `q4f16`, con tamaños de 817 MB a 382 MB. La model card reporta métricas de fidelidad (similitud coseno respecto al grafo float32 de referencia) y velocidad medida sobre una RTX 4070 Ti y un i7-8700K. La precisión `q4f16` mantiene un ROUGE-L de 32,08 % en CNN/DailyMail con 382 MB de tamaño, mientras que `fp16` obtiene 32,04 %.

Es relevante para despliegues en navegador (WebGPU/WASM con onnxruntime-web 1.30 o superior) y en entornos Rust o CPU/NPU, donde no se quiere depender de PyTorch. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART destilado (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | inglés (etiqueta `language: ["en"]` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

Tamaños por precisión (según la model card):

| Precisión | Tamaño | Ejecuta en | ROUGE-L CNN/DailyMail | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 817 MB | GPU, CPU, WebGPU, WASM | 32,04 % | 1,000 | 2,2 artículos/s (GPU) | 1.061 MB |
| `fp8` | 615 MB | TensorRT, CUDA | no disponible | 0,994 | 2,2 artículos/s (ganancia respecto a fp16 en TensorRT) | 869 MB |
| `int16` | 615 MB | NPU, CPU, WebNN, WASM | no disponible | 0,998 | no disponible | no disponible |
| `q4f16` | 382 MB | GPU, CPU, WebGPU, WASM | 32,08 % | 0,977 | 2,6 artículos/s (GPU) | 841 MB |

## Arquitectura y entrenamiento

El modelo base es `sshleifer/distilbart-cnn-12-6`, una destilación de BART con 12 capas de codificador y 6 de decodificador, especializada en sumarización de noticias del corpus CNN/DailyMail. No se dispone en la información proporcionada del número exacto de parámetros ni de la longitud máxima de contexto del modelo base.

El repositorio no entrena el modelo: exporta los grafos a ONNX en distintas precisiones y elimina las variantes que perdían calidad o no aportaban ganancia. Los grafos float32 son la referencia utilizada para construir el resto y no se publican. La fidelidad frente a float32 se mide como similitud coseno de las salidas sobre entradas reales (1,0 = idéntico).

## Capacidades

- Sumarización de texto en inglés (pipeline `summarization`).
- Ejecución en runtime ONNX (Python, C++, C#, Rust, transformers.js).
- Ejecución en navegador mediante WebGPU o WASM con `onnxruntime-web` 1.30 o superior.
- Ejecución en CPU, NPU y WebNN según la precisión (`int16`) o en GPU con CUDA/TensorRT (`fp8`, `q4f16`, `fp16`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Sumarización de noticias en un backend en Rust: cargar el grafo `q4f16` con ONNX Runtime y generar resúmenes de artículos en inglés sin depender de PyTorch, con 382 MB de peso cargado.
- Sumarización en el navegador sin servidor: usar `onnxruntime-web/webgpu` (1.30+) con el grafo `q4f16` o `fp16` para resumir artículos en una aplicación web del lado del cliente.
- Pipeline de resumen por lotes en CPU: emplear `int16` (A16W8) en entornos Intel con NPU o WebNN, con fidelidad 0,998 respecto a float32.
- Servicio de resumen de baja latencia con TensorRT: elegir `fp8` sobre CUDA/TensorRT para reducir memoria a 869 MB manteniendo 2,2 artículos/s.
- Extracción de resúmenes en un sistema de monitorización de noticias: procesar feeds en inglés a 2,2-2,6 artículos/s en una RTX 4070 Ti y almacenar los resúmenes.
- Evaluación comparativa de precisión: usar la tabla de fidelidad coseno y ROUGE-L del repositorio para decidir entre `q4f16` (compromiso tamaño/calidad) y `fp16` (referencia de calidad).

## Benchmarks y rendimiento

| Modelo / precisión | ROUGE-L CNN/DailyMail | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 32,04 % | 1,000 | 2,2 artículos/s (GPU) | 1.061 MB |
| `fp8` | no disponible | 0,994 | 2,2 artículos/s | 869 MB |
| `int16` | no disponible | 0,998 | no disponible | no disponible |
| `q4f16` | 32,08 % | 0,977 | 2,6 artículos/s (GPU) | 841 MB |

Mediciones realizadas según la model card en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 841-1.061 MB de memoria de proceso en carga ligera según precisión (`q4f16` 841 MB, `fp8` 869 MB, `fp16` 1.061 MB); lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: la model card reporta mediciones en RTX 4070 Ti; `fp8` requiere TensorRT o CUDA, `q4f16` y `fp16` funcionan en GPU con CUDA y en WebGPU.
- Cabe en GPU de consumo: sí, con 12 GB de VRAM o menos (se han medido 1.061 MB de proceso para `fp16`).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Rust), transformers.js, onnxruntime-web 1.30+ (WebGPU/WASM), TensorRT para `fp8`.
- Latencia y throughput: 2,2 artículos/s en GPU para `fp16` y `fp8`; 2,6 artículos/s en GPU para `q4f16`; sin medición de latencia individual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Younicorn/distilbart-cnn-12-6-ONNX` | no disponible (destilación 12-6 de BART) | no disponible | Apache 2.0 | ONNX (4 precisiones) |
| `sshleifer/distilbart-cnn-12-6` | no disponible | no disponible | Apache 2.0 | PyTorch |
| Otros modelos de sumarización del mismo tamaño | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks comparativos frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado únicamente para inglés (`language: ["en"]`); el rendimiento en otros idiomas no está garantizado.
- Es un modelo de sumarización de noticias (CNN/DailyMail); puede degradarse en dominios muy distintos (documentos legales, conversaciones, texto técnico).
- Riesgo de alucinación inherente a los modelos generativos de resumen; no se han publicado evaluaciones de factualidad (p. ej. faithfulness) en la información disponible.
- La cuantización `q4f16` reduce la fidelidad frente a float32 a 0,977; `fp8` a 0,994 e `int16` a 0,998.
- En navegador, la model card advierte de que el import `onnxruntime-web` antiguo mantiene un proveedor WebGPU previo en el que algunos grafos `fp16` dan salidas incorrectas; debe usarse `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 no se publican; no hay referencia reproducible en el repositorio para recalcular la fidelidad.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado con noticias en inglés hereda los sesgos habituales de ese corpus.
- Uso comercial permitido bajo Apache 2.0, respetando los términos de la licencia del modelo base.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/distilbart-cnn-12-6-ONNX
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
