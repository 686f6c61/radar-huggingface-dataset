# Younicorn/opus-mt-tr-en-ONNX

## Resumen

`Younicorn/opus-mt-tr-en-ONNX` es un repositorio de grafos ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tr-en`, desarrollado por el usuario Younicorn a partir del modelo base de Helsinki-NLP. Su proposito es ofrecer el modelo en multiples precisiones numéricas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un unico repositorio, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, o el navegador via WebGPU y WASM) pueda cargarlos directamente para traducir de turco (tr) a ingles (en).

El modelo base sigue la arquitectura Marian (transformer encoder-decoder) y esta especializado en la direccion turco-ingles del corpus OPUS. La relevancia de esta publicación reside en su optimizacion para despliegue: incluye mediciones de fidelidad frente al grafo float32 (similitud coseno), velocidad y memoria sobre una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K, con opciones que caben en CPU, NPU y navegador.

El repositorio se publico el 27 de diciembre de 2026 y se actualizo el 31 de diciembre de 2026, con 31 descargas y 0 likes en el momento de la consulta. Tamaño total del repositorio: 2.7 GB. Licencia apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) del modelo base Helsinki-NLP/opus-mt-tr-en |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatica), q8 (int8 dinamica), yd-q4sf16 (4.5 bits de media, computo fp16), mxfp4 (pesos 4-bit float en bloques de 32) |
| Idiomas soportados | tr, en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

Detalles adicionales de precisiones medidas por el autor (RTX 4070 Ti 12 GB + Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano cargado | Dispositivos | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 218 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39.8 runs/s (GPU) | 1,239 MB |
| fp8 | 168 MB | TensorRT, CUDA | 0.997 | no disponible | no disponible |
| int16 | 169 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 169 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.988 | 41.0 runs/s (CPU) | 708 MB |
| q8 | 110 MB | CPU, WASM | 0.989 | 16.4 runs/s | 342 MB |
| yd-q4sf16 | 161 MB | GPU, CPU, WASM | 0.986 | 34.8 runs/s (GPU) | 983 MB |
| mxfp4 | 153 MB | TensorRT, CPU | 0.978 | no disponible | no disponible |

El autor indica que los grafos float32 son la referencia y no se publican, y que las variantes que perdian calidad o no aportaban nada fueron eliminadas. Una ejecucion ("run") se define como una llamada a cada componente sobre entradas grabadas.

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-tr-en` es un modelo Marian de traduccion automatica, una arquitectura transformer encoder-decoder entrenada especificamente para la tarea de traduccion de turco a ingles sobre el corpus paralelo OPUS. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el modelo original de Helsinki-NLP sigue el pipeline estandar de este proyecto (Marian NMT).

La aportacion de este repositorio no es arquitectonica sino de despliegue: conversiones de los grafos del modelo base a ONNX en varias precisiones, con pesos externos (`*.onnx_data`) alojados junto a los grafos. Las precisiones incluyen tanto cuantizaciones estaticas como dinamicas, esquemas de activaciones y pesos reducidos (A16W8, W8A8), cuantizacion mixta personalizada (yd-q4sf16, "Youni Dynamic", 4.5 bits de media con computo fp16) y microescalado MXFP4 (OCP Microscaling, 4-bit float en bloques de 32 con una escala compartida). Para WebGPU se recomienda usar el proveedor WebGPU de ONNX Runtime via `onnxruntime-web/webgpu` (version 1.30 o posterior); la importacion generica `onnxruntime-web` mantiene un proveedor WebGPU mas antiguo en el que algunos grafos fp16 producen salidas incorrectas. WASM funciona con cualquiera de las dos importaciones.

## Capacidades

- Traduccion automatica de texto de turco a ingles (pipeline translation, direccion tr -> en).
- Ejecucion de inferencia en CPU, GPU, NPU y navegador (WebGPU y WASM).
- Multiples precisiones con compromisos controlados entre fidelidad, tamano y velocidad (desde fp16 con fidelidad 1.000 hasta mxfp4 con fidelidad 0.978).
- Compatibilidad con cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js).
- Soporte de despliegue en GPUs especializadas en computo FP4 para la variante mxfp4.
- No se documentan capacidades de generacion libre, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades multilingues mas alla de los dos idiomas del par tr-en.

## Casos de uso

- Traduccion de documentacion tecnica de turco a ingles: el modelo traduce textos turcos a ingles via ONNX Runtime en servers de produccion, con la variante int8 o fp16 para equilibrar latencia y fidelidad.
- Preprocesamiento de contenidos en pipelines de analisis: traduccion de resenas, tickets o articulos turcos a ingles antes de alimentar modelos de clasificacion o analisis de sentimiento, usando la variante q8 en CPU sin GPU dedicada.
- Traduccion en navegador sin backend: integracion en una web mediante `onnxruntime-web/webgpu` (1.30+) o WASM para traducir texto turco en el cliente, con la variante fp16 o q8 y sin enviar datos a servidores.
- Despliegue en dispositivos con NPU: uso de la variante int16 o int8 mediante WebNN o NPU para aplicaciones de traduccion embebida con bajo consumo.
- Servicios de traduccion de alto rendimiento en GPU: batching de peticiones en una RTX 4070 Ti o superior con la variante fp16 (39.8 runs/s en las mediciones del autor) para un microservicio de traduccion.
- Despliegue con TensorRT y GPUs FP4: uso de la variante mxfp4 en hardware capaz de computar FP4, o de fp8 en CUDA/TensorRT, para maximizar el rendimiento por vatio.
- Traduccion de contenido web por lotes en un i7-8700K o CPU comparable: la variante int8 alcanza 41.0 runs/s en CPU con 708 MB de proceso, adecuada para reprocesar corpus grandes sin GPU.
- Integracion en aplicaciones C# o C++ corporativas: carga directa de los grafos ONNX con ONNX Runtime en escritorio o servidor, sin depender del ecosistema Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (tipo MMLU, HumanEval, GSM8K o BLEU sobre el modelo base). La unica informacion cuantitativa son las mediciones del autor presentadas en la tabla de precisiones del apartado de especificaciones tecnicas: fidelidad de coseno frente al grafo float32 (1.000 para fp16 e int16; 0.997 para fp8; 0.989 para q8; 0.988 para int8; 0.986 para yd-q4sf16; 0.978 para mxfp4), velocidad (39.8 runs/s GPU fp16, 41.0 runs/s CPU int8, 16.4 runs/s q8, 34.8 runs/s GPU yd-q4sf16) y memoria de proceso (1,239 MB fp16; 708 MB int8; 342 MB q8; 983 MB yd-q4sf16).

## Requisitos de hardware

- VRAM / memoria estimada: el modelo es pequeno en todas sus precisiones. Memoria de proceso medida por el autor: 342 MB (q8), 708 MB (int8), 983 MB (yd-q4sf16), 1,239 MB (fp16). Los pesos cargados van de 110 MB (q8) a 218 MB (fp16).
- GPU recomendadas: el autor valido sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA. Cualquier GPU NVIDIA con CUDA y al menos 2 GB de VRAM libre deberia poder ejecutar las variantes GPU; fp8 y mxfp4 requieren soporte de CUDA/TensorRT (y computo FP4 para la ultima).
- En GPU de consumo: si, cabe holgadamente en cualquier GPU consumer actual (RTX 4070 Ti de 12 GB probada; las cifras de memoria de proceso de 0.3 a 1.2 GB indican que tambien cabe en GPUs de gama baja).
- En CPU: validado sobre Intel i7-8700K con ONNX Runtime 1.29 para int8 (41.0 runs/s), q8 (16.4 runs/s) y otras precisiones disenadas para CPU/WASM/WebNN/NPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js en navegador, WebGPU via `onnxruntime-web/webgpu` 1.30+, WASM via `onnxruntime-web`, TensorRT/CUDA para fp8 e int8, NPU y WebNN para int16/int8.
- Latencia y throughput: 39.8 runs/s en GPU (fp16), 34.8 runs/s en GPU (yd-q4sf16), 41.0 runs/s en CPU (int8), 16.4 runs/s (q8). "Run" se define como una llamada a cada componente sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-tr-en-ONNX | no disponible | no disponible | ONNX + pesos externos | fp16, fp8, int16, int8, q8, yd-q4sf16, mxfp4 | apache-2.0 | Hugging Face (31 descargas, 0 likes) |
| Helsinki-NLP/opus-mt-tr-en (modelo base) | no disponible | no disponible | PyTorch/safetensors | fp32/fp16 segun conversion | apache-2.0 | Hugging Face |
| Otros modelos ONNX del par tr-en | no disponible | no disponible | no disponible | no disponible | no disponible | no verificado |

No hay datos en la informacion proporcionada sobre modelos comparables adicionales de la misma categoria (traduccion tr-en en ONNX); los datos de la tabla para el modelo base y alternativas proceden unicamente de la referencia al modelo base incluida en el repositorio.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar los datos OPUS y el comportamiento de Helsinki-NLP/opus-mt-tr-en, el modelo arrastra los sesgos del corpus de entrenamiento original.
- Alucinacion: como modelo NMT, puede producir traducciones plausibles pero incorrectas en textos de dominio muy especifico, nombres propios o jerga; no se ofrecen metricas BLEU/COMET en el repositorio para cuantificar la calidad en dominios concretos.
- Contexto e idioma: el modelo solo traduce de turco a ingles (tr -> en); no admite otras direcciones ni otros idiomas. La longitud de contexto no esta documentada.
- Precisión: las variantes cuantizadas degradan la salida frente a float32 (fidelidad coseno de 0.978 en mxfp4 y 0.988 en int8). Para aplicaciones sensibles a calidad conviene usar fp16 o int16 (fidelidad 1.000).
- Limitacion operativa de WebGPU: la importacion generica `onnxruntime-web` produce salidas incorrectas en algunos grafos fp16; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior.
- Limitacion operativa de mxfp4: el entorno de prueba del autor no tenia kernels de computo FP4, por lo que su calidad se midio decodificando los pesos a float16; no hay datos de velocidad ni memoria para esa variante.
- Licencia: apache-2.0 permite uso comercial con las obligaciones de atribucion y aviso de la licencia; no se anaden restricciones adicionales conocidas, pero deben verificarse las condiciones del modelo base Helsinki-NLP/opus-mt-tr-en.
- Adopcion: 31 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (diciembre de 2026) sin validacion externa documentada.
- Produccion: el modelo esta orientado a traduccion de frases/cortas; el repositorio no documenta comportamiento con batching grande ni con textos largos, y el autor advierte de que la memoria de proceso crece con el tamano del batch y con el pool de memoria por defecto de ONNX Runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tr-en-ONNX
- Modelo base en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tr-en
