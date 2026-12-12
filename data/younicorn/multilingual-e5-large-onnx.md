# Younicorn/multilingual-e5-large-ONNX

## Resumen

Younicorn/multilingual-e5-large-ONNX es una conversión a formato ONNX del modelo de embeddings intfloat/multilingual-e5-large, publicado por el usuario Younicorn. El modelo original es un encoder basado en XLM-RoBERTa desarrollado por Microsoft (equipo intfloat) para generar representaciones vectoriales de texto multilingüe, orientado a tareas de recuperación, similitud semántica y clasificación. Esta versión no altera la arquitectura ni los pesos de forma sustancial: su aportación es empaquetar el modelo en grafos ONNX en múltiples precisiones (fp16, fp8, int16, mxfp4, q4f16, q8 y una variante propia yd-q4sf16) para su despliegue en ONNX Runtime en GPU, CPU, NPU y WebGPU.

La relevancia de esta ficha está en la portabilidad: al ofrecer todas las precisiones en un único repositorio con pesos externos (`*.onnx_data`), cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar el modelo directamente sin depender de la pila de PyTorch. Las mediciones de calidad y rendimiento incluidas en la model card se realizaron sobre una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29, y cubren tareas de recuperación (retrieval) sobre los conjuntos bitext-fr-en y squad-en.

El modelo es de tipo encoder y no generativo: produce embeddings, no texto. Su tamaño ronda los 560 millones de parámetros en el modelo base, con un repositorio de 5,3 GB que incluye todas las precisiones. La licencia es MIT, heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), exportado a ONNX |
| Parámetros totales | no disponible en la información proporcionada (modelo base intfloat/multilingual-e5-large, ~560 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4, q4f16, q8 (int8 dinámico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base es multilingüe) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente, intfloat/multilingual-e5-large, es un encoder transformer de la familia XLM-RoBERTa entrenado para generar embeddings de texto. Esta publicación no entrena ningún modelo nuevo: se limita a exportar los grafos del modelo original a ONNX en distintas precisiones. Los grafos float32 son la referencia a partir de la cual se construyen las demás variantes, pero no se publican. Las variantes que perdían calidad fueron descartadas y no aparecen listadas.

Las precisiones incluidas son: `fp16` (pesos y cómputo en float16), `fp8` (pesos y activaciones FP8 E4M3, W8A8), `int16` (activaciones int16 y pesos int8, A16W8), `mxfp4` (pesos en float de 4 bits con bloques de 32), `q4f16` (pesos de 4 bits con cómputo float16), `q8` (int8 dinámico en pesos y activaciones) y `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con cómputo float16). No se detalla en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que no se puede ampliar ese punto.

## Capacidades

- Generación de embeddings de texto para recuperación (retrieval) y búsqueda semántica.
- Similitud semántica entre pares de frases y detección de duplicados.
- Clasificación de texto y clustering a partir de representaciones vectoriales.
- Soporte multilingüe heredado del modelo base (no se detallan los idiomas concretos en la información disponible).
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, NPU y CPU.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Búsqueda semántica en producción: el grafo `q8` o `yd-q4sf16` permite indexar y consultar grandes volúmenes de documentos en CPU sin GPU dedicada, manteniendo una calidad de recuperación cercana a float32 (ndcg10 de 99,66 % y 99,71 % en bitext-fr-en respectivamente).
- Recuperación aumentada (RAG) en aplicaciones web: la variante `q4f16` o `fp16` se ejecuta en WebGPU y permite calcular embeddings en el navegador con transformers.js, reduciendo la dependencia de servidores.
- Deduplicación y clustering de corpus multilingües: el modelo base es multilingüe, por lo que puede agrupar documentos en distintos idiomas en un mismo espacio vectorial.
- Clasificación de tickets de soporte: se generan embeddings de cada ticket y se entrenan clasificadores ligeros encima, con despliegue en CPU mediante `q8`.
- Motor de recomendación de contenido: similitud entre embeddings de artículos o productos para sugerencias en tiempo real, con latencia baja gracias a las variantes cuantizadas.
- Despliegue en dispositivos con NPU: la variante `int16` está pensada para NPUs, útil en entornos de borde donde no hay GPU disponible.
- Evaluación de calidad de recuperación en pipelines CI: los grafos ONNX permiten ejecutar tests de regresión de embeddings sin instalar PyTorch.

## Benchmarks y rendimiento

Los datos de la model card miden calidad de recuperación (ndcg10) y velocidad/VRAM en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

| Precisión | Tamaño | Ejecuta en | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 1.118 MB | GPU, WebGPU | 99,88 % | 91,91 % | 2063,1 items/s | 1.715 MB |
| fp8 | 561 MB | CUDA, TensorRT | 99,83 % | 91,50 % | no medida | no medida |
| int16 | 1.332 MB | NPU | 99,83 % | 91,74 % | no medida | no medida |
| mxfp4 | 675 MB | TensorRT (GPU FP4), compiladores | 99,63 % | 90,91 % | no medida | no medida |
| q4f16 | 684 MB | GPU, WebGPU | 99,54 % | 91,23 % | 2111,3 items/s | 1.301 MB |
| q8 | 561 MB | CPU | 99,66 % | 91,01 % | no medida | no medida |
| yd-q4sf16 | 351 MB | GPU, CPU, wasm | 99,71 % | 91,44 % | 1981,0 items/s | 1.082 MB |

## Requisitos de hardware

- VRAM estimada: entre 1.082 MB (`yd-q4sf16`) y 1.715 MB (`fp16`) en la RTX 4070 Ti medida; el resto de precisiones no tienen cifra de VRAM publicada.
- GPU recomendadas: RTX 4070 Ti (medida), cualquier GPU con soporte CUDA para `fp16`, `q4f16` y `yd-q4sf16`; GPUs con FP4 para `mxfp4`; TensorRT para `fp8`.
- Cabe en GPU de consumo: sí, todas las variantes medidas caben en 12 GB e incluso en GPUs con menos memoria; `yd-q4sf16` (351 MB) es la más ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, NPU y CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no aplican a un encoder ONNX.
- Latencia y throughput: 2063,1 items/s (`fp16`), 2111,3 items/s (`q4f16`) y 1981,0 items/s (`yd-q4sf16`) en la RTX 4070 Ti; el resto de precisiones no tienen cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-large-ONNX | ~560 M (base) | no disponible | ndcg10 hasta 99,88 % (bitext-fr-en) | MIT | ONNX en HF |
| intfloat/multilingual-e5-large | ~560 M | no disponible | referencia float32 del anterior | MIT | PyTorch/safetensors en HF |
| Otras variantes ONNX del mismo base | ~560 M | no disponible | no disponible | MIT | no disponible en la información |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparación cuantitativa más amplia.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento; solo embeddings.
- No se detallan los idiomas soportados ni la longitud máxima de contexto en la información disponible.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente las mediciones de fidelidad.
- Las cifras de velocidad y VRAM solo se midieron en una RTX 4070 Ti con ONNX Runtime 1.29; pueden variar en otro hardware o versión.
- Algunas precisiones (`fp8`, `int16`, `mxfp4`, `q8`) no tienen datos de velocidad ni VRAM publicados.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Riesgo de sesgos y alucinaciones inherente al modelo base, no evaluado en esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-large-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
