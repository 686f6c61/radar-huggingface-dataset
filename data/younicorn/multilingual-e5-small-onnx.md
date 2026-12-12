# Younicorn/multilingual-e5-small-ONNX

## Resumen

Younicorn/multilingual-e5-small-ONNX es una redistribucion en formato ONNX del modelo de embeddings multilingue intfloat/multilingual-e5-small, publicado por el usuario Younicorn. No se trata de un modelo nuevo ni de un reentrenamiento: es un empaquetado que convierte los pesos originales a grafos ONNX en multiples precisiones (fp16, fp8, int16, mxfp4, q4f16, q8 y una variante propia denominada yd-q4mf16), todas ellas alojadas en un unico repositorio. El objetivo es facilitar el despliegue del modelo base en cualquier runtime compatible con ONNX Runtime, incluyendo Python, C++, C# o transformers.js.

El modelo subyacente es un transformer tipo BERT de tipo encoder, pensado exclusivamente para generar embeddings de frases y pasajes, no para generacion de texto. Se usa habitualmente como recuperador denso en sistemas RAG y en busquedas semanticas multilingues. El repositorio tiene un tamano de 1,4 GB, lo que refleja que contiene todas las variantes de precision a la vez, no una sola.

La relevancia de este empaquetado es practica: permite elegir el compromiso entre calidad, velocidad y consumo de VRAM o CPU segun el hardware, con metricas medidas por el autor en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La licencia MIT del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (modelo base intfloat/multilingual-e5-small) |
| Parametros totales | no disponible (el modelo base e5-small tiene del orden de 118 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (4 bits, bloques de 32), q4f16 (4 bits con computo fp16), q8 (int8 dinamico), yd-q4mf16 (Youni Dynamic, 4,85 bits de media con computo fp16) |
| Idiomas soportados | no disponible (el modelo base e5 es multilingue, pero no se detalla la lista) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base intfloat/multilingual-e5-small, un encoder transformer de tipo BERT orientado a embeddings. Este repositorio no aporta informacion sobre el entrenamiento original: no se detallan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO, ya que se trata de un modelo de embeddings y no de generacion. Tampoco se describe el proceso de conversion a ONNX mas alla de indicar que los grafos float32 sirven de referencia y no se publican.

La innovacion tecnica del repositorio esta en el empaquetado multprecision. Cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos al lado. Destaca la variante propia `yd-q4mf16` (Youni Dynamic), que promedia 4,85 bits con computo en float16 y esta pensada para GPU, CPU y wasm, con soporte de WebGPU cuando ninguna MatMul queda a 8 bits. El autor indica que las variantes que perdian calidad fueron eliminadas y no se listan.

## Capacidades

- Generacion de embeddings de frases y pasajes para busqueda semantica y recuperacion densa.
- Recuperacion bilingue y multilingue (se reportan metricas en bitext-fr-en y squad-en).
- Evaluacion de similitud semantica y tareas de memoria/asociacion (metrica "memory tokens-en").
- Ejecucion en multiples runtimes ONNX: Python, C++, C#, transformers.js.
- Despliegue en GPU, CPU, WebGPU, NPU (variante int16) y TensorRT (fp8, mxfp4).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de embeddings.

## Casos de uso

- Busqueda semantica multilingue en produccion: el modelo genera embeddings de consultas y documentos para un indice vectorial; la variante q8 o yd-q4mf16 permite servirlo en CPU con bajo consumo.
- Recuperacion aumentada (RAG): como recuperador denso en pipelines de preguntas y respuestas, con la variante fp16 en GPU para maximizar throughput (6318 items/s medidos).
- Deduplicacion y clustering de documentos: calcular similitud coseno entre embeddings para agrupar textos similares en corpus grandes.
- Clasificacion de texto por similitud a prototipos: comparar embeddings de entradas contra embeddings de etiquetas, sin entrenar un clasificador adicional.
- Despliegue en el navegador: la variante yd-q4mf16 con WebGPU/wasm permite ejecutar el modelo en cliente mediante transformers.js.
- Sistemas de recomendacion basados en contenido: indexar embeddings de items y recuperar los mas proximos a la consulta del usuario.
- Filtrado previo en pipelines de moderacion o enrutado: usar embeddings para dirigir consultas a un modelo mayor solo cuando sea necesario.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La calidad se expresa como metrica de la tarea (mayor es mejor en ndcg10 y en "held"); la velocidad y la VRAM son medias sobre los datasets.

| Precision | Tamano | Ejecuta en | retrieval bitext-fr-en (ndcg10) | retrieval squad-en (ndcg10) | memory tokens-en (held) | Velocidad (items/s) | VRAM |
|---|---|---|---|---|---|---|---|
| fp16 | 235 MB | GPU, WebGPU | 97,17 % | 87,22 % | 879,22 | 6318,3 | 1097 MB |
| fp8 | 118 MB | CUDA, TensorRT | 96,66 % | 87,51 % | 953,22 | no disponible | no disponible |
| int16 | 407 MB | NPU | 97,30 % | 87,22 % | 1800,68 | no disponible | no disponible |
| mxfp4 | 204 MB | TensorRT (FP4), compiladores | 97,21 % | 86,74 % | 881,22 | no disponible | no disponible |
| q4f16 | 205 MB | GPU, WebGPU | 98,24 % | 85,51 % | 843,22 | 6612,9 | 585 MB |
| q8 | 118 MB | CPU | 98,38 % | 85,38 % | 1181,62 | no disponible | no disponible |
| yd-q4mf16 | 79 MB | GPU, CPU, wasm | 97,32 % | 87,04 % | 723,22 | 8159,4 | 435 MB |

No se aportan resultados de benchmarks estandar de embeddings (MTEB, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM medida: 1097 MB con fp16, 585 MB con q4f16 y 435 MB con yd-q4mf16.
- GPU de referencia de las mediciones: NVIDIA RTX 4070 Ti (12 GB); cabe holgadamente en cualquier GPU consumer moderna.
- Variantes para hardware especifico: fp8 en CUDA/TensorRT, mxfp4 en GPU con FP4 y TensorRT, int16 en NPU.
- Variantes para CPU: q8 (int8 dinamico) y yd-q4mf16 (tambien wasm/WebGPU).
- Despliegue mediante ONNX Runtime en Python, C++, C#, transformers.js y TensorRT.
- Throughput medido: 8159,4 items/s con yd-q4mf16, 6612,9 con q4f16 y 6318,3 con fp16. No hay datos de latencia individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-small-ONNX | no disponible (base e5-small) | no disponible | ONNX multprecision | MIT | Empaquetado del base; metricas propias en retrieval |
| intfloat/multilingual-e5-small | no disponible (aprox. 118 M) | no disponible | safetensors/PyTorch | MIT | Modelo original del que deriva este repo |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no sirve para chat, codigo ni razonamiento.
- No se documentan sesgos conocidos ni evaluaciones de robustez del modelo base en esta ficha.
- Riesgo de alucinacion no aplica directamente, pero la recuperacion puede devolver pasajes irrelevantes si el indice o las consultas estan mal formuladas.
- La lista de idiomas soportados no se detalla; el caracter multilingue se hereda del modelo base sin confirmacion explicita.
- Las metricas de calidad y velocidad son mediciones del autor en un hardware concreto y no equivalen a resultados en MTEB.
- El repositorio tiene 0 descargas y 0 likes y fue creado en una fecha futura (2026-12-12), lo que sugiere que puede ser un empaquetado reciente o no validado por la comunidad.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base intfloat/multilingual-e5-small.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-small-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
