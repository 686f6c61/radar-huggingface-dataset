# Younicorn/nsfw-classifier-ONNX

## Resumen

`Younicorn/nsfw-classifier-ONNX` es un repositorio de grafos ONNX cuantizados de un clasificador de imagenes para deteccion de contenido NSFW (no apto para todo publico), derivado de `onnx-community/nsfw-classifier-ONNX`. Lo publica el usuario Younicorn y su proposito es ofrecer el mismo modelo en varias precisiones (fp16, q8f16, int16 y q8) dentro de un unico repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM) pueda cargarlo directamente.

El modelo base emplea una arquitectura ViT (Vision Transformer) para clasificacion de imagenes, segun las etiquetas del repositorio. El repo ocupa 0,4 GB e incluye los pesos externos (`*.onnx_data`) junto a cada grafo. La relevancia practica esta en la modularidad de precisiones: permite elegir entre maxima fidelidad (fp16) y minimo consumo (q8, 87 MB y 114 MB de memoria en carga ligera) segun el entorno de despliegue, incluido el navegador.

No se dispone de informacion sobre el numero de parametros del modelo, los idiomas soportados ni la composicion del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) para clasificacion de imagenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | fp16, q8f16 (pesos int8, computo fp16), int16 (activaciones int16, pesos int8, A16W8), q8 (int8 dinamico en pesos y activaciones) |
| Idiomas soportados | no disponible (clasificador de imagenes) |
| Licencia | other / base-model-licence (heredada de `onnx-community/nsfw-classifier-ONNX`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repo | 0,4 GB |
| Pipeline | image-classification |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes basado en Vision Transformer (ViT), segun las etiquetas del repositorio. El autor no documenta en la model card el numero de capas, dimensiones ocultas, resolucion de entrada ni el procedimiento de entrenamiento del modelo base. Tampoco se indica si hubo ajuste fino, RLHF/DPO (no aplicable en un clasificador) ni la composicion del dataset.

La innovacion tecnica destacable de este repositorio concreto es la ingenieria de cuantizacion y empaquetado: se publican cuatro precisiones en un mismo repo con pesos externos, y se eliminaron las variantes que perdian calidad o no aportaban ganancia. El autor reporta fidelidad medida como similitud coseno frente al grafo float32 de referencia (que no se publica) y calidad medida en el conjunto `moderation nsfw-coco` (porcentaje de acierto en la clase NSFW). Las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

## Capacidades

- Clasificacion binaria o de moderacion de imagenes en la categoria NSFW (contenido no apto para todo publico).
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecucion en navegador con `onnxruntime-web` 1.30 o superior; el proveedor WebGPU requiere importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`.
- Ejecucion en NPU mediante la variante `int16` (A16W8) con WebNN.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues: es exclusivamente un clasificador de imagenes.
- No se documentan modos especiales (thinking, vision generativa, audio) porque el modelo es un clasificador visual.

## Casos de uso

- Moderacion de contenido en plataformas UGC: el clasificador puede filtrar imagenes subidas por usuarios antes de publicarlas, usando la variante `fp16` en GPU (135,2 imagenes/s) o `q8` en CPU (13,9 imagenes/s) segun el presupuesto de infraestructura.
- Moderacion en el navegador (edge): con `q8f16` (92 MB) o `fp16` (172 MB) y WebGPU, la comprobacion puede ejecutarse en el cliente antes de subir la imagen al servidor, reduciendo coste de ancho de banda y latencia.
- Filtrado previo en pipelines de entrenamiento de modelos generativos: descartar imagenes NSFW de un dataset antes de alimentar un modelo de difusion o un VLM, usando la variante `q8` en CPU por su bajo consumo (114 MB).
- Clasificacion por lotes en servidores sin GPU: la variante `q8` (87 MB, 13,9 imagenes/s en un i7-8700K) permite procesar volumenes moderados en CPU dedicada.
- Despliegue en dispositivos de borde con NPU: la variante `int16` (A16W8, 89 MB) esta pensada para NPU, WebNN y WASM, adecuada para aplicaciones moviles o embebidas.
- Integracion en aplicaciones de escritorio multiplataforma: al ser grafos ONNX con pesos externos, pueden cargarse desde C++, C# o Python con ONNX Runtime sin dependencias de framework de deep learning.
- Auditoria de contenido en foros y comunidades: clasificacion automatica de imagenes adjuntas con umbral configurable por el operador, aprovechando la calidad reportada del 72,50-73,50 % en `moderation nsfw-coco`.

## Benchmarks y rendimiento

El autor reporta calidad (acierto en la clase NSFW del conjunto `moderation nsfw-coco`, en %) y rendimiento de cada precision. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un clasificador de imagenes.

| Precision | Tamano | Ejecuta en | Calidad (nsfw-coco, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 172 MB | GPU, CPU, WebGPU, WASM | 72,50 | 135,2 imagenes/s (GPU) | 453 MB |
| q8f16 | 92 MB | GPU, CPU, WebGPU, WASM | 72,50 | 129,5 imagenes/s (GPU) | 361 MB |
| int16 | 89 MB | NPU, CPU, WebNN, WASM | 72,67 | no medida | no medida |
| q8 | 87 MB | CPU, WASM | 73,50 | 13,9 imagenes/s (CPU) | 114 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. La fidelidad frente al grafo float32 no se reporta como numero en la tabla; el autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas.

## Requisitos de hardware

- VRAM estimada: no se reporta VRAM especifica; la memoria de proceso en carga ligera es de 453 MB (`fp16`) y 361 MB (`q8f16`) en GPU. La variante `q8` usa 114 MB en CPU.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. Cualquier GPU con soporte CUDA y al menos ~0,5 GB de memoria libre deberia poder cargar las variantes `fp16` y `q8f16`.
- Cabe en GPU de consumo: si, las variantes `fp16` (172 MB) y `q8f16` (92 MB) son ligeras y caben en GPUs de consumo como la RTX 4070 Ti medida; no se reportan pruebas en GPUs de gama inferior.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ para WebGPU y WASM, WebNN para NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador ONNX.
- Latencia y throughput: 135,2 imagenes/s (`fp16`, GPU), 129,5 imagenes/s (`q8f16`, GPU) y 13,9 imagenes/s (`q8`, CPU) en el hardware medido. Para `int16` no se reportan velocidad ni memoria.

## Comparativa con modelos similares

No se dispone de datos de otros clasificadores NSFW en la informacion proporcionada para establecer una comparativa cuantitativa. La unica referencia directa es el modelo base del que deriva:

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/nsfw-classifier-ONNX | ONNX (pesos externos) | fp16, q8f16, int16, q8 | other / base-model-licence | Hugging Face (79 descargas) |
| onnx-community/nsfw-classifier-ONNX (base) | ONNX | no disponible | other / base-model-licence | Hugging Face |

No se conocen en la informacion proporcionada alternativas comparables de otros autores.

## Limitaciones y advertencias

- Es un clasificador de moderacion con calidad reportada del 72,50-73,50 % en `moderation nsfw-coco`: el margen de error es significativo (aproximadamente 1 de cada 4 imagenes podria clasificarse incorrectamente en ese conjunto), por lo que no debe usarse como unico filtro en produccion sin revision humana o umbrales calibrados.
- Riesgo de falsos positivos y falsos negativos en contenido ambiguo, artistico o medico; no se documentan sesgos especificos.
- La licencia es `other` con nombre `base-model-licence` y enlace al modelo base: las condiciones exactas de uso comercial no estan detalladas en la model card y deben consultarse en el repositorio de `onnx-community/nsfw-classifier-ONNX`.
- El grafo float32 de referencia no se publica; las variantes cuantizadas son las unicas disponibles.
- En navegador, la variante `q8f16` no carga con el proveedor WebGPU antiguo del import `onnxruntime-web` estandar, y algunos grafos `fp16` dan salidas incorrectas en ese caso; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- La variante `q8` solo esta pensada para CPU y WASM (no GPU); `int16` esta orientada a NPU, CPU, WebNN y WASM.
- No se documentan idiomas ni resolucion de entrada; el modelo es exclusivamente visual y no procesa texto.
- El repositorio tiene muy poca traccion (79 descargas, 0 likes) y fue actualizado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nsfw-classifier-ONNX
- Modelo base: https://huggingface.co/onnx-community/nsfw-classifier-ONNX
- Enlace de licencia declarado: https://huggingface.co/onnx-community/nsfw-classifier-ONNX
