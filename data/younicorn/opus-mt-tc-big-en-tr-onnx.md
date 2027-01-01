# Younicorn/opus-mt-tc-big-en-tr-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-en-tr-ONNX` es una conversion a formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-en-tr`, desarrollado por el grupo de investigacion de la Universidad de Helsinki (NLP Helsinki). El modelo original forma parte de la familia OPUS-MT, basada en la arquitectura Marian NMT (transformer encoder-decoder), y esta especializado en traduccion en la direccion ingles a turco. El repositorio convierte los pesos originales a grafos ONNX con multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), lo que permite ejecutar el modelo en una amplia gama de entornos: GPU, CPU, WebGPU, WASM, WebNN y TensorRT.

La relevancia de esta version radica en la portabilidad: al publicar todas las precisiones en un unico repositorio (con pesos externos `*.onnx_data`), cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. La model card incluye mediciones de fidelidad (similitud coseno frente al grafo float32 de referencia), tamano, velocidad y memoria en un entorno concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El repositorio original y sus pesos fuente no estan publicados en float32; esta version ONNX es la distribucion practica del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer secuencia a secuencia (Marian NMT, encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits medios, computo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | ingles (en) y turco (tr), direccion en a tr |
| Licencia | apache-2.0-and-cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-tc-big-en-tr`, un modelo de traduccion neuronal de la familia OPUS-MT desarrollada por NLP Helsinki. La arquitectura corresponde a Marian NMT: un transformer encoder-decoder clasico orientado a traduccion automatica, entrenado sobre corpus paralelos recopilados en el proyecto OPUS. El detalle de la composicion exacta del dataset, el numero de tokens de entrenamiento y el uso de tecnicas de ajuste como RLHF o DPO no se detalla en la informacion disponible.

La contribucion especifica de este repositorio es la conversion a ONNX de los pesos originales en siete precisiones distintas. Para cada una se documenta la fidelidad frente al grafo float32 de referencia, medida como similitud coseno sobre entradas reales: fp16 (1,000), fp8 (0,999), int16 (1,000), int8 (0,997), q8 (0,999), yd-q4sf16 (0,996) y mxfp4 (0,990). Las variantes que perdian calidad o no aportaban mejoras fueron eliminadas. El modelo original completo (float32) es la referencia y no se publica. El formato mxfp4 sigue el estandar OCP Microscaling (bloques de 32 con una escala compartida) y esta pensado para GPUs que computan FP4; la calidad se midio decodificando los mismos pesos a float16 porque ONNX Runtime 1.29 no dispone de kernels para 4 bits flotantes en la maquina de pruebas.

## Capacidades

- Traduccion de texto en direccion ingles a turco.
- Ejecucion portable en Python, C++, C# y transformers.js.
- Despliegue en navegador mediante onnxruntime-web 1.30 o superior, con proveedores WebGPU y WASM.
- Ejecucion en NPU, CPU, GPU (CUDA), TensorRT y WebNN segun la precision elegida.
- Variantes optimizadas para distintos perfiles de memoria y hardware (desde 273 MB en yd-q4sf16 hasta 708 MB en fp16).
- No se documentan capacidades de generacion abierta, razonamiento, codigo, matematicas, vision, tool calling ni agentes; el pipeline es exclusivamente de traduccion.

## Casos de uso

- Traduccion en navegador sin servidor: con `yd-q4sf16` o `q8` y onnxruntime-web, el modelo puede traducir texto localmente en el cliente, lo que permite procesar contenido sensible sin enviarlo a un backend.
- Servicio de traduccion de baja latencia en CPU: la precision `int8` alcanza 20,1 llamadas por segundo en un Intel i7-8700K, suficiente para atender peticiones moderadas sin GPU.
- Traduccion en produccion sobre GPU consume: con `fp16` (39,1 llamadas por segundo en una RTX 4070 Ti) el modelo puede integrarse en pipelines de localizacion que procesan lotes de documentos.
- Procesamiento de contenido turco en aplicaciones multiplataforma: al disponer de formatos ONNX, puede integrarse en aplicaciones de escritorio en C++ o C# sin reescribir la inferencia.
- Despliegue en dispositivos con NPU o aceleradores dedicados: las precisiones `int16` e `int8` estan pensadas para NPU, WebNN y WASM, lo que facilita la ejecucion en portatiles y terminales.
- Inferencia en TensorRT: las variantes `fp8` y `mxfp4` estan orientadas a TensorRT y CUDA o a GPUs con computo FP4, utiles en entornos de servidor con aceleracion hardware.
- Traduccion de textos tecnicos y localizacion de productos: al derivar del modelo `big` de OPUS-MT, esta pensado para corpus de traduccion general con dominios variados, aunque el rendimiento concreto por dominio no se documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (tipo MMLU, HumanEval o BLEU) en la informacion disponible. La model card publica exclusivamente mediciones de fidelidad, velocidad y memoria de las precisiones ONNX en una RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (frente a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 708 MB | GPU, CPU, WebGPU, WASM | 1,000 | 39,1 runs/s (GPU) | 2.383 MB |
| fp8 | 575 MB | TensorRT, CUDA | 0,999 | no medida | no medida |
| int16 | 574 MB | NPU, CPU, WebNN, WASM | 1,000 | no medida | no medida |
| int8 | 574 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,997 | 20,1 runs/s (CPU) | 1.030 MB |
| q8 | 355 MB | CPU, WASM | 0,999 | 17,2 runs/s | 376 MB |
| yd-q4sf16 | 273 MB | GPU, CPU, WASM | 0,996 | 37,9 runs/s (GPU) | 1.941 MB |
| mxfp4 | 364 MB | TensorRT, CPU | 0,990 | no medida | no medida |

Cada "run" corresponde a una llamada de todos los componentes del modelo sobre entradas grabadas. La memoria refleja el consumo del proceso en carga ligera; con lotes mayores o el pool de memoria por defecto de ONNX Runtime, el consumo aumenta.

## Requisitos de hardware

- VRAM estimada: el modelo cabe en tarjetas de consumo; en `fp16` la memoria medida es de 2.383 MB y en `yd-q4sf16` de 1.941 MB en carga ligera.
- En CPU: `q8` consume 376 MB de memoria; `int8` consume 1.030 MB.
- GPU recomendada: RTX 4070 Ti (12 GB) es la tarjeta usada para las mediciones; cualquier GPU con CUDA y al menos 3 GB libres puede ejecutar `fp16` en carga ligera.
- Cabe en GPU de consumo (RTX 4070 Ti y superiores); no se documenta el comportamiento en tarjetas con menos VRAM que las medidas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; proveedores de ejecucion CUDA, TensorRT, WebGPU, WASM, WebNN y NPU; en navegador se requiere onnxruntime-web 1.30 o superior para WebGPU.
- Latencia y throughput estimados: 39,1 runs/s en GPU con `fp16`, 37,9 runs/s en GPU con `yd-q4sf16`, 20,1 runs/s en CPU con `int8` y 17,2 runs/s en CPU con `q8` (i7-8700K).
- Para WebGPU, la model card advierte que el proveedor WebGPU antiguo del import `onnxruntime-web` puede dar salidas incorrectas con algunos grafos `fp16`; es necesario usar `onnxruntime-web/webgpu`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Precisiones disponibles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-en-tr-ONNX | Marian NMT (ONNX) | en -> tr | fp16, fp8, int16, int8, q8, yd-q4sf16, mxfp4 | apache-2.0-and-cc-by-4.0 | Hugging Face, 32 descargas, 0 likes |
| Helsinki-NLP/opus-mt-tc-big-en-tr | Marian NMT (original) | en -> tr | pesos originales (formato no ONNX) | apache-2.0-and-cc-by-4.0 | Hugging Face, modelo base |
| Helsinki-NLP/opus-mt-en-tr | Marian NMT | en -> tr | pesos originales | no especificada en la informacion disponible | Hugging Face, familia OPUS-MT |

No se dispone de informacion suficiente sobre otros modelos comparables con datos de tamano, contexto o benchmarks para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo solo traduce en la direccion ingles a turco; no se documenta soporte para otros idiomas ni traduccion inversa.
- La licencia es `apache-2.0-and-cc-by-4.0`, heredada del modelo base; el uso comercial debe respetar ambas condiciones (atribucion de CC BY 4.0).
- No se publica el grafo float32 de referencia, por lo que el usuario no puede reproducir la fidelidad desde cero sin el modelo base.
- El formato `mxfp4` solo tiene sentido en GPUs que computan FP4; en el resto el rendimiento no esta medido.
- Para WebGPU en navegador es imprescindible onnxruntime-web 1.30 o superior; versiones anteriores pueden producir salidas incorrectas con grafos `fp16`.
- Las mediciones de memoria corresponden a carga ligera; lotes grandes o el pool por defecto de ONNX Runtime elevan el consumo.
- No se documentan sesgos, riesgo de alucinacion ni evaluacion de calidad de la traduccion (por ejemplo, BLEU) en la informacion disponible.
- El repositorio tiene 32 descargas y 0 likes; no hay evidencia de validacion por la comunidad.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/opus-mt-tc-big-en-tr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
- Licencia del modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
