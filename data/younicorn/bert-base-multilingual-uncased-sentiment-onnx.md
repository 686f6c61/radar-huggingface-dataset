# Younicorn/bert-base-multilingual-uncased-sentiment-ONNX

## Resumen

`Younicorn/bert-base-multilingual-uncased-sentiment-ONNX` es un repositorio de grafos ONNX derivados de `Xenova/bert-base-multilingual-uncased-sentiment`, un modelo BERT base multilingue sin distincion de mayusculas especializado en clasificacion de texto (analisis de sentimiento con salida de 1 a 5 estrellas). El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles de cada componente del modelo, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente.

El valor anadido del repositorio no es el modelo en si, sino el empaquetado multi-precision: incluye variantes `fp16`, `fp8`, `int16`, `q8`, `q4f16`, `q4a8` y `mxfp4`, con pesos externos en ficheros `*.onnx_data` junto a cada grafo. Esto permite desplegar el clasificador en GPU, CPU, WebGPU, WASM o NPU segun las restricciones de memoria y latencia del entorno.

El modelo base es un transformer encoder BERT-base (aproximadamente 178 millones de parametros en el original multilingue), con licencia MIT, orientado a inferencia de baja latencia en tareas de sentimiento multilingue. El repositorio ocupa 2,3 GB en total y acumula 81 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) exportado a ONNX |
| Parametros totales | no disponible en la ficha (modelo base BERT-base multilingue, ~178 M en el original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), q4f16, q4a8, mxfp4 (bloques de 32) |
| Idiomas soportados | no disponibles (el modelo base es multilingue sin distincion de mayusculas) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder tipo BERT-base, el mismo del modelo base `Xenova/bert-base-multilingual-uncased-sentiment`, que a su vez deriva de la familia BERT multilingue de Google. El modelo original se entrena como clasificador de sentimiento con una cabeza de clasificacion que produce una puntuacion de 1 a 5 estrellas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino adicionales (RLHF, DPO u otras) en la informacion proporcionada.

La innovacion tecnica del repositorio reside en la exportacion y cuantizacion a ONNX. Cada componente se publica en varias precisiones: `fp16` (pesos y computo en float16), `fp8` (pesos y activaciones FP8 E4M3, W8A8), `int16` (activaciones int16 y pesos int8, A16W8), `q8` (int8 dinamico en pesos y activaciones), `q4f16` (pesos de 4 bits con computo float16), `q4a8` (pesos de 4 bits con computo int8) y `mxfp4` (pesos en float de 4 bits en bloques de 32 con una escala compartida, OCP Microscaling). Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. Los grafos float32 de referencia no se publican.

## Capacidades

- Clasificacion de texto para analisis de sentimiento con salida en escala de 1 a 5 estrellas.
- Procesamiento multilingue (el modelo base es multilingue sin distincion de mayusculas; el detalle de idiomas no esta disponible).
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM y NPU.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles, segun las etiquetas del repositorio.
- Inferencia en navegador con ONNX Runtime Web (WebGPU y WASM requieren onnxruntime-web 1.30 o posterior; la importacion simple `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde algunos grafos `fp16` dan salidas incorrectas).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas multilingues en una escala de 1 a 5 estrellas; la variante `q8` (168 MB, 196 MB de memoria) permite procesar lotes en CPU a 31,9 textos/s sin GPU.
- Moderacion de comentarios en tiempo real: con `fp16` en GPU (1149,5 textos/s en una RTX 4070 Ti) se puede puntuar el tono de comentarios de usuarios en un flujo de ingesta antes de publicarlos.
- Clasificacion en el navegador: con WebGPU o WASM y las variantes `q4f16` (213 MB) o `q8` (168 MB) se puede ejecutar el clasificador del lado del cliente sin enviar el texto a un servidor, por ejemplo en formularios de encuestas o feedback.
- Monitorizacion de redes sociales: la variante `fp8` en TensorRT alcanza 1425,6 textos/s, adecuada para puntuar volumenes altos de menciones o tuits en pipelines de analitica.
- Enrutamiento de tickets de soporte: usar la puntuacion de sentimiento como senal para priorizar tickets negativos en un sistema de atencion al cliente, combinado con otras senales de triaje.
- Analisis de encuestas NPS: clasificar respuestas abiertas multilingues en la escala de 1 a 5 para agregar resultados sin etiquetado manual.
- Despliegue en dispositivos con NPU: la variante `int16` (414 MB) esta pensada para NPU, CPU, WebNN y WASM, util en entornos de borde sin GPU dedicada.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card corresponden a la tarea de clasificacion de sentimiento en frances (score en porcentaje) y a mediciones en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = identico).

| Precision | Tamano | Ejecuta en | Calidad (sentiment-fr, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 335 MB | GPU, CPU, WebGPU, WASM | 81,67 | 1149,5 textos/s (GPU) | 605 MB |
| fp8 | 168 MB | TensorRT, CUDA | 82,00 | 1425,6 textos/s | 498 MB |
| int16 | 414 MB | NPU, CPU, WebNN, WASM | 81,33 | no disponible | no disponible |
| q8 | 168 MB | CPU, WASM | 81,33 | 31,9 textos/s | 196 MB |
| q4f16 | 213 MB | GPU, CPU, WebGPU, WASM | 82,00 | 1261,1 textos/s (GPU) | 425 MB |
| q4a8 | 375 MB | CPU, WASM | 81,67 | 9,0 textos/s | 411 MB |
| mxfp4 | 209 MB | TensorRT, CPU | 81,67 | no disponible | no disponible |

Notas: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midio decodificando los mismos pesos a float16, porque ONNX Runtime 1.29 no tiene kernel que compute float de 4 bits en la maquina de prueba; por eso no se da velocidad ni memoria. Los datos de calidad y velocidad corresponden a la tarea de sentimiento en frances, no a MMLU, HumanEval ni GSM8K, que no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada: entre 196 MB (`q8` en CPU) y 605 MB (`fp16` en GPU) segun la precision; el repositorio completo ocupa 2,3 GB en disco.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con CUDA sirve para `fp16`, `fp8` (con TensorRT) y `q4f16`. `mxfp4` esta pensado para GPU que computen FP4.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs de consumo; `q8` e `int16` estan pensadas para CPU, WASM o NPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web (WebGPU y WASM con version 1.30 o posterior para WebGPU), TensorRT para `fp8` y `mxfp4`, WebNN para `int16`.
- Latencia y throughput: 1149,5 textos/s en GPU con `fp16`, 1261,1 textos/s con `q4f16`, 1425,6 textos/s con `fp8` en TensorRT; en CPU, 31,9 textos/s con `q8` y 9,0 textos/s con `q4a8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (sentiment-fr) | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/bert-base-multilingual-uncased-sentiment-ONNX | ~178 M (base BERT-base) | no disponible | 81,33-82,00 % | MIT | ONNX multi-precision |
| Xenova/bert-base-multilingual-uncased-sentiment | ~178 M | no disponible | no disponible | MIT | ONNX / transformers |
| BERT-base-multilingual-uncased (original) | ~178 M | 512 tokens (BERT estandar, no confirmado en la ficha) | no disponible | Apache 2.0 (BERT original) | PyTorch / safetensors |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato. La ventaja diferencial de este repositorio es el empaquetado en siete precisiones ONNX en un solo lugar, que no ofrecen las alternativas listadas.

## Limitaciones y advertencias

- Es un clasificador de sentimiento, no un modelo generativo: no puede responder preguntas, generar texto ni seguir instrucciones.
- Riesgo de alucinacion no aplica como tal, pero la salida es una puntuacion de 1 a 5 estrellas que puede ser imprecisa en textos sarcasticos, ironicos o de dominio especializado.
- La calidad medida (81,33-82,00 %) corresponde a la tarea de sentimiento en frances; el rendimiento en otros idiomas no esta documentado en la informacion disponible.
- La longitud de contexto no esta indicada en la ficha; el modelo base BERT estandar suele limitarse a 512 tokens, pero no se confirma en la informacion proporcionada.
- En navegador, la importacion simple `onnxruntime-web` mantiene el proveedor WebGPU antiguo y algunos grafos `fp16` dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o posterior).
- `mxfp4` no tiene kernel de computo en ONNX Runtime 1.29 en la maquina de prueba; su velocidad y memoria reales no estan medidas.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `Xenova/bert-base-multilingual-uncased-sentiment` y del BERT original.
- El repositorio tiene 81 descargas y 0 likes; es un artefacto reciente (creado en diciembre de 2026) sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bert-base-multilingual-uncased-sentiment-ONNX
- Modelo base: https://huggingface.co/Xenova/bert-base-multilingual-uncased-sentiment
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
