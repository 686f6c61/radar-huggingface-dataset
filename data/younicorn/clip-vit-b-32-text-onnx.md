# Younicorn/clip-ViT-B-32-text-ONNX

## Resumen

`Younicorn/clip-ViT-B-32-text-ONNX` es una distribucion en formato ONNX del codificador de texto del modelo CLIP ViT-B/32, partiendo de la version publicada por Qdrant (`Qdrant/clip-ViT-B-32-text`). El autor, Younicorn, no entrena un modelo nuevo: exporta y cuantiza el codificador de texto original en multiples precisiones (bf16, fp16, fp8, int16, mxfp4, q4f16, q8f16 y variantes propietarias "Youni Dynamic"), empaquetando todos los grafos en un unico repositorio con pesos externos en ficheros `*.onnx_data`.

El modelo resuelve un problema de despliegue: permite ejecutar el encoder de texto de CLIP en cualquier runtime compatible con ONNX (ONNX Runtime en Python, C++, C# o transformers.js) sin necesidad de PyTorch, y elegir el compromiso entre tamano, precision y hardware objetivo. Es relevante para pipelines de busqueda multimodal y generacion de embeddings de texto donde se quiere minimizar huella de memoria y dependencias.

La arquitectura subyacente es el encoder de texto de CLIP ViT-B/32 (transformer de 12 capas, ancho 512, 8 cabezas de atencion, ~63M parametros, contexto de 77 tokens). El repositorio ocupa 1.0 GB e incluye grafos de 40 MB a 141 MB segun precision. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de texto CLIP ViT-B/32 (12 capas, hidden 512, 8 cabezas) |
| Parametros totales | no disponible (el encoder de texto de ViT-B/32 ronda los 63M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CLIP ViT-B/32 usa tipicamente 77 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | bf16, fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4f16, q8f16, yd-q4mf16 (4.85 bits), yd-q4sf16 (4.5 bits), yd-q4xf16 (5.3 bits), yd-q8mf16 (8.4 bits), yd-q8xf16 (9.0 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es el codificador de texto de CLIP ViT-B/32, un transformer encoder que proyecta texto a un espacio de embedding alineado con el codificador de imagen de CLIP. No hay entrenamiento propio por parte de Younicorn: el trabajo consiste en exportar el grafo a ONNX y generar variantes cuantizadas del mismo. Los grafos en float32 son la referencia a partir de la cual se construyen las demas precisiones y no se publican.

La innovacion tecnica esta en las precisiones "Youni Dynamic" (`yd-*`), que usan bits medios variables por tensor (de 4.5 a 9.0 bits) manteniendo computo en float16, y en la cobertura de formatos para hardware diverso: `fp8` para CUDA y TensorRT, `int16` para NPU, `mxfp4` para GPUs FP4 y compiladores, y variantes `q*` para GPU, CPU y wasm. Las variantes que perdian calidad fueron descartadas y no se listan. No se documentan datos de entrenamiento, RLHF ni DPO porque el modelo hereda el entrenamiento original de CLIP.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion multimodal (alineados con el encoder de imagen de CLIP).
- Calculo de similitud texto-imagen cuando se combina con el codificador visual correspondiente.
- Ejecucion en ONNX Runtime desde Python, C++, C# y transformers.js, sin dependencia de PyTorch.
- Despliegue en GPU (CUDA, WebGPU), CPU, wasm y NPU segun la precision elegida.
- Precision configurable con fidelidad al float32 documentada (de 0.971 en mxfp4 a 1.000 en bf16, fp16, int16, q8f16 y yd-q8*).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de texto, no un modelo generativo.
- No dispone de modo thinking, vision ni audio (la vision reside en el encoder de imagen, no en este repositorio).

## Casos de uso

- Busqueda semantica de documentos: generar embeddings de consultas y pasajes con el grafo `q8f16` o `yd-q8mf16` (fidelidad 1.000 al float32) e indexarlos en una base vectorial como Qdrant, reduciendo el coste de inferencia frente a fp32.
- Recuperacion multimodal texto-imagen: usar este encoder de texto junto al encoder de imagen de CLIP ViT-B/32 para calcular similitudes y construir sistemas de busqueda por imagen o por descripcion.
- Despliegue en el navegador: la variante `yd-q4sf16` (40 MB) o `q8f16` (92 MB) permite ejecutar el encoder en wasm o WebGPU via transformers.js para busqueda local sin servidor.
- Clasificacion zero-shot de texto: aprovechar los embeddings de CLIP para comparar textos contra etiquetas descriptivas y clasificar sin entrenamiento adicional.
- Sistemas de recomendacion basados en contenido: generar vectores de descripciones de productos y calcular vecindad para recomendaciones, eligiendo `fp16` en GPU para maximizar fidelidad (1.000) con 127 MB.
- Pipelines de deduplicacion y clustering de textos: procesar grandes volumenes en CPU con `yd-q4mf16` (43 MB) o `yd-q4sf16` (40 MB) para agrupar documentos por similitud coseno.
- Despliegue en edge o NPU: usar la variante `int16` (141 MB, fidelidad 1.000) en aceleradores con soporte de enteros de 16 bits.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un encoder de texto. El autor reporta unicamente la fidelidad al float32 (similitud coseno de las salidas frente al grafo float32 en entradas reales) y el tamano de cada grafo:

| Precision | Tamano | Fidelidad a float32 | Hardware |
|---|---|---|---|
| bf16 | 127 MB | 1.000 | CUDA |
| fp16 | 127 MB | 1.000 | GPU, WebGPU |
| fp8 | 64 MB | 0.998 | CUDA, TensorRT |
| int16 | 141 MB | 1.000 | NPU |
| mxfp4 | 72 MB | 0.971 | TensorRT (GPUs FP4), compiladores |
| q4f16 | 73 MB | 0.987 | GPU, WebGPU |
| q8f16 | 92 MB | 1.000 | GPU, wasm |
| yd-q4mf16 | 43 MB | 0.990 | GPU, CPU, wasm |
| yd-q4sf16 | 40 MB | 0.990 | GPU, CPU, wasm |
| yd-q4xf16 | 59 MB | 0.994 | GPU, CPU, wasm |
| yd-q8mf16 | 71 MB | 1.000 | GPU, CPU, wasm |
| yd-q8xf16 | 75 MB | 1.000 | GPU, CPU, wasm |

No se aportan cifras de velocidad ni de VRAM en la informacion disponible; el autor indica que solo se medirian en las condiciones propias de cada precision y que no hay datos para `mxfp4`, `fp8` ni `int16`.

## Requisitos de hardware

- VRAM estimada: entre 40 MB (`yd-q4sf16`) y 141 MB (`int16`) de pesos; el consumo real depende del runtime y del batch, pero es muy inferior a 1 GB en todos los casos.
- GPUs recomendadas: cualquier GPU con CUDA para `bf16`, `fp16`, `fp8` y `q*`; GPUs con soporte FP4 (TensorRT) para `mxfp4`; NPU con enteros de 16 bits para `int16`.
- Cabe en cualquier GPU consumer: el autor midio en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, y los grafos de 40-141 MB caben incluso en GPUs de gama baja o en iGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js (wasm y WebGPU), TensorRT para `fp8` y `mxfp4`.
- Latencia y throughput: no disponibles; la model card no publica cifras de velocidad medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/clip-ViT-B-32-text-ONNX | no disponible (~63M en el encoder original) | no disponible (77 tokens tipicos) | ONNX multi-precision | MIT | Hugging Face |
| Qdrant/clip-ViT-B-32-text | no disponible | no disponible | PyTorch/safetensors | no disponible en la informacion | Hugging Face |
| CLIP ViT-B/32 original (OpenAI) | ~63M en el encoder de texto | 77 tokens | PyTorch | MIT | Hugging Face / OpenAI |

La ventaja frente al modelo base de Qdrant es la ausencia de dependencia de PyTorch y la eleccion de precision (de 40 MB a 141 MB) con fidelidad documentada. Frente al CLIP original, ofrece grafos optimizados para ONNX Runtime y despliegue en wasm, CPU y NPU. No se dispone de datos de rendimiento comparativo mas alla de la fidelidad al float32.

## Limitaciones y advertencias

- Es un encoder de texto, no un modelo generativo: no produce texto, codigo ni razonamiento; su unica salida son embeddings.
- La fidelidad al float32 no es perfecta en todas las precisiones: `mxfp4` baja a 0.971 y `q4f16` a 0.987, lo que puede afectar a la calidad de recuperacion en tareas sensibles.
- No se documentan sesgos, idiomas soportados ni evaluaciones de robustez; hereda los sesgos del CLIP original, no analizados en la model card.
- El contexto esta limitado al diseno original de CLIP ViT-B/32 (tipicamente 77 tokens); textos mas largos requieren truncado o troceado.
- Licencia MIT, que permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin acceso al modelo base.
- El rendimiento real depende del runtime y del hardware; no hay cifras de latencia ni throughput para planificar capacidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/clip-ViT-B-32-text-ONNX
- Modelo base: https://huggingface.co/Qdrant/clip-ViT-B-32-text
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
