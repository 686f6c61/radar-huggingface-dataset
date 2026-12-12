# Younicorn/siglip2-base-patch16-224-ONNX

## Resumen

Este repositorio contiene graficos ONNX cuantizados del modelo SigLIP 2 base (patch16, 224 px) de Google, una familia de modelos vision-lenguaje de tipo contraste que sustituye a la primera generacion SigLIP. SigLIP 2 combina un codificador de vision (ViT) con un codificador de texto entrenados de forma conjunta mediante una funcion de perdida sigmoidea, lo que permite calcular similitud entre imagenes y textos sin necesidad de un clasificador separado. El modelo base tiene aproximadamente 375 millones de parametros entre ambos torres y una ventana de contexto de 64 tokens de texto, suficiente para etiquetas y descripciones cortas.

Lo relevante de esta publicacion no es el modelo en si (que es el original de Google), sino el trabajo de empaquetado y cuantizacion realizado por el autor: ofrece once precisiones distintas en un unico repositorio, desde fp16 (751 MB) hasta variantes dinamicas de 4 bits (240 MB), con el objetivo declarado de que cualquier programa de ONNX Runtime pueda cargarlas directamente en Python, C++, C# o transformers.js. Esto facilita el despliegue en entornos heterogeneos (GPU, CPU, NPU, WebGPU, wasm) sin reexportar el modelo.

El repositorio ocupa 5,8 GB en total debido a la acumulacion de todas las precisiones y sus pesos externos. La licencia es Apache 2.0, heredada del modelo original de Google. No se han publicado descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT + codificador de texto, perdida sigmoidea) |
| Parametros totales | no disponible (modelo base SigLIP 2 base, ~375 M estimados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (texto corto; el modelo original usa 64 tokens) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4, q4f16, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es SigLIP 2 base patch16-224 de Google, un modelo de vision-lenguaje de dos torres. La torre de vision es un Vision Transformer con parches de 16x16 píxeles sobre imagenes de 224x224, y la torre de texto es un transformer pequeno. A diferencia de CLIP, que usa softmax contrastivo sobre el lote, SigLIP emplea una perdida sigmoidea por par imagen-texto, lo que mejora la eficiencia en el entrenamiento y permite escalar el tamano del lote sin las limitaciones del contraste global. SigLIP 2 anade sobre la primera version objetivos de entrenamiento adicionales (captioning, localizacion y destilacion de caracteristicas) segun la publicacion de Google.

El repositorio en si no entrena ningun modelo: parte de los pesos de `google/siglip2-base-patch16-224` y genera grafos ONNX en distintas precisiones. Las variantes "yd" (Youni Dynamic) son esquemas de cuantizacion dinamica propios del autor, con medias de bits que van de 4,5 a 9,0 bits por peso y computo en float16. La model card indica que las variantes que perdian calidad fueron eliminadas y no se listan, y que los grafos float32 de referencia no se publican. No se detalla el dataset de calibracion ni el procedimiento exacto de cuantizacion.

## Capacidades

- Calculo de similitud imagen-texto (zero-shot classification, retrieval).
- Generacion de embeddings de imagen y de texto para busqueda semantica multimodal.
- Clasificacion zero-shot de imagenes con etiquetas arbitrarias en texto.
- Retrieval imagen-a-texto y texto-a-imagen.
- Base para sistemas de moderacion o filtrado por contenido visual.
- Capacidades multilingues: no disponible (no se especifica en la informacion).
- Tool calling / function calling: no disponible (no es un modelo generativo de instrucciones).
- Modo thinking, vision generativa o audio: no disponible.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se generan embeddings de las imagenes con la torre de vision y del texto de consulta con la torre de texto; la similitud del coseno permite recuperar las imagenes mas relevantes sin etiquetas manuales.
- Clasificacion zero-shot en produccion: se definen las clases como textos ("foto de un perro", "foto de un coche") y se elige la de mayor similitud, util para triaje de contenido en pipelines de ingestion.
- Moderacion de contenido visual: comparar imagenes entrantes contra descripciones de categorias prohibidas para un primer filtro automatico antes de revision humana.
- Deduplicacion y agrupamiento de imagenes: los embeddings permiten agrupar imagenes visualmente similares en grandes almacenes sin necesidad de hashes exactos.
- Anotacion asistida de datasets: preetiquetar imagenes con descripciones candidatas generadas por un LLM y verificar su ajuste con el modelo, reduciendo el coste de anotacion manual.
- Despliegue en el navegador o en el borde: las variantes `yd-q4sf16` (240 MB) y `yd-q4mf16` (256 MB) caben en entornos con poca memoria y se ejecutan en WebGPU o wasm via ONNX Runtime, lo que permite busqueda multimodal en cliente sin enviar imagenes al servidor.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, se cargan directamente desde ONNX Runtime en C# o C++ sin dependencias de Python.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (ImageNet zero-shot, COCO retrieval, etc.). Solo proporciona una metrica de fidelidad a float32 (similitud del coseno de las salidas respecto al grafo float32) por precision:

| Precision | Tamano | Fidelidad a float32 | Plataforma |
|---|---|---|---|
| fp16 | 751 MB | 1.000 | GPU, WebGPU |
| fp8 | 379 MB | 0.962 | CUDA, TensorRT |
| int16 | 975 MB | 0.999 | NPU |
| q4 | 896 MB | 0.929 | CPU |
| q4f16 | 500 MB | 0.964 | GPU, WebGPU |
| q8f16 | 587 MB | 1.000 | GPU, wasm |
| yd-q4mf16 | 256 MB | 0.980 | GPU, CPU, wasm |
| yd-q4sf16 | 240 MB | 0.974 | GPU, CPU, wasm |
| yd-q4xf16 | 276 MB | 0.981 | GPU, CPU, wasm |
| yd-q8mf16 | 420 MB | 1.000 | GPU, CPU, wasm |
| yd-q8xf16 | 446 MB | 1.000 | GPU, CPU, wasm |

No se han publicado resultados de benchmarks de tarea (exactitud, recall, etc.) en la informacion disponible. Las columnas de velocidad y VRAM aparecen vacias en la model card.

## Requisitos de hardware

- VRAM estimada: desde 240 MB (yd-q4sf16) hasta 975 MB (int16) segun la precision; el repositorio completo ocupa 5,8 GB en disco.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16/fp8/int16; la model card menciona mediciones en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.
- Cabe en GPU de consumo: si, practicamente todas las variantes caben en GPUs de 4 GB o menos; las variantes yd de 240-446 MB caben incluso en entornos integrados.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, TensorRT, NPU.
- Latencia y throughput: no disponibles (la model card deja vacias las columnas de velocidad y VRAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/siglip2-base-patch16-224-ONNX | ~375 M (estimado) | no disponible | Apache 2.0 | ONNX (11 precisiones) | Empaquetado cuantizado del original |
| google/siglip2-base-patch16-224 | ~375 M (estimado) | no disponible | Apache 2.0 | safetensors (PyTorch) | Modelo original, sin cuantizar |
| CLIP ViT-B/16 (openai) | ~150 M | 77 tokens | MIT | PyTorch | Alternativa clasica, perdida softmax |
| SigLIP 2 so400m | no disponible | no disponible | Apache 2.0 | PyTorch | Version mayor de la misma familia |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde a instrucciones; solo calcula embeddings y similitudes.
- La ventana de texto es corta (el modelo original usa 64 tokens), por lo que no admite descripciones largas.
- Las variantes de cuantizacion agresiva (q4, yd-q4sf16) pierden fidelidad respecto a float32 (0,929 y 0,974 respectivamente); en tareas sensibles conviene usar fp16 o yd-q8.
- No se detalla el dataset de calibracion de las cuantizaciones, lo que impide evaluar sesgos introducidos por el proceso.
- Sesgos conocidos del modelo original (SigLIP 2) no se documentan en esta model card; se recomienda consultar la del modelo base.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud puede asignar puntuaciones altas a pares incorrectos en dominios alejados del entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la redaccion habitual de fichas; verificar la vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/siglip2-base-patch16-224-ONNX
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Paper de SigLIP 2: no disponible en la informacion proporcionada
- Blog de Google sobre SigLIP 2: no disponible en la informacion proporcionada
- Documentacion de ONNX Runtime: no disponible en la informacion proporcionada
