# Younicorn/bge-m3-ONNX

## Resumen

Younicorn/bge-m3-ONNX es una redistribución en formato ONNX del modelo de embeddings multilingüe BAAI/bge-m3, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo original de BAAI a grafos ONNX en múltiples precisiones (fp16, fp8, int16, mxfp4, q4a8, q8, q8f16 y una cuantización propia yd-q4sf16), todas empaquetadas en un único repositorio con pesos externos en ficheros `*.onnx_data`. El objetivo es permitir el despliegue del modelo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, NPU, TensorRT), algo que el repositorio original en safetensors no cubre de forma directa.

La relevancia de esta ficha radica en que bge-m3 es un modelo de embeddings de referencia para recuperación de información multilingüe, y disponer de variantes ONNX cuantizadas facilita su uso en producción sobre hardware heterogéneo, desde CPU hasta GPU consumer. El repositorio ocupa 7,8 GB e incluye ocho precisiones distintas con métricas de calidad y velocidad medidas por el autor.

Arquitectura y tamaño del modelo base: bge-m3 se basa en XLM-RoBERTa (tag `xlm-roberta` en el repositorio). El número de parámetros, la longitud de contexto y los idiomas exactos no se detallan en la información proporcionada, aunque el modelo base es conocido por su naturaleza multilingüe; se indica "no disponible" donde no hay dato confirmado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (modelo base BAAI/bge-m3) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4a8, q8 (int8 dinámico), q8f16, yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponible (el modelo base bge-m3 es multilingüe, pero la model card no lo detalla) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamaño del repositorio | 7,8 GB |
| Librería | onnx |

## Arquitectura y entrenamiento

El modelo subyacente, BAAI/bge-m3, es un encoder tipo XLM-RoBERTa orientado a embeddings de recuperación. Esta publicación no entrena ni afina el modelo: su aportación es la conversión a grafos ONNX en ocho precisiones, cada una en la ruta `onnx/{component}_{precision}.onnx` con pesos externos adyacentes. Los grafos float32 son la referencia a partir de la cual se construyen las demás precisiones y no se publican.

Las variantes que perdieron calidad fueron eliminadas y no se listan. La model card describe cada precisión: `fp16` con pesos y cómputo en float16; `fp8` con pesos y activaciones FP8 E4M3 (W8A8); `int16` con activaciones int16 y pesos int8 (A16W8); `mxfp4` con pesos MXFP4 en bloques de 32; `q4a8` con pesos de 4 bits y cómputo int8; `q8` con int8 dinámico en pesos y activaciones; `q8f16` con pesos de 8 bits y cómputo float16; y `yd-q4sf16` (Youni Dynamic) con 4,5 bits de media y cómputo float16. No se detallan datos de entrenamiento, composición del dataset ni procesos de RLHF o DPO, ya que esta publicación no entrena el modelo.

## Capacidades

- Generación de embeddings de texto para recuperación de información (retrieval), con métricas nDCG@10 reportadas sobre los conjuntos bitext-fr-en y squad-en.
- Recuperación bilingüe y multilingüe (el conjunto de evaluación bitext-fr-en alcanza nDCG@10 del 100 % en todas las precisiones).
- Tareas de memoria/recuperación de tokens (métrica "memory tokens-en" reportada como "held").
- Ejecución en múltiples backends: GPU con CUDA, WebGPU, wasm, CPU, NPU y TensorRT, según la precisión elegida.
- Integración con cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js).
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en producción sobre CPU: la variante `q8` (569 MB) o `q4a8` (1.482 MB) permite desplegar un motor de recuperación sin GPU, con 10,4 items/s medidos en CPU para `q4a8` y un consumo de VRAM de 188 MB.
- Recuperación multilingüe en pipelines RAG: el modelo base bge-m3 está orientado a recuperación bilingüe y multilingüe, y las variantes ONNX se integran directamente en pipelines de generación aumentada por recuperación mediante ONNX Runtime.
- Despliegue en navegador: las variantes `q8f16` y `yd-q4sf16` corren en wasm y WebGPU, lo que permite búsqueda semántica del lado del cliente sin servidor.
- Servicio de embeddings en GPU consumer: `fp16` (1.136 MB, 1.710 MB de VRAM) y `yd-q4sf16` (591 MB, 1.460 MB de VRAM) alcanzan 2.695,3 y 2.586,7 items/s respectivamente en una RTX 4070 Ti, adecuados para indexación masiva.
- Aceleración en TensorRT: las variantes `fp8` y `mxfp4` están pensadas para GPUs con soporte FP4/FP8 y para compiladores, útiles en entornos de inferencia de baja latencia.
- Despliegue en NPU: la variante `int16` (1.589 MB) está orientada a aceleradores NPU, útil en dispositivos de borde con ese hardware.
- Deduplicación y clustering de documentos: los embeddings generados permiten agrupar y comparar textos a gran escala usando la variante que mejor se ajuste al hardware disponible.

## Benchmarks y rendimiento

Métricas reportadas por el autor, medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo en las precisiones solo para CPU. La calidad se expresa como la métrica propia de la tarea por conjunto de datos (mayor es mejor para nDCG@10) o como fidelidad al float32 (similitud coseno de las salidas respecto al grafo float32; 1 = idéntico). Velocidad y VRAM son medias sobre los conjuntos de datos.

| Precisión | Tamaño | Ejecuta en | retrieval bitext-fr-en (nDCG@10) | retrieval squad-en (nDCG@10) | memory tokens-en (held) | Velocidad | VRAM |
|---|---|---|---|---|---|---|---|
| fp16 | 1.136 MB | GPU, WebGPU | 100,00 % | 86,82 % | 1797,23 | 2695,3 items/s | 1.710 MB |
| fp8 | 645 MB | CUDA, TensorRT | 100,00 % | 85,80 % | 2161,23 | no disponible | no disponible |
| int16 | 1.589 MB | NPU | 100,00 % | 86,86 % | 3843,73 | no disponible | no disponible |
| mxfp4 | 801 MB | TensorRT (GPUs FP4), compiladores | 100,00 % | 86,56 % | 1797,23 | no disponible | no disponible |
| q4a8 | 1.482 MB | CPU | 100,00 % | 85,72 % | 3465,24 | 10,4 items/s (CPU) | 188 MB |
| q8 | 569 MB | CPU | 100,00 % | 86,47 % | 1155,71 | no disponible | no disponible |
| q8f16 | 922 MB | GPU, wasm | 100,00 % | 86,83 % | 1595,22 | 2565,1 items/s | 1.563 MB |
| yd-q4sf16 | 591 MB | GPU, CPU, wasm (WebGPU cuando ningún MatMul está a 8 bits) | 100,00 % | 86,60 % | 1279,22 | 2586,7 items/s | 1.460 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: entre 188 MB (`q4a8`, CPU) y 1.710 MB (`fp16`, GPU) según la precisión; `q8f16` requiere 1.563 MB y `yd-q4sf16` 1.460 MB en GPU.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti (12 GB); las variantes `fp8` y `mxfp4` requieren GPUs con soporte FP8 o FP4 (TensorRT); `int16` requiere NPU.
- Cabe en GPU consumer: sí, todas las variantes GPU caben holgadamente en una RTX 4070 Ti y en GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, wasm, TensorRT y NPU.
- Latencia y throughput: 2.695,3 items/s para `fp16`, 2.586,7 items/s para `yd-q4sf16`, 2.565,1 items/s para `q8f16` y 10,4 items/s para `q4a8` en CPU. No se reportan latencias individuales ni cifras para `fp8`, `int16` ni `mxfp4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bge-m3-ONNX | no disponible (base XLM-RoBERTa) | no disponible | ONNX (8 precisiones) | MIT | Hugging Face |
| BAAI/bge-m3 | no disponible | no disponible | safetensors (formato original) | MIT | Hugging Face |
| Otras conversiones ONNX de bge-m3 | no disponible | no disponible | ONNX | MIT (heredada) | no disponible en la información proporcionada |

La comparativa se limita al modelo original y a esta conversión, ya que no se dispone de datos de otras alternativas en la información proporcionada. La diferencia principal frente al original es el formato (ONNX frente a safetensors) y la disponibilidad de ocho precisiones cuantizadas con métricas de calidad y velocidad medidas.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La model card no documenta sesgos conocidos ni tasas de alucinación; al ser un encoder de recuperación, el riesgo principal es la recuperación de documentos irrelevantes, no la generación de contenido falso.
- No se detallan los idiomas soportados en esta publicación; la cobertura multilingüe debe verificarse contra la model card de BAAI/bge-m3.
- No se especifica la longitud máxima de contexto en la información disponible.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin el original.
- Las cifras de velocidad y VRAM solo se midieron en una RTX 4070 Ti con ONNX Runtime 1.29; pueden variar en otro hardware o versión del runtime.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base BAAI/bge-m3.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-m3-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-m3
