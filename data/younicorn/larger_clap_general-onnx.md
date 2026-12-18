# Younicorn/larger_clap_general-ONNX

## Resumen

`Younicorn/larger_clap_general-ONNX` es un repositorio de grafos ONNX cuantizados del modelo `Xenova/larger_clap_general`, un encoder de audio CLAP (Contrastive Language-Audio Pretraining) orientado a extracción de características y clasificación de audio zero-shot. Lo publica el usuario Younicorn y su aportación principal es empaquetar, en un único repositorio, múltiples precisiones de cuantización (desde float16 hasta 4 bits) con pesos externos, de modo que cualquier runtime de ONNX pueda cargarlos directamente en Python, C++, C#, transformers.js o el navegador.

El modelo base, CLAP general de LAION, proyecta audio y texto a un espacio latente compartido, lo que permite tareas como clasificación de eventos sonoros mediante prompts de texto, búsqueda semántica de audio o recuperación audio-texto. Este repositorio no reentrena ni modifica el comportamiento del modelo: es una conversión y optimización de despliegue.

Su relevancia práctica radica en la variedad de precisiones disponibles (fp16, int16, int8, q8, q4f16, mxfp4 y dos variantes "Youni Dynamic" de 4,5 y 4,85 bits) con métricas de calidad, velocidad y memoria medidas sobre una RTX 4070 Ti y un Intel i7-8700K, lo que facilita elegir el compromiso adecuado para inferencia en GPU, CPU, NPU o WebGPU/WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CLAP (contrastive language-audio) exportado a ONNX; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico (W8A8), yd-q4mf16 (4,85 bits medios, computo fp16), yd-q4sf16 (4,5 bits medios, computo fp16), q4f16 (pesos 4 bits, computo fp16), mxfp4 (floats de 4 bits en bloques de 32) |
| Idiomas soportados | No disponible (modelo multimodal audio-texto; el texto de los prompts depende del encoder de texto del base) |
| Licencia | other / base-model-licence (remite a la licencia de Xenova/larger_clap_general) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nombres `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El repositorio contiene grafos ONNX derivados de `Xenova/larger_clap_general`, que a su vez es una conversión del modelo CLAP general de LAION. CLAP es un modelo contrastivo que alinea representaciones de audio y de texto en un espacio común mediante entrenamiento contrastivo, lo que habilita clasificación zero-shot de audio y extracción de embeddings multimodales. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo ajuste con RLHF o DPO en el modelo base.

La innovación técnica de este repositorio es la ingeniería de cuantización y empaquetado: cada componente se publica en varias precisiones, incluyendo dos esquemas propietarios denominados "Youni Dynamic" (yd-q4mf16 y yd-q4sf16) con precisión media de 4,85 y 4,5 bits respectivamente y cómputo en float16, además de MXFP4 con bloques de 32 y escala compartida (OCP Microscaling). Los grafos float32 de referencia no se publican; las variantes que perdían calidad o no aportaban ganancia fueron eliminadas del repositorio.

## Capacidades

- Extracción de características de audio: genera embeddings de audio para tareas posteriores (similitud, recuperación, clustering).
- Clasificación zero-shot de eventos sonoros mediante prompts de texto (pipeline declarado: `feature-extraction`, tag `zero-shot-audio-classification`).
- Recuperación y búsqueda semántica audio-texto gracias al espacio latente compartido de CLAP.
- Ejecución multiplataforma vía ONNX Runtime en Python, C++, C#, transformers.js y navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior).
- Soporte de aceleración por hardware según precisión: GPU CUDA, CPU, NPU, WebNN, TensorRT y WASM.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni matemáticas; el modelo es un encoder, no un generador.

## Casos de uso

- Clasificación de eventos sonoros en producción: usar el grafo `int8` o `q8` en CPU para etiquetar clips de audio con categorías definidas por prompts de texto, aprovechando los 6,1-6,7 clips/s medidos en un i7-8700K.
- Detección de sonidos en el navegador: desplegar la variante `q8` o `q4f16` con onnxruntime-web 1.30+ y WebGPU/WASM para aplicaciones web de etiquetado de audio sin backend, con 653-641 MB de memoria de proceso.
- Búsqueda semántica de archivos de audio: indexar embeddings generados con `fp16` en GPU (13,4 clips/s en RTX 4070 Ti) y consultar por descripciones textuales mediante similitud coseno.
- Monitorización acústica en dispositivos edge: emplear `int16` o `int8` en NPU o CPU para vigilar sonidos ambientales (cristales rotos, alarmas, tráfico) con 644-645 MB de tamaño de grafo.
- Servicio de inferencia en GPU de gama media: usar `yd-q4mf16` (280 MB, 15,3 clips/s en RTX 4070 Ti, 587 MB de memoria) para maximizar throughput con calidad medida de 87,67 % top-1 en ESC-50.
- Despliegue con TensorRT en GPUs que computan FP4: utilizar `mxfp4` (335 MB) cuando el hardware soporte FP4 nativo; en la máquina de prueba no había kernel para ello y su calidad se midió decodificando los pesos a float16.
- Integración en pipelines de datos en C# o C++: cargar los grafos ONNX directamente con ONNX Runtime sin dependencias de Python para preprocesado de datasets de audio a gran escala.

## Benchmarks y rendimiento

Calidad medida como top-1 (%) en clasificación de eventos sonoros ESC-50, y velocidad/memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad ESC-50 top-1 (%) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 789 MB | GPU, CPU, WASM | 86,00 | 13,4 clips/s (GPU) | 1.167 MB |
| int16 | 645 MB | NPU, CPU, WebNN, WASM | 85,33 | no disponible | no disponible |
| int8 | 644 MB | NPU, TensorRT, CPU, WebNN, WASM | 86,00 | 6,1 clips/s (CPU) | 850 MB |
| q8 | 406 MB | CPU, WASM | 85,33 | 6,7 clips/s | 653 MB |
| yd-q4mf16 | 280 MB | GPU, CPU, WASM | 87,67 | 15,3 clips/s (GPU) | 587 MB |
| yd-q4sf16 | 263 MB | GPU, CPU, WASM | 86,67 | 14,7 clips/s (GPU) | 569 MB |
| q4f16 | 351 MB | GPU, CPU, WASM | 86,67 | 14,6 clips/s (GPU) | 641 MB |
| mxfp4 | 335 MB | TensorRT, CPU | 87,33 | no disponible | no disponible |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales. Los huecos en velocidad y memoria corresponden a precisiones no medidas en sus propias condiciones.

## Requisitos de hardware

- VRAM estimada: entre 569 MB y 1.167 MB de memoria de proceso según precisión (medido en RTX 4070 Ti con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para fp16, q4f16, yd-q4mf16 y yd-q4sf16; TensorRT para int8 y mxfp4 (este último requiere GPUs que computen FP4 nativo); NPU o WebNN para int16 e int8.
- Cabe holgadamente en GPU de consumo: en una RTX 4070 Ti (12 GB) las variantes 4-bit ocupan menos de 600 MB de proceso; también es viable en GPUs de gama baja con 4-6 GB, ya que el grafo más grande (fp16) usa 1.167 MB.
- Despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30+ (WebGPU y WASM), TensorRT y WebNN.
- Throughput medido: 15,3 clips/s con yd-q4mf16 en GPU, 13,4 clips/s con fp16 en GPU, 6,1-6,7 clips/s en CPU con int8 y q8. Latencia por clip no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad ESC-50 top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/larger_clap_general-ONNX (este) | No disponible | No disponible | 85,33-87,67 % (según precisión) | other / base-model-licence | ONNX cuantizado, 8 precisiones |
| Xenova/larger_clap_general (base) | No disponible | No disponible | No disponible en la informacion | base-model-licence | ONNX sin cuantizar (referencia) |
| LAION CLAP general (modelo original) | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | Pesos PyTorch en Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de los modelos comparables para establecer una comparación cuantitativa más allá de la calidad medida en este repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo contrastivo audio-texto, hereda los sesgos de los datos de entrenamiento del base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot depende de la calidad de los prompts de texto y puede asignar etiquetas incorrectas con confianza alta.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el rendimiento multilingüe de los prompts de texto no está documentado.
- Licencia: `other` con nombre `base-model-licence`, que remite a la licencia de `Xenova/larger_clap_general`; es necesario revisar esa licencia antes de uso comercial, ya que las restricciones no se detallan en este repositorio.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad coseno sin el modelo base.
- `mxfp4` no tiene kernel de cómputo FP4 en ONNX Runtime 1.29 en la máquina de prueba; su calidad se midió decodificando a float16 y no hay datos de velocidad ni memoria.
- Las métricas de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio tiene 88 descargas y 0 likes, con actividad mínima; conviene validar los grafos en el entorno de destino antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/larger_clap_general-ONNX
- Modelo base: https://huggingface.co/Xenova/larger_clap_general
- Licencia del modelo base: https://huggingface.co/Xenova/larger_clap_general
