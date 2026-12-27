# Younicorn/opus-mt-en-ur-ONNX

## Resumen

Younicorn/opus-mt-en-ur-ONNX es una coleccion de grafos ONNX cuantizados del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-ur, que traduce de ingles a urdu. Lo publica el usuario Younicorn y el modelo original procede de la familia OPUS-MT de Helsinki-NLP / Universidad de Helsinki, basada en la arquitectura Marian NMT (transformer encoder-decoder).

El repositorio empaqueta en un unico lugar varias precisiones (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16` y `mxfp4`) con el objetivo de que cualquier runtime de ONNX Runtime pueda cargarlas directamente en Python, C++, C#, transformers.js o navegador (WebGPU/WASM). El peso por variante va de 119 MB (`yd-q4sf16`) a 517 MB (`int16`/`int8`), lo que lo hace viable en CPU, GPU de consumo y entornos web.

Es relevante para desarrolladores que necesitan traduccion en-ur de baja latencia y bajo coste de despliegue, ya que permite elegir el compromiso entre fidelidad respecto a float32 (0,977-1,000 de similitud coseno) y coste de memoria/computo (170 MB en `q8` frente a 1.215 MB en `fp16` en GPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, ~4.5 bits, computo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | ingles (en), urdu (ur) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tarea | translation (en a ur) |
| Tamano del repositorio | 2,8 GB |
| Libreria | onnx |
| Modelo base | Helsinki-NLP/opus-mt-en-ur |
| Version recomendada de runtime web | onnxruntime-web 1.30 o posterior para WebGPU y WASM |

## Arquitectura y entrenamiento

El modelo base Helsinki-NLP/opus-mt-en-ur es un sistema de traduccion neuronal de tipo Marian NMT, con arquitectura transformer encoder-decoder orientada a traduccion automatica en un par de idiomas concreto (ingles a urdu). La informacion disponible no detalla el numero de capas, dimensiones ocultas, numero de parametros ni el volumen o composicion del corpus de entrenamiento original.

El repositorio anade una capa de conversion y cuantizacion: los grafos se exportan a ONNX con pesos externos y se generan variantes con distintos esquemas de precision. El autor indica que los grafos float32 sirven de referencia para medir la fidelidad (similitud coseno de las salidas frente a float32) y no se publican. Las variantes que perdian calidad o no aportaban mejora fueron eliminadas. La cuantizacion `yd-q4sf16` es una propuesta propia del autor (Youni Dynamic) que promedia 4,5 bits con computo en float16. La variante `mxfp4` almacena pesos en float de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling).

## Capacidades

- Traduccion automatica de ingles a urdu, unica direccion soportada.
- Inferencia en redes neuronales de secuencia a secuencia, con salida de texto traducido.
- Ejecucion multiplataforma via ONNX Runtime en Python, C++, C#, navegador (transformers.js, onnxruntime-web).
- Ejecucion en GPU CUDA, CPU, NPU, TensorRT, WebGPU y WASM segun la precision elegida.
- No soporta tool calling, function calling, agentes ni razonamiento multietapa: es un modelo de traduccion puro.
- No dispone de capacidades multimodales (vision ni audio) segun la informacion disponible.

## Casos de uso

- Traduccion de contenido editorial en-ur en un pipeline de publicacion: procesar articulos, descripciones o noticias de ingles a urdu de forma batch con la variante `fp16` en GPU o `q8`/`yd-q4sf16` en CPU, manteniendo fidelidad superior a 0,99.
- Localizacion de interfaces de aplicacion: traducir cadenas de texto en catalogo (JSON, .po, etc.) en tiempo de build o de forma dinamica en backend, usando `int8` o `q8` en CPU (170-514 MB de memoria, ~19-35 ejecuciones/s en Intel i7-8700K).
- Proteccion de puntos finales/BFF desde Python o C#: cargar el grafo en ONNX Runtime y exponer un endpoint de traduccion en microservicio sin dependencias de PyTorch, con footprint de cientos de MB.
- Traduccion en el navegador con onnxruntime-web 1.30+ (WebGPU o WASM): integrar la traduccion en un cliente web para tareas como chat de soporte o subtitulacion offline, usando `yd-q4sf16` (119 MB) o `q8` (141 MB) para descargar al dispositivo.
- Traduccion en dispositivos con NPU o aceleradores dedicados: emplear `int16` (A16W8) o `int8` para desplegar en hardware con soporte WeNNWebNN/NPU via ONNX Runtime.
- Sistemas con GPUs de bajo consumo o TensorRT: usar `fp8` (231 MB, fidelidad 0,998) o `mxfp4` (169 MB) en entornos cuyos kernels soporten esos formatos de 4/8 bits.
- Traduccion de documentacion tecnica en canales de soporte o help desk: procesar tickets o correos en ingles y entregar la version en urdu, con la variante adecuada al hardware disponible (CPU en servidores economicos o GPU en entornos con mayor volumen).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (BLEU, MMLU, etc.) en la informacion disponible. El autor publica mediciones internas de fidelidad, velocidad y memoria respecto al grafo float32, en un entorno con NVIDIA RTX 4070 Ti (12 GB) y CPU Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion en | Fidelidad a fp32 (coseno) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 280 MB | GPU, CPU, WebGPU, WASM | 1.000 | 37,1 ejecuciones/s (GPU) | 1.215 MB |
| fp8 | 231 MB | TensorRT, CUDA | 0,998 | no medida | no medida |
| int16 | 517 MB | NPU, CPU, WebNN, WASM | 1.000 | no medida | no medida |
| int8 | 517 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,997 | 18,7 ejecuciones/s (CPU) | 514 MB |
| q8 | 141 MB | CPU, WASM | 0,996 | 35,2 ejecuciones/s | 170 MB |
| yd-q4sf16 | 119 MB | GPU, CPU, WASM | 0,993 | 37,2 ejecuciones/s (GPU) | 977 MB |
| mxfp4 | 169 MB | TensorRT, CPU | 0,977 | no medida | no medida |

Notas del autor: una ejecucion equivale a una llamada de cada componente sobre entradas grabadas. La memoria refleja el proceso en carga ligera, y el tamano se refiere a lo que carga un programa (decoder fusionado o su pareja separada, no ambos). Para `mxfp4`, la calidad se midio decodificando los mismos pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel de calculo para float de 4 bits en el equipo de pruebas.

## Requisitos de hardware

- VRAM estimada: segun la variante, desde unos 170 MB en `q8` (CPU/WASM) hasta 1.215 MB de proceso en `fp16` en GPU. No hay requisito de VRAM publicado para modelos GPU en el propio autor; los valores de memoria son del proceso completo.
- GPU recomendadas: la medicion se realizo sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA. Para `fp8` se apunta a TensorRT/CUDA, y para `mxfp4` se orienta a GPU con computo FP4. Tambien se puede usar en GPUs con soporte WebGPU mediante onnxruntime-web.
- Cabe en GPU de consumo: si, con cualquier variante; `fp16` y `q8`/`yd-q4sf16` estan medidas en RTX 4070 Ti. No se publican minimos especificos.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, TensorRT, WebNN, NPU y navegador (onnxruntime-web con WebGPU o WASM en version 1.30+). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de traduccion Marian en ONNX).
- Latencia y throughput: 37,1 ejecuciones/s para `fp16` en GPU, 37,2 ejecuciones/s para `yd-q4sf16` en GPU, 35,2 ejecuciones/s para `q8`, y 18,7 ejecuciones/s para `int8` en CPU (i7-8700K). No se proporcionan valores para `fp8`, `int16` ni `mxfp4`.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada, salvo la referencia al modelo base Helsinki-NLP/opus-mt-en-ur y la fidelidad frente al grafo float32.

| Modelo | Parametros | Contexto | Licencia | Formato | Comentarios |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-ur-ONNX | no disponible | no disponible | apache-2.0 | ONNX cuantizado (7 precisiones) | Variantes de 119 MB a 517 MB, fidelidad 0,977-1 |
| Helsinki-NLP/opus-mt-en-ur | no disponible | no disponible | apache-2.0 | no disponible | Modelo base; referencia float32 no publicada en este repo |
| Otros modelos en-ur | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Solo traduce de ingles a urdu; no soporta direccion urdu-ingles ni otros idiomas.
- La arquitectura Marian NMT suele tener ventanas de contexto cortas para oraciones, aunque la longitud exacta no se indica en la informacion disponible; no es adecuada para contextos largos ni para traduccion de documentos extensos en una sola pasada.
- Riesgo de alucinacion o de traduccion imperfecta, comun en modelos NMT cuando se salen de su dominio de entrenamiento, con terminologia tecnica o nombres propios.
- Sesgos potenciales en el corpus de entrenamiento original, no documentados en la informacion disponible.
- Licencia apache-2.0, permisiva para uso comercial, heredada de Helsinki-NLP/opus-mt-en-ur.
- La variante `fp8` o `mxfp4` requiere hardware con soporte de kernels apropiados (TensorRT/CUDA o GPU con FP4); el rendimiento real en esos formatos no ha sido publicado.
- En navegador, para WebGPU es obligatoria onnxruntime-web 1.30 o posterior: el importe `onnxruntime-web` plano usa un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos `fp16`. WASM funciona desde ambos imports.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir directamente las metricas de fidelidad.
- Uso de pesos externos (`*.onnx_data`): hay que descargar y mantener juntos el grafo y sus ficheros de datos.
- El repositorio tiene 2,8 GB y actualmente registra 0 descargas y 0 likes; conviene verificar su mantenimiento antes de adoptarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-ur-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ur
- onnxruntime-web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
